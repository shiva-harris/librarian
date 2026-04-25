// The Librarian — browser app.
//
// Retrieval runs entirely in the browser via the official SQLite team's
// WASM build (@sqlite.org/sqlite-wasm). FTS5 is included — that's the
// reason we don't use the more popular sql.js library, which omits FTS5
// from its bundled distribution.
//
// Synthesis (the LLM call) goes to the Cloudflare Worker at /api/ask.
// The Worker holds the Anthropic API key and streams the answer back as
// Server-Sent Events.

import sqlite3InitModule from
  "https://cdn.jsdelivr.net/npm/@sqlite.org/sqlite-wasm@3.46.0-build1/sqlite-wasm/jswasm/sqlite3.mjs";

const DB_URL    = "librarian.db";
const API_URL   = "/api/ask";
const TOP_K     = 8;

// Same BM25 cutoff as lib/query.py — when no chunk crosses this, we
// short-circuit with the "docs don't address this" miss path instead
// of paying for an LLM call that's going to come back the same way.
const MISS_THRESHOLD = -1.5;

// Same English stopwords as lib/store.py. Keep these in sync if you
// tune the tokenizer in one place — both query paths must agree.
const STOPWORDS = new Set([
  "a","an","and","are","as","at","be","by","do","does","for",
  "from","how","i","if","in","is","it","its","me","my","of",
  "on","or","s","that","the","this","to","what","when","where",
  "which","who","why","will","with","you","your",
]);

let db = null;

// ---------- Init ----------

async function init() {
  const sqlite3 = await sqlite3InitModule({
    print:    console.log,
    printErr: console.error,
  });

  const resp = await fetch(DB_URL);
  if (!resp.ok) {
    throw new Error(`failed to load database (${resp.status})`);
  }
  const bytes = new Uint8Array(await resp.arrayBuffer());

  // Open an in-memory DB and deserialize the bytes into it. This is the
  // sqlite-wasm idiom for loading an existing .db file from a network
  // fetch. SQLITE_DESERIALIZE_READONLY locks the DB against accidental
  // writes from the page (the corpus is read-only here anyway).
  const dbInstance = new sqlite3.oo1.DB();
  const ptr = sqlite3.wasm.allocFromTypedArray(bytes);
  const rc = sqlite3.capi.sqlite3_deserialize(
    dbInstance.pointer,
    "main",
    ptr,
    bytes.length,
    bytes.length,
    sqlite3.capi.SQLITE_DESERIALIZE_FREEONCLOSE
      | sqlite3.capi.SQLITE_DESERIALIZE_READONLY
  );
  if (rc !== sqlite3.capi.SQLITE_OK) {
    throw new Error(`sqlite3_deserialize failed: rc=${rc}`);
  }
  db = dbInstance;

  document.getElementById("loading-state").hidden = true;
  document.getElementById("ask-form").hidden = false;
  document.getElementById("question").focus();
}

// ---------- Retrieval ----------

function tokenize(query) {
  const words = query.match(/[A-Za-z0-9]+/g) || [];
  return words.map(w => w.toLowerCase()).filter(w => w && !STOPWORDS.has(w));
}

function retrieve(question, topK = TOP_K) {
  const tokens = tokenize(question);
  if (tokens.length === 0) return [];

  const ftsQuery = tokens.map(t => `"${t}"`).join(" OR ");
  const sql = `
    SELECT
      c.id, c.source_path, c.source_title, c.breadcrumb,
      c.category, c.subcategory, c.last_updated, c.tags,
      c.token_count, c.content,
      bm25(chunks_fts) AS raw_score
    FROM chunks_fts
    JOIN chunks c ON c.id = chunks_fts.rowid
    WHERE chunks_fts MATCH ?
    ORDER BY raw_score ASC
    LIMIT ?
  `;
  const rows = [];
  db.exec({
    sql,
    bind: [ftsQuery, topK],
    rowMode: "object",
    resultRows: rows,
  });
  return rows;
}

// ---------- UI helpers ----------

