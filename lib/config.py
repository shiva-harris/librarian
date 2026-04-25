"""Paths, filter rules, and chunk size constants.

Single source of truth for what's in and out of the KB. Change the filter
here, re-run ingest, and the whole index follows.
"""

from __future__ import annotations

from pathlib import Path

# Paths ----------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent  # /Users/shiva/Desktop/librarian
CORPUS_ROOT = ROOT / "md"
DB_PATH = ROOT / "librarian.db"
EVAL_PATH = ROOT / "eval" / "questions.yaml"


# Chunk size bounds (in rough tokens ≈ chars/4) ------------------------------

MAX_CHUNK_TOKENS = 800   # split any section that exceeds this
MIN_CHUNK_TOKENS = 40    # merge sections smaller than this into their neighbours


# Retrieval ------------------------------------------------------------------

DEFAULT_TOP_K = 8        # how many chunks to pull per query


# Filter rules ---------------------------------------------------------------
#
# Feature dirs under docs/features/ that are Patina-tooling or out-of-scope.
# Everything else in docs/features/ is assumed to be a real checkout feature.
EXCLUDED_FEATURE_DIRS = {
    "atelier",
    "cart-builder",
    "config-export-import",
    "device-preview",
    "screen-id-navigation",
    "patina-control-panel",
    "onboarding-cinematic-intro",
    "skinned-image-filters",
    "dark-mode",
    "promotional-modes",
    "velvet-rope-gate",
    "holiday-countdown",
}

# Loose files at /md/ that are explicitly IN (the default is OUT).
INCLUDED_LOOSE_FILES = {"TEST-DATA.md"}

# Specific files under docs/ that are IN despite sitting in a mostly-excluded dir.
INCLUDED_SPECIFIC_FILES = {
    "docs/engineering/ACCESSIBILITY.md",
    "docs/data-layer/DATA-LAYER-REFERENCE.md",
    "docs/data-layer/MEASUREMENT-SURFACE.md",
}

# Files / path segments that are ALWAYS out regardless of dir.
EXCLUDED_FILENAMES = {"JIRA-REGISTER.md", "TICKET-INDEX.md"}
EXCLUDED_PATH_SEGMENTS = {"tickets"}  # any component == "tickets" → skip

# Borderline-but-included files get a tag so retrieval can demote them
# when the query isn't engineering-flavoured.
ENGINEERING_TAGGED_FILES = {
    "docs/engineering/ACCESSIBILITY.md",
    "docs/data-layer/DATA-LAYER-REFERENCE.md",
    "docs/data-layer/MEASUREMENT-SURFACE.md",
}


def rel_path(p: Path) -> str:
    """Corpus-relative path as a forward-slash string, e.g. 'docs/reference/GLOSSARY.md'."""
    return p.relative_to(CORPUS_ROOT).as_posix()


def is_included(p: Path) -> bool:
    """Decide whether a file gets indexed, per the locked v1 scope."""
    if p.suffix != ".md":
        return False
    if any(seg in EXCLUDED_PATH_SEGMENTS for seg in p.parts):
        return False
    if p.name in EXCLUDED_FILENAMES:
        return False

    rel = rel_path(p)

    # Loose root files: only the allow-list is in.
    if "/" not in rel:
        return rel in INCLUDED_LOOSE_FILES

    # docs/reference/** — all in.
    if rel.startswith("docs/reference/"):
        return True

    # docs/features/<name>/...
    if rel.startswith("docs/features/"):
        parts = rel.split("/")
        if len(parts) < 3:
            return False
        feature_dir = parts[2]
        if feature_dir in EXCLUDED_FEATURE_DIRS:
            return False
        # Only REQUIREMENTS.md and UAT.md inside each feature.
        if p.name not in {"REQUIREMENTS.md", "UAT.md"}:
            return False
        return True

    # Specific allow-list.
    return rel in INCLUDED_SPECIFIC_FILES


def category_for(p: Path) -> str:
    rel = rel_path(p)
    if "/" not in rel:
        return "loose"
    if rel.startswith("docs/reference/flowcharts/"):
        return "flowchart"
    if rel.startswith("docs/reference/"):
        return "reference"
    if rel.startswith("docs/features/"):
        if p.name == "REQUIREMENTS.md":
            return "feature-req"
        if p.name == "UAT.md":
            return "feature-uat"
        return "feature"
    if rel.startswith("docs/engineering/"):
        return "engineering"
    if rel.startswith("docs/data-layer/"):
        return "data-layer"
    return "other"


def tags_for(p: Path) -> list[str]:
    rel = rel_path(p)
    return ["engineering"] if rel in ENGINEERING_TAGGED_FILES else []


def subcategory_for(p: Path) -> str | None:
    rel = rel_path(p)
    if rel.startswith("docs/features/"):
        parts = rel.split("/")
        if len(parts) >= 3:
            return parts[2]
    return None
