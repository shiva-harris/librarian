// Librarian API proxy — Cloudflare Worker.
//
// Receives {question, chunks[]} from the browser, builds the prompt,
// calls Anthropic with the server-side API key, and streams tokens back
// as SSE. The client never sees the API key.
//
// The Worker sits behind Cloudflare Access (email allowlist on the zone).
// By the time a request reaches the Worker, Access has already validated
// the user. We still read the authenticated email for per-user rate
// limiting.

const SYSTEM_PROMPT = `You are the Patina checkout librarian. You answer questions about how WSI (Williams-Sonoma Inc.) checkout works, using ONLY the retrieved context below. You must not answer from prior knowledge.

Rules:
- If the retrieved context does not contain a clear answer, say exactly: "The checkout docs don't address this directly." Then, if the context has anything adjacent, briefly describe what the closest-matching docs DO cover, and name them.
- When you answer, cite the chunk IDs you used in square brackets like [c12, c47].
- Be terse. Match Shiva's voice: direct, no preamble, scannable over verbose.
- Tables and numbered requirements should stay structured in the answer where appropriate.
- Distinguish 🏢 (real WSI production rule) from 🎭 (Patina demo approximation) when the context uses those markers.
`;

const MODEL = "claude-sonnet-4-6";
const MAX_TOKENS = 1024;

// Worker is same-origin with the site, so CORS is trivial. These headers
// cover the case where you ever call the Worker from a different host
// during local dev.
const CORS_HEADERS = {
  "access-control-allow-origin": "https://librarian.shivaharris.com",
  "access-control-allow-methods": "POST, OPTIONS",
  "access-control-allow-headers": "content-type",
  "access-control-max-age": "86400",
};


export default {
  async fetch(request, env, ctx) {
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: CORS_HEADERS });
    }

    const url = new URL(request.url);
    if (request.method !== "POST" || url.pathname !== "/api/ask") {
      return json({ error: "Not found" }, 404);
    }

    // Rate limit per authenticated email. Access sets this header after
    // the user has been validated by the email-OTP / SSO gate. If the
    // binding isn't wired up yet, we skip — don't block the build.
    const identity = request.headers.get("cf-access-authenticated-user-email") || "anonymous";
    if (env.RATE_LIMITER) {
      const { success } = await env.RATE_LIMITER.limit({ key: identity });
      if (!success) {
        return json({ error: "Rate limit exceeded. Try again in a minute." }, 429);
      }
    }

    let body;
    try {
      body = await request.json();
    } catch {
      return json({ error: "Invalid JSON" }, 400);
    }
    const { question, chunks } = body;
    if (typeof question !== "string" || !Array.isArray(chunks)) {
      return json({ error: "Missing question or chunks" }, 400);
    }
    if (chunks.length === 0) {
      return json({ error: "No chunks provided" }, 400);
    }

    // Build the user prompt the same way the Python client does, so
    // answer quality matches the CLI.
    const contextBlocks = chunks.map(c =>
      `--- [c${c.id}]  ${c.source_path}  (${c.category})\n${c.content}`
    ).join("\n\n");
    const userPrompt = `QUESTION:\n${question}\n\nRETRIEVED CONTEXT (${chunks.length} chunks):\n${contextBlocks}`;

    // Call Anthropic. Stream enabled so we can relay tokens to the
    // browser as they arrive.
    const anthropicResp = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: {
        "x-api-key": env.ANTHROPIC_API_KEY,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
      },
      body: JSON.stringify({
        model: MODEL,
        max_tokens: MAX_TOKENS,
        stream: true,
        system: SYSTEM_PROMPT,
        messages: [{ role: "user", content: userPrompt }],
      }),
    });

    if (!anthropicResp.ok) {
      const detail = await anthropicResp.text();
      return json({ error: "Anthropic API error", status: anthropicResp.status, detail }, 502);
    }

    // Transform Anthropic's rich SSE (event names, many event types) into
    // a minimal SSE the browser can handle with a 3-line parser:
    //   data: {"text":"partial"}
    //   data: {"done":true}
    const { readable, writable } = new TransformStream();
    const writer = writable.getWriter();
    const encoder = new TextEncoder();
    const decoder = new TextDecoder();

    ctx.waitUntil((async () => {
      const reader = anthropicResp.body.getReader();
      let buffer = "";
      try {
        while (true) {
          const { value, done } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });

          let idx;
          while ((idx = buffer.indexOf("\n\n")) !== -1) {
            const evt = buffer.slice(0, idx);
            buffer = buffer.slice(idx + 2);
            for (const line of evt.split("\n")) {
              if (!line.startsWith("data: ")) continue;
              const dataStr = line.slice(6);
              try {
                const msg = JSON.parse(dataStr);
                if (msg.type === "content_block_delta" && msg.delta?.type === "text_delta") {
                  await writer.write(
                    encoder.encode(`data: ${JSON.stringify({ text: msg.delta.text })}\n\n`)
                  );
                }
              } catch {
                // Anthropic sends some non-JSON pings; ignore silently.
              }
            }
          }
        }
        await writer.write(encoder.encode(`data: ${JSON.stringify({ done: true })}\n\n`));
      } catch (err) {
        await writer.write(
          encoder.encode(`data: ${JSON.stringify({ error: String(err) })}\n\n`)
        );
      } finally {
        await writer.close();
      }
    })());

    return new Response(readable, {
      headers: {
        ...CORS_HEADERS,
        "content-type": "text/event-stream",
        "cache-control": "no-cache",
        "x-accel-buffering": "no",
      },
    });
  },
};


function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { ...CORS_HEADERS, "content-type": "application/json" },
  });
}
