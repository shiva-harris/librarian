# Patina Tools


> Created: 2026-03-25 | Last updated: 2026-03-29 | v1.0.8.7

Every tool in this directory runs standalone. No Claude tokens consumed after
the tool is built. `node whatever.cjs` and walk away.

**npm shortcuts** — most tools are aliased in `package.json`:

| Command | Tool |
|---------|------|
| `npm test` | Playwright e2e tests |
| `npm run lint:patinas` | Patina lint (antipatterns) |
| `npm run lint:copy` | Copy lint (hardcoded English) |
| `npm run validate` | Ticket completeness validator |
| `npm run audit:docs` | Feature doc scorecard |
| `npm run audit:settings` | Settings cross-reference |
| `npm run audit:tone` | ToneStyle visual + copy auditor |
| `npm run screenshots` | Batch screenshot capture (dry run) |
| `npm run sync:jira` | Regenerate JIRA registers from tickets |
| `npm run sync:portal` | Sync markdown to doc portal |
| `npm run rename` | Codebase-level term rename (dry-run by default) |

---

## Patina Generator

**`python3 docs/tools/generate-patina.py <patinaId> [options]`**

Creates a new design mode from the canonical templates in `src/layouts/_template/`.
Generates all 5 design mode components components, wires them into ds.js, copy system.js,
ControlPanel.jsx, App.jsx, and all host components. Zero manual wiring needed.

```bash
# Basic — creates patina with neutral defaults
python3 docs/tools/generate-patina.py artDeco

# With config — reads palette, fonts, tone, and 200+ copy keys from JSON
python3 docs/tools/generate-patina.py tr808 --config docs/tools/patinas/tr808.json

# Always-dark patina
python3 docs/tools/generate-patina.py artDeco --dark-first

# Dry run — shows what would change without writing anything
python3 docs/tools/generate-patina.py artDeco --dry-run
```

Config JSONs live in `docs/tools/patinas/`. Each one defines the patina's
personality: display name, palette, fonts, tone style, dark-first flag, and
copy overrides for all 200+ keys. The generator merges config values over
neutral defaults — you only need to override what's different.

**Output:** 5 layout components + wiring in 8 files. Ready to customize.

---

## Patina Lint

**`bash docs/tools/lint-patinas.sh`**

Catches common antipatterns in design mode components components. Exists because experimental design mode's
hand-customized OrderSummary used the wrong `calculateShipping` signature,
producing NaN totals. The canonical template was correct — custom code bypassed it.

Checks:
- `calculateShipping` called with bare zone instead of `{ zone }`
- `shippingResult.total` instead of `.totalShipping`
- `getSkinCopy` (legacy name, should be `copy resolver`)
- `SKIN_NAME` (legacy name, should be `PATINA_NAME`)
- Hardcoded green colors (banned from site UI)
- Hardcoded rounded corners (should be patina-specific)

Zero dependencies. Just grep.

---

## Screenshot Capture

**`node docs/tools/take-screenshots.cjs [options]`**

Automated screenshot capture for documentation. Uses Playwright to navigate
through all major app states and capture ~55 screenshots for embedding in
markdown docs. Includes an annotation engine (callout lines, zone overlays,
legends) and a GIF engine (step-by-step animated walkthroughs with progress bars).

```bash
node docs/tools/take-screenshots.cjs # Production modes
node docs/tools/take-screenshots.cjs --mode design exploration # + design exploration patinas
node docs/tools/take-screenshots.cjs --mode full # + advanced design exploration
node docs/tools/take-screenshots.cjs --group cart # Single group
node docs/tools/take-screenshots.cjs --group animatedFlows # GIF walkthroughs only
node docs/tools/take-screenshots.cjs --width 800 # Custom viewport
```

Mode tiers control which patinas get captured. Produces ~186 PNGs + 29 annotated
diagrams + 7 animated GIF walkthroughs. Annotation engine draws callout lines,
zone overlays, and legends. GIF engine captures multi-step flows with progress bars.

**Requires:** Playwright, canvas, gif-encoder-2, pngjs. Dev server on localhost:5175.

---

## Visual Regression

**`node docs/tools/visual-regression.cjs [options]`**