function showSources(chunks) {
  const list = document.getElementById("sources-list");
  list.innerHTML = "";
  for (const c of chunks) {
    const li = document.createElement("li");
    li.className = "source-item";
    li.innerHTML =
      `<span class="source-id">[c${c.id}]</span>` +
      ` <span class="source-path">${c.source_path}</span>` +
      ` <span class="source-breadcrumb">${escapeHtml(c.breadcrumb)}</span>`;
    list.appendChild(li);
  }
  document.getElementById("sources").hidden = false;
}

function escapeHtml(s) {
  return String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function setBusy(busy) {
  const btn = document.getElementById("ask-btn");
  const ans = document.getElementById("answer");
  btn.disabled = busy;
  ans.setAttribute("aria-busy", busy ? "true" : "false");
}

function renderError(msg) {
  document.getElementById("answer").innerHTML =
    `<p class="error">${escapeHtml(msg)}</p>`;
  // Don't hide sources here — if we got far enough to call this, retrieval
  // succeeded and the sources are still useful even if synthesis failed.
  // The miss path (renderMiss) is where we hide them.
}

function renderMiss(chunks) {
  const ans = document.getElementById("answer");
  if (chunks.length) {
    const c = chunks[0];
    ans.innerHTML =
      `<p class="miss">The checkout docs don't address this directly. ` +
      `Closest match: <code>${escapeHtml(c.source_path)}</code> — ` +
      `${escapeHtml(c.breadcrumb)}.</p>`;
    showSources(chunks);
  } else {
    ans.innerHTML = `<p class="miss">No matching content found in the index.</p>`;
    document.getElementById("sources").hidden = true;
  }
}

// ---------- Ask flow ----------

async function ask(question) {
  setBusy(true);
  // Clear any state from a previous query so old answers/sources don't
  // leak across asks.
  document.getElementById("answer").innerHTML = "";
  document.getElementById("sources-list").innerHTML = "";
  document.getElementById("sources").hidden = true;

  try {
    let chunks;
    try {
      chunks = retrieve(question);
    } catch (e) {
      console.error("retrieve() threw:", e);
      renderError(`Retrieval error: ${e.message}`);
      return;
    }

    const bestScore = chunks.length ? Math.min(...chunks.map(c => c.raw_score)) : 0;

    if (chunks.length === 0 || bestScore > MISS_THRESHOLD) {
      renderMiss(chunks);
      return;
    }

    // Show sources right away — gives the user something to read while
    // the LLM streams.
    showSources(chunks);

    // Stream answer from the Worker.
    const ansEl = document.getElementById("answer");
    let acc = "";

    let resp;
    try {
      resp = await fetch(API_URL, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ question, chunks }),
      });
    } catch (e) {
      console.error("fetch() to API failed:", e);
      renderError(`Network error: ${e.message}. (If you're testing locally, the Worker isn't deployed yet — sources above show retrieval is working.)`);
      return;
    }

    if (!resp.ok) {
      let detail = "";
      try { detail = (await resp.json()).error || ""; } catch {}
      renderError(`Worker error (${resp.status})${detail ? ": " + detail : ""}. (If you're testing locally, this is expected — the Worker isn't deployed yet.)`);
      return;
    }

    const reader = resp.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";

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
          const data = line.slice(6);
          try {
            const msg = JSON.parse(data);
            if (msg.error) {
              renderError(msg.error);
              return;
            }
            if (msg.text) {
              acc += msg.text;
              ansEl.innerHTML = marked.parse(acc);
            }
            if (msg.done) {
              ansEl.innerHTML = marked.parse(acc);
            }
          } catch {
            // ignore malformed events
          }
        }
      }
    }
  } catch (e) {
    console.error("ask() failed:", e);
    renderError(`Unexpected error: ${e.message}`);
  } finally {
    setBusy(false);
  }
}

// ---------- Wire up ----------

document.getElementById("ask-form").addEventListener("submit", e => {
  e.preventDefault();
  const q = document.getElementById("question").value.trim();
  if (q) ask(q);
});

document.getElementById("question").addEventListener("keydown", e => {
  if ((e.metaKey || e.ctrlKey) && e.key === "Enter") {
    e.preventDefault();
    document.getElementById("ask-form").requestSubmit();
  }
});

init().catch(err => {
  document.getElementById("loading-state").innerHTML =
    `<span class="error">Failed to initialize: ${escapeHtml(err.message)}</span>`;
});
