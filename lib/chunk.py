"""Markdown chunker — header-based, breadcrumb-prepended, table-aware.

Deterministic: same input → same chunks. No markdown lib; regex is enough
for the specific shape of Patina docs.

Strategy:
  1. Peel frontmatter (the `> Created: ... | Last updated: ... | vX.Y.Z` block).
  2. Strip any TOC block (a "## Table of Contents" section).
  3. Strip any Ticket-Summary tables (tickets are out of scope).
  4. Walk the header tree: every H2 section (or deeper if the H2 is huge)
     becomes a chunk. Prepend the breadcrumb (Doc Title > H2 > H3) so the
     chunk embeds with context.
  5. Merge tiny leaf chunks into their parent; split oversize ones at H3
     boundaries, then paragraph boundaries if still too big.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .config import MAX_CHUNK_TOKENS, MIN_CHUNK_TOKENS


# Rough token count ≈ chars / 4. Good enough for chunk-size gating; we're
# not budgeting against an LLM context window here.
def est_tokens(text: str) -> int:
    return max(1, len(text) // 4)


FRONTMATTER_RE = re.compile(
    r"^\s*> *Created: *([\d-]+)[^\n]*?(?:Last updated: *([\d-]+))?[^\n]*?(?:v([\d.]+))?[^\n]*\n",
    re.MULTILINE,
)

HEADER_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


@dataclass
class DocMeta:
    title: str
    last_updated: str | None = None
    version: str | None = None


@dataclass
class Section:
    level: int            # 1 for H1, 2 for H2, etc.
    heading: str          # the header text
    body: str             # body content between this header and the next same/higher header
    children: list["Section"] = field(default_factory=list)

    @property
    def token_count(self) -> int:
        return est_tokens(self.body) + sum(c.token_count for c in self.children)


def peel_frontmatter(text: str) -> tuple[DocMeta, str]:
    """Extract the `> Created: ... | Last updated: ... | v...` blockquote
    and the H1 title. Returns (meta, rest-of-text-with-those-stripped)."""
    title_match = re.search(r"^# +(.+?)\s*$", text, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else "(untitled)"

    last_updated = None
    version = None
    m = FRONTMATTER_RE.search(text)
    if m:
        # Prefer the "Last updated" if present; fall back to Created.
        last_updated = m.group(2) or m.group(1)
        version = m.group(3)
        text = text[: m.start()] + text[m.end():]

    # Also strip any other pure-quote metadata lines (`> Feature: ...`, etc.)
    # that immediately follow the title — they're helpful as chunk context
    # but shouldn't show up in the first chunk as a header-less preamble.
    # We leave them in place; they'll flow into the first section.

    return DocMeta(title=title, last_updated=last_updated, version=version), text


def strip_toc(text: str) -> str:
    """Remove a `## Table of Contents` section (up to the next H2)."""
    return re.sub(
        r"(?ms)^##\s+Table of Contents\s*$.*?(?=^##\s+|\Z)",
        "",
        text,
    )


def strip_ticket_tables(text: str) -> str:
    """Drop markdown tables whose header row contains Ticket/JIRA/TC-
    columns. These are ticket-summary pointers and tickets are out of scope.
    Keeps the surrounding prose intact."""
    def keep(match: re.Match) -> str:
        header = match.group(0).splitlines()[0].lower()
        if any(k in header for k in ("ticket", "jira", "user story")):
            return ""
        return match.group(0)

    # Match a block starting at a `|...|` header, a `|---|` separator,
    # then one or more `|...|` body rows.
    return re.sub(
        r"(?m)^\|[^\n]+\|\s*\n\|[-: |]+\|\s*\n(?:\|[^\n]*\|\s*\n?)+",
        keep,
        text,
    )


def parse_tree(text: str) -> list[Section]:
    """Build a flat list of top-level H2 sections (+ nested H3+).

    Content before the first H2 becomes a synthetic "__intro__" section at
    level 2 so it still gets indexed.
    """
    headers = list(HEADER_RE.finditer(text))

    # Everything before the first H2 is the intro. We treat H1 as doc-level
    # (already captured in DocMeta.title) and skip it as a section boundary.
    h2_plus = [h for h in headers if len(h.group(1)) >= 2]
    if not h2_plus:
        intro_body = text.strip()
        return (
            [Section(level=2, heading="__intro__", body=intro_body)]
            if intro_body
            else []
        )

    intro_end = h2_plus[0].start()
    # Strip any leading H1 from the intro.
    intro_body = HEADER_RE.sub(
        "",
        text[:intro_end],
        count=1 if headers and len(headers[0].group(1)) == 1 else 0,
    ).strip()

    sections: list[Section] = []
    if intro_body:
        sections.append(Section(level=2, heading="__intro__", body=intro_body))

    # Pair each H2+ with the slice of text until the next H2+ (or EOF).
    for i, h in enumerate(h2_plus):
        start = h.end()
        end = h2_plus[i + 1].start() if i + 1 < len(h2_plus) else len(text)
        sections.append(
            _nest_subheaders(
                level=len(h.group(1)),
                heading=h.group(2).strip(),
                body=text[start:end],
            )
        )
    return sections


def _nest_subheaders(*, level: int, heading: str, body: str) -> Section:
    """Given an H{level} section's body, split its H{level+1} children."""
    sub = HEADER_RE
    next_level_pattern = re.compile(
        rf"^({'#' * (level + 1)})\s+(.+?)\s*$", re.MULTILINE
    )
    submatches = list(next_level_pattern.finditer(body))
    if not submatches:
        return Section(level=level, heading=heading, body=body.strip())

    own_body = body[: submatches[0].start()].strip()
    section = Section(level=level, heading=heading, body=own_body)
    for i, sm in enumerate(submatches):
        s_start = sm.end()
        s_end = submatches[i + 1].start() if i + 1 < len(submatches) else len(body)
        section.children.append(
            _nest_subheaders(
                level=level + 1,
                heading=sm.group(2).strip(),
                body=body[s_start:s_end],
            )
        )
    return section


