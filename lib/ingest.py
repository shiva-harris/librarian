"""Walk the corpus, apply the filter, chunk each included doc, write to SQLite.

Idempotent: running `ingest()` drops the existing chunks and rebuilds from
scratch. The filter lives in config.is_included; the chunker in chunk.py.
"""

from __future__ import annotations

from pathlib import Path

from . import config, store
from .chunk import chunk_document


def _walk_markdown(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if p.is_file())


def ingest(verbose: bool = True) -> dict:
    """Rebuild the index from scratch. Returns stats dict."""
    all_files = _walk_markdown(config.CORPUS_ROOT)
    included = [p for p in all_files if config.is_included(p)]
    excluded = [p for p in all_files if not config.is_included(p)]

    if verbose:
        print(
            f"[ingest] {len(included)} included / {len(excluded)} excluded "
            f"(of {len(all_files)} total .md files under {config.CORPUS_ROOT})"
        )

    with store.db() as conn:
        store.reset(conn)

        total_chunks = 0
        for p in included:
            rel = config.rel_path(p)
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                text = p.read_text(encoding="utf-8", errors="replace")

            meta, chunks = chunk_document(text)
            if not chunks:
                if verbose:
                    print(f"  (no chunks)  {rel}")
                continue

            cat = config.category_for(p)
            sub = config.subcategory_for(p)
            tags = config.tags_for(p)
            for c in chunks:
                store.insert_chunk(
                    conn,
                    source_path=rel,
                    source_title=meta.title,
                    breadcrumb=c.breadcrumb,
                    category=cat,
                    subcategory=sub,
                    last_updated=meta.last_updated,
                    tags=tags,
                    token_count=c.token_count,
                    content=c.content,
                )
            total_chunks += len(chunks)

        conn.commit()
        s = store.stats(conn)

    if verbose:
        print(
            f"[ingest] done. {s['files']} files → {s['chunks']} chunks "
            f"(~{s['tokens']:,} tokens)"
        )
        for cat, n in sorted(s["by_category"].items()):
            print(f"    {cat:<14} {n:>5}")

    return s


if __name__ == "__main__":
    ingest()
