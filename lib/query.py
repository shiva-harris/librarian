"""Retrieve top-K chunks via BM25, prompt Claude, print an answer with citations.

The "I don't know" story:
  - BM25 gives a raw score per chunk (lower = better). If the best chunk's
    score is above MISS_THRESHOLD, we skip the LLM call entirely and return
    a clean "not covered" message.
  - The system prompt also forbids Claude from answering from prior
    knowledge; it must cite chunk IDs or decline.
"""

from __future__ import annotations

import os
import sys
import textwrap
from dataclasses import dataclass

from . import config, store


# BM25 scores are negative; lower = better match. Empirical for this corpus:
# a query with no real hits tends to land around -0.5 to 0 even on the top
# chunk. A real match is usually < -5. This threshold is conservative —
# tune with evals.
MISS_THRESHOLD = -1.5


@dataclass
class RetrievedChunk:
    id: int
    source_path: str
    source_title: str
    breadcrumb: str
    category: str
    content: str
    score: float


def retrieve(question: str, top_k: int = config.DEFAULT_TOP_K) -> list[RetrievedChunk]:
    with store.db() as conn:
        rows = store.search(conn, question, top_k)
    return [
        RetrievedChunk(
            id=r["id"],
            source_path=r["source_path"],
            source_title=r["source_title"],
            breadcrumb=r["breadcrumb"],
            category=r["category"],
            content=r["content"],
            score=r["raw_score"],
        )
        for r in rows
    ]


SYSTEM_PROMPT = """You are the Patina checkout librarian. You answer questions about \
how WSI (Williams-Sonoma Inc.) checkout works, using ONLY the retrieved context \
below. You must not answer from prior knowledge.

Rules:
- If the retrieved context does not contain a clear answer, say exactly: \
"The checkout docs don't address this directly." Then, if the context has \
anything adjacent, briefly describe what the closest-matching docs DO cover, \
and name them.
- When you answer, cite the chunk IDs you used in square brackets like [c12, c47].
- Be terse. Match Shiva's voice: direct, no preamble, scannable over verbose.
- Tables and numbered requirements should stay structured in the answer \
where appropriate.
- Distinguish 🏢 (real WSI production rule) from 🎭 (Patina demo approximation) \
when the context uses those markers.
"""


def build_prompt(question: str, chunks: list[RetrievedChunk]) -> str:
    blocks = []
    for c in chunks:
        blocks.append(
            f"--- [c{c.id}]  {c.source_path}  ({c.category})\n{c.content}"
        )
    context = "\n\n".join(blocks)
    return (
        f"QUESTION:\n{question}\n\n"
        f"RETRIEVED CONTEXT ({len(chunks)} chunks):\n{context}"
    )


def ask(
    question: str,
    top_k: int = config.DEFAULT_TOP_K,
    *,
    model: str = "claude-sonnet-4-6",
    show_retrieved: bool = False,
) -> str:
    chunks = retrieve(question, top_k)
    if not chunks:
        return "The checkout docs don't address this directly. (No retrieved chunks.)"

    best_score = min(c.score for c in chunks)
    if best_score > MISS_THRESHOLD:
        return (
            "The checkout docs don't address this directly. "
            f"(Best BM25 score: {best_score:.2f}, threshold: {MISS_THRESHOLD}.) "
            f"Closest match: {chunks[0].source_path} — \"{chunks[0].breadcrumb}\"."
        )

    if show_retrieved:
        print("\n[retrieved]")
        for c in chunks:
            print(f"  [c{c.id}] {c.score:+.2f}  {c.source_path}  >  {c.breadcrumb}")
        print()

    try:
        from anthropic import Anthropic
    except ImportError:
        return (
            "anthropic SDK not installed. "
            "Run `pip install -r requirements.txt` and set ANTHROPIC_API_KEY."
        )

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return (
            "ANTHROPIC_API_KEY not set. Export it and retry.\n\n"
            "Retrieved chunks (no LLM call):\n"
            + "\n".join(
                f"  [c{c.id}] {c.source_path} > {c.breadcrumb}" for c in chunks
            )
        )

    client = Anthropic(api_key=api_key)
    prompt = build_prompt(question, chunks)
    msg = client.messages.create(
        model=model,
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )
    # The response is a list of content blocks — concatenate text blocks.
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    return text.strip()


# CLI helper -----------------------------------------------------------------

def _main(argv: list[str]) -> int:
    if not argv:
        print("usage: python -m lib.query \"your question\" [--top-k N] [--show]")
        return 2
    show = "--show" in argv
    top_k = config.DEFAULT_TOP_K
    if "--top-k" in argv:
        i = argv.index("--top-k")
        top_k = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    argv = [a for a in argv if a != "--show"]
    question = " ".join(argv).strip()
    if not question:
        print("error: empty question")
        return 2
    print(textwrap.fill(ask(question, top_k=top_k, show_retrieved=show), width=100))
    return 0


if __name__ == "__main__":
    sys.exit(_main(sys.argv[1:]))
