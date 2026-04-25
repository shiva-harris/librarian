"""SQLite store — chunks + metadata + FTS5 BM25 index in one DB file.

FTS5 is native to SQLite and has BM25 built in. `ORDER BY bm25(fts)` ASC
gives ranked results. No external vector store, no rank-bm25 dependency.
"""

from __future__ import annotations

import json
import re
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from .config import DB_PATH


SCHEMA = """
CREATE TABLE IF NOT EXISTS chunks (
    id            INTEGER PRIMARY KEY,
    source_path   TEXT    NOT NULL,
    source_title  TEXT    NOT NULL,
    breadcrumb    TEXT    NOT NULL,
    category      TEXT    NOT NULL,
    subcategory   TEXT,
    last_updated  TEXT,
    tags          TEXT    NOT NULL DEFAULT '[]',
    token_count   INTEGER NOT NULL,
    content       TEXT    NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_chunks_source ON chunks(source_path);
CREATE INDEX IF NOT EXISTS idx_chunks_category ON chunks(category);

CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
    content,
    breadcrumb,
    source_title,
    content=chunks,
    content_rowid=id,
    tokenize='porter unicode61 remove_diacritics 1'
);

-- Keep FTS in sync with chunks via triggers.
CREATE TRIGGER IF NOT EXISTS chunks_ai AFTER INSERT ON chunks BEGIN
    INSERT INTO chunks_fts(rowid, content, breadcrumb, source_title)
    VALUES (new.id, new.content, new.breadcrumb, new.source_title);
END;

CREATE TRIGGER IF NOT EXISTS chunks_ad AFTER DELETE ON chunks BEGIN
    INSERT INTO chunks_fts(chunks_fts, rowid, content, breadcrumb, source_title)
    VALUES ('delete', old.id, old.content, old.breadcrumb, old.source_title);
END;

CREATE TRIGGER IF NOT EXISTS chunks_au AFTER UPDATE ON chunks BEGIN
    INSERT INTO chunks_fts(chunks_fts, rowid, content, breadcrumb, source_title)
    VALUES ('delete', old.id, old.content, old.breadcrumb, old.source_title);
    INSERT INTO chunks_fts(rowid, content, breadcrumb, source_title)
    VALUES (new.id, new.content, new.breadcrumb, new.source_title);
END;
"""


def connect(path: Path = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
    conn.commit()


def reset(conn: sqlite3.Connection) -> None:
    """Drop and recreate the chunks + FTS tables. Cleaner than DELETE
    because FTS5 doesn't support bare DELETE on the virtual table, and
    DROP+recreate avoids dangling content rows."""
    conn.executescript(
        """
        DROP TABLE IF EXISTS chunks_fts;
        DROP TABLE IF EXISTS chunks;
        """
    )
    init_schema(conn)
    conn.commit()


@contextmanager
def db(path: Path = DB_PATH) -> Iterator[sqlite3.Connection]:
    conn = connect(path)
    try:
        init_schema(conn)
        yield conn
    finally:
        conn.close()


def insert_chunk(
    conn: sqlite3.Connection,
    *,
    source_path: str,
    source_title: str,
    breadcrumb: str,
    category: str,
    subcategory: str | None,
    last_updated: str | None,
    tags: list[str],
    token_count: int,
    content: str,
) -> int:
    cur = conn.execute(
        """
        INSERT INTO chunks
            (source_path, source_title, breadcrumb, category, subcategory,
             last_updated, tags, token_count, content)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            source_path,
            source_title,
            breadcrumb,
            category,
            subcategory,
            last_updated,
            json.dumps(tags),
            token_count,
            content,
        ),
    )
    return cur.lastrowid


_WORD_RE = re.compile(r"[A-Za-z0-9]+")

# English stopwords. Dropped from the query so they don't dilute BM25 rankings.
# BM25 already down-weights common words via IDF, but in our small corpus the
# effect isn't strong enough — "what does X mean" was ranking the X-chunk
# behind sibling chunks with similar document-frequency profiles.
_STOPWORDS = frozenset({
    "a", "an", "and", "are", "as", "at", "be", "by", "do", "does", "for",
    "from", "how", "i", "if", "in", "is", "it", "its", "me", "my", "of",
    "on", "or", "s", "that", "the", "this", "to", "what", "when", "where",
    "which", "who", "why", "will", "with", "you", "your",
})


def _tokenize_for_fts(query: str) -> list[str]:
    """Extract only word characters, lowercase, drop stopwords. FTS5's
    unicode61 tokenizer treats punctuation as separators, so stripping here
    matches what the index did at insert time and avoids weird phrase-match
    behaviour on contractions."""
    tokens = [t.lower() for t in _WORD_RE.findall(query)]
    return [t for t in tokens if t and t not in _STOPWORDS]


def search(
    conn: sqlite3.Connection,
    query: str,
    top_k: int,
    *,
    demote_tag: str | None = "engineering",
    demote_penalty: float = 0.0,
) -> list[sqlite3.Row]:
    """BM25 search. Lower bm25() = better match (SQLite convention).

    `demote_tag` adds a positive penalty to matching chunks' scores. Since
    scores are negative, adding a positive value makes them worse (closer
    to zero) — engineering-tagged rows rank lower unless the query is
    strongly aligned with that content.
    """
    tokens = _tokenize_for_fts(query)
    if not tokens:
        return []
    # OR-of-quoted-terms gives BM25 the widest match surface; ranking
    # sorts it out.
    fts_q = " OR ".join(f'"{t}"' for t in tokens)

    rows = conn.execute(
        f"""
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
        """,
        (fts_q, top_k * 3),  # over-fetch so demotion can reorder
    ).fetchall()

    # Apply tag-based demotion. BM25 scores are negative (more negative =
    # better); ADD a positive penalty to demote.
    def adjusted(r: sqlite3.Row) -> float:
        tags = json.loads(r["tags"])
        penalty = demote_penalty if (demote_tag and demote_tag in tags) else 0.0
        return r["raw_score"] + penalty

    ranked = sorted(rows, key=adjusted)[:top_k]
    return ranked


def stats(conn: sqlite3.Connection) -> dict:
    """Summary counts — for debugging and the ingest progress print."""
    row = conn.execute(
        "SELECT COUNT(*) AS chunks, COUNT(DISTINCT source_path) AS files, "
        "SUM(token_count) AS tokens FROM chunks"
    ).fetchone()
    by_cat = dict(
        conn.execute(
            "SELECT category, COUNT(*) FROM chunks GROUP BY category"
        ).fetchall()
    )
    return {
        "chunks": row["chunks"] or 0,
        "files": row["files"] or 0,
        "tokens": row["tokens"] or 0,
        "by_category": by_cat,
    }
