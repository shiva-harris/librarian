"""Librarian CLI.

    python cli.py ingest                          # (re)build the index
    python cli.py ask "what is a CBCC"            # retrieve + Claude
    python cli.py ask -k 12 --show "your query"   # override top-K, show retrieved
    python cli.py eval [--retrieval-only]         # run the eval set
    python cli.py stats                           # index stats
"""

from __future__ import annotations

import argparse
import sys

from lib import config, ingest as ingest_mod, evals, store
from lib.query import ask


def main() -> int:
    p = argparse.ArgumentParser(prog="librarian")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("ingest", help="(re)build the index from the corpus")

    a = sub.add_parser("ask", help="retrieve + answer a question")
    a.add_argument("question", nargs="+")
    a.add_argument("-k", "--top-k", type=int, default=config.DEFAULT_TOP_K)
    a.add_argument("--show", action="store_true", help="print retrieved chunks")
    a.add_argument("--model", default="claude-sonnet-4-6")

    e = sub.add_parser("eval", help="run the eval harness")
    e.add_argument("--retrieval-only", action="store_true",
                   help="skip the LLM calls — just measure retrieval hit rate")
    e.add_argument("-k", "--top-k", type=int, default=config.DEFAULT_TOP_K)

    sub.add_parser("stats", help="print index stats")

    args = p.parse_args()

    if args.cmd == "ingest":
        ingest_mod.ingest()
        return 0

    if args.cmd == "ask":
        q = " ".join(args.question)
        print(ask(q, top_k=args.top_k, model=args.model, show_retrieved=args.show))
        return 0

    if args.cmd == "eval":
        evals.run(top_k=args.top_k, skip_llm=args.retrieval_only)
        return 0

    if args.cmd == "stats":
        with store.db() as conn:
            s = store.stats(conn)
        print(f"files:  {s['files']}")
        print(f"chunks: {s['chunks']}")
        print(f"tokens: ~{s['tokens']:,}")
        for cat, n in sorted(s["by_category"].items()):
            print(f"  {cat:<14} {n:>5}")
        return 0

    return 2


if __name__ == "__main__":
    sys.exit(main())