@dataclass
class Chunk:
    breadcrumb: str   # e.g. "Split Payment > Requirements > Setting Keys"
    content: str      # with breadcrumb prepended for embedding
    token_count: int


def emit_chunks(sections: list[Section], doc_title: str) -> list[Chunk]:
    """Walk the section tree and produce chunks respecting size bounds."""
    out: list[Chunk] = []
    for s in sections:
        _emit(s, [doc_title], out)
    # Merge adjacent tiny chunks under the same parent breadcrumb prefix.
    return _coalesce_small(out)


def _emit(section: Section, trail: list[str], out: list[Chunk]) -> None:
    heading = section.heading if section.heading != "__intro__" else "Overview"
    breadcrumb = " > ".join(trail + [heading])

    # A leaf (no sub-headers): emit as-is, splitting if oversize.
    if not section.children:
        if section.body.strip():
            _emit_leaf(breadcrumb, section.body, out)
        return

    # Has children: if the section's own body (text before first child) is
    # substantial, emit it as a chunk; then recurse into each child.
    if est_tokens(section.body) >= MIN_CHUNK_TOKENS:
        _emit_leaf(breadcrumb, section.body, out)
    for child in section.children:
        _emit(child, trail + [heading], out)


def _emit_leaf(breadcrumb: str, body: str, out: list[Chunk]) -> None:
    body = body.strip()
    if not body:
        return

    t = est_tokens(body)
    if t <= MAX_CHUNK_TOKENS:
        out.append(_make_chunk(breadcrumb, body))
        return

    # Oversize leaf: split on blank-line paragraph boundaries, preserving
    # table blocks as atomic units.
    for piece in _split_paragraphs(body, MAX_CHUNK_TOKENS):
        out.append(_make_chunk(breadcrumb, piece))


def _split_paragraphs(body: str, budget: int) -> list[str]:
    paras = re.split(r"\n{2,}", body)
    out: list[str] = []
    buf: list[str] = []
    buf_tokens = 0
    for p in paras:
        pt = est_tokens(p)
        if pt > budget and not buf:
            out.append(p)
            continue
        if buf_tokens + pt > budget and buf:
            out.append("\n\n".join(buf))
            buf = [p]
            buf_tokens = pt
        else:
            buf.append(p)
            buf_tokens += pt
    if buf:
        out.append("\n\n".join(buf))
    return out


def _make_chunk(breadcrumb: str, body: str) -> Chunk:
    prefix = f"[{breadcrumb}]\n\n"
    content = prefix + body
    return Chunk(
        breadcrumb=breadcrumb,
        content=content,
        token_count=est_tokens(content),
    )


def _coalesce_small(chunks: list[Chunk]) -> list[Chunk]:
    """Merge runs of tiny chunks with a shared breadcrumb prefix."""
    if not chunks:
        return chunks
    out: list[Chunk] = []
    for c in chunks:
        if (
            out
            and c.token_count < MIN_CHUNK_TOKENS
            and _shared_prefix(out[-1].breadcrumb, c.breadcrumb)
            and out[-1].token_count + c.token_count <= MAX_CHUNK_TOKENS
        ):
            merged_body = out[-1].content + "\n\n" + c.content
            out[-1] = Chunk(
                breadcrumb=out[-1].breadcrumb,
                content=merged_body,
                token_count=est_tokens(merged_body),
            )
        else:
            out.append(c)
    return out


def _shared_prefix(a: str, b: str) -> bool:
    """Do two breadcrumbs share at least a 2-level prefix (doc + H2)?"""
    ap = a.split(" > ")
    bp = b.split(" > ")
    return len(ap) >= 2 and len(bp) >= 2 and ap[:2] == bp[:2]


# Public entry point ---------------------------------------------------------

def chunk_document(text: str) -> tuple[DocMeta, list[Chunk]]:
    meta, text = peel_frontmatter(text)
    text = strip_toc(text)
    text = strip_ticket_tables(text)
    sections = parse_tree(text)
    chunks = emit_chunks(sections, meta.title)
    return meta, chunks
