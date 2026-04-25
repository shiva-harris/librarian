"""Eval harness. Loads eval/questions.yaml, runs retrieval + Claude, scores
each question on two cheap signals:

  1. retrieval_hit: did any retrieved chunk come from an `expected_source`
     file? (catches gross retrieval misses without needing ground-truth
     answers.)
  2. keyword_hit: does the generated answer contain ALL `expected_keywords`
     (case-insensitive)? (catches the LLM confidently going off-script.)

Neither is a perfect proxy, but together they're enough to spot regressions
between iterations.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

from . import config
from .query import ask, retrieve


def load_questions(path: Path = config.EVAL_PATH) -> list[dict]:
    with path.open() as f:
        return yaml.safe_load(f)


def run(
    top_k: int = config.DEFAULT_TOP_K,
    *,
    skip_llm: bool = False,
    verbose: bool = True,
) -> dict:
    questions = load_questions()
    retrieval_hits = 0
    retrieval_eligible = 0   # questions that have expected_sources
    keyword_hits = 0
    keyword_eligible = 0     # questions that have expected_keywords
    llm_calls = 0
    misses: list[dict] = []

    for i, q in enumerate(questions, start=1):
        question = q["q"]
        # Coerce to str — PyYAML silently parses bare `no`, `yes`, `on`,
        # `off` as booleans, which would break the `.lower()` match below.
        expected_sources: list[str] = [str(s) for s in q.get("expected_sources", [])]
        expected_keywords: list[str] = [str(s) for s in q.get("expected_keywords", [])]

        chunks = retrieve(question, top_k)
        sources = [c.source_path for c in chunks]
        r_hit = any(
            any(exp in s for s in sources) for exp in expected_sources
        ) if expected_sources else None

        answer = None
        k_hit = None
        if not skip_llm:
            answer = ask(question, top_k=top_k)
            llm_calls += 1
            if expected_keywords:
                low = answer.lower()
                k_hit = all(kw.lower() in low for kw in expected_keywords)

        if expected_sources:
            retrieval_eligible += 1
            if r_hit is True:
                retrieval_hits += 1
        if expected_keywords and not skip_llm:
            keyword_eligible += 1
            if k_hit is True:
                keyword_hits += 1

        if verbose:
            flags = []
            if r_hit is True:
                flags.append("R✓")
            elif r_hit is False:
                flags.append("R✗")
            if k_hit is True:
                flags.append("K✓")
            elif k_hit is False:
                flags.append("K✗")
            print(f"  [{i:2d}] {' '.join(flags):<6}  {question}")
            if r_hit is False:
                print(f"         expected sources: {expected_sources}")
                print(f"         got:              {sources[:3]}")
            if k_hit is False:
                print(f"         missing keywords: "
                      f"{[k for k in expected_keywords if k.lower() not in (answer or '').lower()]}")
                misses.append({"q": question, "answer": answer})

    n = len(questions)
    print()
    print(f"retrieval hit rate: {retrieval_hits}/{retrieval_eligible} "
          f"({100 * retrieval_hits // max(1, retrieval_eligible)}%)  "
          f"[of {n} total questions; {n - retrieval_eligible} are miss-path "
          f"cases with no expected source]")
    if not skip_llm:
        print(f"keyword hit rate:   {keyword_hits}/{keyword_eligible} "
              f"({100 * keyword_hits // max(1, keyword_eligible)}%)")
    return {
        "questions": n,
        "retrieval_eligible": retrieval_eligible,
        "retrieval_hits": retrieval_hits,
        "keyword_eligible": keyword_eligible,
        "keyword_hits": keyword_hits,
        "llm_calls": llm_calls,
        "misses": misses,
    }


if __name__ == "__main__":
    skip_llm = "--retrieval-only" in sys.argv
    run(skip_llm=skip_llm)