Comprehensive visual QA. Captures every page, modal, and flyout state for every
patina in desktop and mobile viewports. Generates a browsable HTML comparison grid
that makes it trivial to spot patinas where pages look identical to the default
(missing font, wrong colors, broken layout).

```bash
node docs/tools/visual-regression.cjs # Full run
node docs/tools/visual-regression.cjs --patinas experimental design mode,design mode # Specific patinas
node docs/tools/visual-regression.cjs --screens cart-filled,gate # Specific screens
node docs/tools/visual-regression.cjs --mobile-only # Mobile only
node docs/tools/visual-regression.cjs --no-dark # Skip dark variants
```

**Requires:** Playwright, dev server running on localhost:5173 (or whatever port Vite assigns).

See `docs/tools/VISUAL-REGRESSION-GUIDE.md` for the full walkthrough.

---

## Test Matrix

**`node docs/tools/patina-matrix-tests.cjs [options]`**

End-to-end test harness — MABL-like automated test cases across persona × patina ×
brand combinations. Each test validates a complete user flow and captures screenshots
at critical checkpoints. Failures are logged with error screenshots and a final
HTML report.

```bash
node docs/tools/patina-matrix-tests.cjs # Full matrix
node docs/tools/patina-matrix-tests.cjs --patinas experimental design mode,design mode # Specific patinas
node docs/tools/patina-matrix-tests.cjs --personas sarah,james # Specific personas
node docs/tools/patina-matrix-tests.cjs --flow checkout # Specific flow
node docs/tools/patina-matrix-tests.cjs --fast # 1 persona per patina
```

**Requires:** Playwright, dev server running on localhost:5173 (or whatever port Vite assigns).

---

## Screenshot Matrix

**`node docs/tools/patina-matrix-screenshots.cjs [options]`**

Marketing-grade screenshot capture. 16 personas × all patinas × 3–5 screens
= hundreds of screenshots for commercials, pitch decks, and stakeholder
presentations.

```bash
node docs/tools/patina-matrix-screenshots.cjs # Full matrix
node docs/tools/patina-matrix-screenshots.cjs --patinas experimental design mode,design mode # Specific patinas
node docs/tools/patina-matrix-screenshots.cjs --personas sarah,james # Specific personas
node docs/tools/patina-matrix-screenshots.cjs --brands pottery-barn # Specific brands
```

**Requires:** Playwright, dev server running on localhost:5173 (or whatever port Vite assigns).

---

## Headline Rewriter

**`node docs/tools/headline-rewriter.cjs [options]`**

Bulk headline management for the rotating headlines on the cart page. Each patina
has its own array of headlines that cycle on page load. This tool lists, counts,
validates, exports, and imports them.

```bash
node docs/tools/headline-rewriter.cjs --list # List all headline arrays
node docs/tools/headline-rewriter.cjs --count # Count per patina
node docs/tools/headline-rewriter.cjs --validate # Check for duplicates, length issues
node docs/tools/headline-rewriter.cjs --audit # Score every headline (curiosity, commanding, repetition)
node docs/tools/headline-rewriter.cjs --export # Export to JSON
node docs/tools/headline-rewriter.cjs --import headlines.json # Import from JSON
```

The `--audit` command scores each headline for curiosity keywords, commanding
endings, aphorism structure, and per-array word repetition. Grades: A+ (0 bad),
A (<10), B (<30), C (<60), D (60+). Target: A+.

---

## PDF Generator

**`python3 docs/tools/generate-pdf.py`**

Converts markdown UAT documents to PDF for stakeholder distribution. Used
primarily for `docs/features/nla-xbo-inventory/UAT.md` → `UAT.pdf`.

---

## Patina Scaffolder

**`node docs/tools/scaffold-patina.cjs <patinaId> [options]`**

Node.js alternative to `generate-patina.py`. Creates layout files from the canonical
templates and registers the new patina in all shared files. Handles the mechanical 70%
of patina creation — palette wiring, DS flags, copy keys, Control Panel registration —
so you can focus on the creative 30%: palette tuning, SVG decorations, copy/tone.

```bash
node docs/tools/scaffold-patina.cjs artDeco
node docs/tools/scaffold-patina.cjs artDeco --dark-first
node docs/tools/scaffold-patina.cjs artDeco --dry-run
```

Use this when Python is unavailable. Same output as `generate-patina.py`.

