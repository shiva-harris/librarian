# PATINA-135: Brand-Specific Color Palettes


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-135 |
| **Title** | Brand-specific color palettes |
| **Epic / Theme** | Personalization & Monogramming |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Thread/embroidery color palettes that vary by brand. Brand personality ordering:
formal styles first for PB/MG, playful styles first for PBK/PBT/DM.

### Source Requirements
- REQ-PERS-003: Brand-specific color palettes
- REQ-PERS-004: Brand personality ordering

## Status: Implemented

## Acceptance Criteria

- [x] Brand-specific color ordering via `getColorsForBrand(brandId)`
- [x] Color swatches displayed as selectable circles with Check icon on selected
- [x] PB/MG: formal/classic colors first (navy, gold, charcoal)
- [x] PBK/PBT/DM: playful/bright colors first (pink, coral, lavender)
- [x] Selected color shown in live text preview

## Dependencies

- [PATINA-133](../personalization/PATINA-133-personalization-modal.md) — PersonalizationModal

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `personalization.heading` | personalization |
| `personalization.editButton` | personalization |
| `personalization.applyButton` | personalization |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-PERSONALIZATION` | Personalization / monogramming editor modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- PersonalizationModal uses `isDark` flag for input backgrounds (#1e1b18) and preview box (#2e2a27).
- Monogram text preview renders in contrasting color: `isDark ? '#f5f0eb' : '#1f2937'` for visibility.
- Font selector dropdown uses `isDark` conditional styling for option list backgrounds and hover states.
- Color palette swatches maintain consistent appearance in both modes (colors are absolute, not theme-dependent).

## Mobile Notes

- PersonalizationModal renders full-screen on mobile with `slideInUp`; centered overlay on desktop.
- Monogram preview scales larger on mobile to show design detail in limited viewport.
- Input fields stack vertically on mobile; horizontal layout on desktop.
- Font selector becomes single-column dropdown on mobile vs multi-column on desktop.

## Technical Notes

- Color definitions in `src/data/personalizationDesigns.js`
- Each color: id, name, hex value
- `getColorsForBrand()` reorders the shared palette per-brand
