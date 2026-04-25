# PATINA-134: Design Template System


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-134 |
| **Title** | Design template system (8 fonts, character limits) |
| **Epic / Theme** | Personalization & Monogramming |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

8 design templates with unique font families and character limits (3 for monogram,
9 for name). Rendered using web fonts.

### Source Requirements
- REQ-PERS-002: 8 design templates with fonts and limits

## Status: Implemented

## Acceptance Criteria

- [x] 8 distinct design templates with unique web fonts
- [x] Each template: id, name, type (monogram/name), fontFamily, maxChars, sampleText
- [x] Monogram type: 3 character limit, auto-uppercase
- [x] Name type: 9 character limit
- [x] Live preview as user types (renders with selected font + color)
- [x] Google Fonts loaded via `<link>` in index.html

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

- Design definitions in `src/data/personalizationDesigns.js`
- Web fonts include: Great Vibes, Playfair Display, Cormorant Garamond, etc.