---

## Portal Sync

**`bash docs/tools/sync-docs-portal.sh`**

Auto-syncs source markdown files to the doc portal (`public/docs/md/`). Compares
source docs against their portal copies, copies new/stale files, and removes
orphaned portal copies whose source no longer exists. Reports what changed.

Runs automatically via the `prebuild` hook in `package.json`. Can also be run
manually. Respects the `PORTAL_SAFE_EXCLUSIONS` array — hand-sanitized portal
copies (CHANGELOG, CLAUDE.md, etc.) are never overwritten by auto-sync.

```bash
bash docs/tools/sync-docs-portal.sh # Manual run
npm run build # Runs automatically via prebuild
```

---

## Brand Expression Generator

**`node scripts/gen-brand-skins.cjs`**

Generates design mode components components for all 8 brand expression patinas (PB, WS, WE,
PBK, PBT, MG, RJ, GR). Creates 5 layout components per brand = 40 files total.
Run once during initial setup; re-run if the canonical template changes.

```bash
node scripts/gen-brand-skins.cjs
```

---

## Product Image Downloader

**`bash scripts/download-images.sh`**

Downloads product images from brand websites into `public/images/products/`.
Contains curated URLs for each brand × category combination. Used during initial
image collection — run once, then add images manually as needed.

```bash
bash scripts/download-images.sh
```

---

## Dev Console API

**`window.__PATINA`**

Not a CLI tool — a runtime API exposed on `window` in dev mode. Provides
programmatic access to page navigation, settings, scenarios, presets, and
screen IDs from the browser console or preview tools. Essential for automated
testing and verification workflows.

```js
window.__PATINA.goTo('checkout')
window.__PATINA.setSetting('stylingMode', 'polished')
window.__PATINA.loadPreset('quickCart')
window.__PATINA.loadScenario('nla')
window.__PATINA.goToScreenId('CART-PATINA-DARK')
```

Full reference: [PATINA-API.md](../reference/PATINA-API.md)

---

## Doc Completeness Scorecard

**`node docs/tools/doc-completeness.cjs [options]`**

Scans every feature directory under `docs/features/` and scores documentation
completeness on 5 criteria: REQUIREMENTS.md, UAT.md, JIRA-REGISTER.md,
individual ticket files, and screenshots. Cross-references against
`jira-projects.json` to catch orphans in both directions.

```bash
node docs/tools/doc-completeness.cjs # Full scorecard
node docs/tools/doc-completeness.cjs --missing # Only features below 5/5
node docs/tools/doc-completeness.cjs --feature nla-xbo-inventory # Single feature
node docs/tools/doc-completeness.cjs --json # JSON output
node docs/tools/doc-completeness.cjs --verbose # File counts for tickets/screenshots
```

Handles `design exploration/` subdirectories (each patina scored separately) and
`patina-checkout/` (unique category-subdirectory structure). Skips non-feature
entries like `e2e-tests/` and `TICKET-INDEX.md`.

---

## Copy Lint

**`node docs/tools/copy-lint.cjs [options]`**

Static analysis for hardcoded English in design exploration layout components. No browser
needed — parses source files directly. Three checks:

1. **Blocklist scan** — 17 banned English strings ("Proceed to Checkout",
 "Save for Later", "Order Summary", etc.) that should go through
 `copy resolver()`. Scans all `src/layouts/` directories.
2. **Missing copy system keys** — cross-references `copy resolver(DS, 'key')`
 call sites against keys defined in `copy system.js`. Reports keys used
 in code but never defined.
3. **Missing import check** — flags layout components with 3+ word JSX string
 literals that don't import `copy resolver`.

```bash
node docs/tools/copy-lint.cjs # Full scan
node docs/tools/copy-lint.cjs --fix # Suggest copy resolver replacements
node docs/tools/copy-lint.cjs --patina experimental design mode # Single patina
node docs/tools/copy-lint.cjs --json # JSON output
```

Exit code 1 when violations found. Suitable for CI gating.

---

## Settings Audit

**`node docs/tools/audit-settings.cjs [options]`**

Cross-references settings across 3 sources to find inconsistencies:
`DEFAULT_SETTINGS` in App.jsx, `ControlPanel.jsx` UI references, and
`USER-GUIDE.md` / `CONTROL-PANEL.md` documentation.

Catches:
- Settings with no UI toggle (defined but invisible)
- Undocumented settings (in code but not in user docs)
- Phantom settings (in UI but no default — would crash)
- Default value mismatches (docs say one thing, code says another)

```bash
node docs/tools/audit-settings.cjs # Show issues only
node docs/tools/audit-settings.cjs --verbose # Full settings list with status
node docs/tools/audit-settings.cjs --json # JSON output
node docs/tools/audit-settings.cjs --strict # Exit code 1 on issues
```

---

## ToneStyle Auditor

**`node docs/tools/tonestyle-auditor.cjs [options]`**

Audits every component for patina toneStyle compliance — both visual treatment
(fonts, casing, dark mode colors) and copy (CTAs, headlines, body text, legal
language). Parses `copy system.js` at startup to build a complete key registry
so you can do quick lookups without re-scanning.

**5 audit checks:**
1. Hardcoded `fontFamily` without `getToneStyle()` — visual identity leaks
2. Components receiving DS but missing `getToneStyle` / `copy resolver` imports
3. Hardcoded English strings that should use `copy resolver()` (45-item blocklist)
4. `copy resolver()` calls referencing undefined keys
5. Modal/overlay components without `isDark` dark mode adaptation

```bash
# Full audit
node docs/tools/tonestyle-auditor.cjs

# Single component
node docs/tools/tonestyle-auditor.cjs --component AllstateModal

# Copy key lookup — shows value for every patina that defines the key
node docs/tools/tonestyle-auditor.cjs --lookup cart.heading

# Dump all 661 copy keys grouped by section
node docs/tools/tonestyle-auditor.cjs --keys

# Per-patina coverage % with progress bars
node docs/tools/tonestyle-auditor.cjs --coverage

# Full tone style + all copy for one patina
node docs/tools/tonestyle-auditor.cjs --patina design mode

# JSON output for CI
node docs/tools/tonestyle-auditor.cjs --json

# Exit code 1 on issues (CI gate)
node docs/tools/tonestyle-auditor.cjs --strict
```

---

## Patina Pipeline Validator

**`node docs/tools/design system validator [patinaIds...] [options]`**

Comprehensive completeness validator for design exploration patinas. Checks 12 categories
across ~30 individual checks: tone definition, copy key coverage, rotating
headlines, design mode components files, DS registration, dark mode CSS, control panel
wiring, documentation, and chat FAQ awareness. The final gate before a patina
ships — if this passes with zero failures, the patina is production-ready.

```bash
node docs/tools/design system validator # Audit ALL patinas
node docs/tools/design system validator design mode # Audit one patina
node docs/tools/design system validator experimental design mode design mode design mode # Audit several
node docs/tools/design system validator --summary # Compact bar chart view
node docs/tools/design system validator --strict # Exit 1 on any FAIL (CI)
node docs/tools/design system validator --json # JSON output for tooling
```

Reads source files as text — no imports, no ESM, no dependencies. Runs in <2s
for all 40 patinas. Each patina gets a percentage score with pass/fail/warn
breakdown. The `--summary` view shows a visual bar chart of all patinas ranked
by completeness.

---

## JIRA Register Sync

**`node docs/tools/sync-jira-register.cjs [options]`**

Regenerates `JIRA-REGISTER.md` from individual ticket markdown files. The
reverse of `generate-ticket-files.cjs` — useful when tickets are edited
individually and the register needs to stay in sync.

Parses each ticket's metadata table (ID, Title, Priority, Status), sorts by
natural ID order, and generates a fresh register with ticket table, priority
counts, and status counts. Cross-references `jira-projects.json` for canonical
feature names and epics.

```bash
node docs/tools/sync-jira-register.cjs --feature social-signin # One feature
node docs/tools/sync-jira-register.cjs --all # All features
node docs/tools/sync-jira-register.cjs --dry-run # Preview changes
node docs/tools/sync-jira-register.cjs --check # Exit 1 if out of sync
```

---

## Feature Screenshot Capture

**`node docs/tools/enrich-screenshots.cjs [options]`**

Batch screenshot capture for feature ticket documentation. Reads a feature's
JIRA register, discovers screen IDs from ticket files and `screenIds.js`,
and captures default + dark + mobile variants via Playwright.

```bash
node docs/tools/enrich-screenshots.cjs --feature social-signin # One feature
node docs/tools/enrich-screenshots.cjs --all # All features
node docs/tools/enrich-screenshots.cjs --all --dry-run # Preview (no capture)
node docs/tools/enrich-screenshots.cjs --feature nla-xbo-inventory --variants dark,mobile
node docs/tools/enrich-screenshots.cjs --brand west-elm --port 5175
```

Falls back to page-level captures when no Screen IDs are available. Naming
convention: `{prefix}-{num}-{slug}[-variant].png`.

**Requires:** Playwright, dev server running.

---

## JIRA Ticket Generator

**`node docs/tools/generate-ticket-files.cjs [options]`**

Reads `JIRA-REGISTER.md` + `REQUIREMENTS.md` per feature directory and
generates individual ticket markdown files in `tickets/`. Each ticket gets
the canonical template with metadata table, description, acceptance criteria,
setting keys, copy keys, screen IDs, and stub sections for screenshots,
dark mode, and mobile notes.

```bash
node docs/tools/generate-ticket-files.cjs --feature social-signin # One feature
node docs/tools/generate-ticket-files.cjs --feature design exploration/experimental design mode # design exploration subdirectory
node docs/tools/generate-ticket-files.cjs --all # All features
```

---

## Ticket Validator

**`node docs/tools/validate-tickets.cjs [options]`**

14-check completeness validator for ticket markdown files. Reports per-feature
and aggregate results. Checks metadata, descriptions, acceptance criteria,
setting/copy/screen-ID sections, screenshot references, dark mode and mobile
notes, raw CSS classes, advanced design exploration name leaks, and cross-link resolution.

```bash
node docs/tools/validate-tickets.cjs --feature social-signin # One feature
node docs/tools/validate-tickets.cjs --all # All features
node docs/tools/validate-tickets.cjs --all --verbose # Detailed output
node docs/tools/validate-tickets.cjs --all --strict # Exit 1 on failures
```

---

## Rename

**`node docs/tools/rename.cjs [options]`**

Codebase-level term rename. Replaces a term across all source files, markdown docs,
and portal mirrors without missing instances or breaking prose. Uses a three-tier
system to distinguish safe auto-replacements from prose changes that need human review.

```bash
# Dry-run (default) — shows what would change, writes nothing
node docs/tools/rename.cjs --from "DF" --to "DM"

# With case variants — also handles df→dm automatically
node docs/tools/rename.cjs --from "DF" --to "DM" --case-variants

# Multi-word phrases
node docs/tools/rename.cjs --from "Current Design" --to "Today"

# Write Tier 1 (code) + Tier 2 (structured markdown) changes
node docs/tools/rename.cjs --from "DF" --to "DM" --apply

# Write all tiers including prose (verify output first)
node docs/tools/rename.cjs --from "DF" --to "DM" --apply --force

# Post-rename audit — find any residuals, exit 1 if found (CI-friendly)
node docs/tools/rename.cjs --verify "DF"

# Limit scope to specific file type
node docs/tools/rename.cjs --from "DF" --to "DM" --files "*.md"
```

**Three tiers:**
- **Tier 1 — Code** (`.js`, `.jsx`, `.cjs`, `.html`): string literals, identifiers, comments. Auto-applied.
- **Tier 2 — Markdown structured** (`.md`): backtick spans, table cells, headings, code fences. Auto-applied.
- **Tier 3 — Markdown prose** (`.md`): paragraph text, list items. Printed for review by default; `--force` to apply.

Tier 3 is the guard against "a regular English word gets replaced in an unexpected sentence context." The dry-run output shows each prose match with full-line context so you can spot incoherent replacements before committing.

Skips: `dist/`, `node_modules/`, `.git/`, `docs/screenshots/`, all binary file types.

`--verify` exits with code 1 when residuals are found — suitable for CI gating after a rename.

---

## Tool Philosophy

Every script follows the same principle: **Claude builds the tool, the tool
runs without Claude.** Idempotent by default. Running a script twice produces
the same result. Running a test twice catches the same bugs. If something
behaves differently on the second run, it's a bug, not a feature.

No AI tokens are consumed after a tool is built. That's the whole point.
