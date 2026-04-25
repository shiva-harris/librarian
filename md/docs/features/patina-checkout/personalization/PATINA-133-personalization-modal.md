# PATINA-133: PersonalizationModal


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-133 |
| **Title** | PersonalizationModal: 3-step editor |
| **Epic / Theme** | Personalization & Monogramming |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Three-step personalization editor: Select Design, Edit Text + Color, Summary. 8 design
templates with font families and character limits. Brand-specific color palettes.

### Source Requirements
- REQ-PERS-001: Three-step editor
- REQ-PERS-002: 8 design templates
- REQ-PERS-003: Brand-specific color palettes

## Status: Implemented

## Acceptance Criteria

- [x] Step 1: Select design from templates (3x3 grid with live web font rendering)
- [x] Step 2: Enter text + select thread color from swatches
- [x] Step 3: Summary with preview, design/text/color details, and APPLY button
- [x] Character limits enforced per design type (`maxChars` per design)
- [x] Monogram type auto-uppercases input
- [x] Brand-specific design ordering via `getDesignsForBrand(brandId)`
- [x] Brand-specific color ordering via `getColorsForBrand(brandId)`
- [x] Modal uses `useFocusTrap` for accessibility
- [x] Existing personalization data pre-populated when editing

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `giftGiver.occasion.wedding` | giftGiver |
| `giftGiver.occasion.baby` | giftGiver |
| `giftGiver.occasion.housewarming` | giftGiver |
| `giftGiver.occasion.birthday` | giftGiver |
| `giftGiver.occasion.retirement` | giftGiver |
| `giftGiver.occasion.graduation` | giftGiver |
| `giftGiver.occasion.anniversary` | giftGiver |
| `giftGiver.progress.wedding` | giftGiver |
| `giftGiver.progress.baby` | giftGiver |
| `giftGiver.progress.housewarming` | giftGiver |
| `giftGiver.progress.birthday` | giftGiver |
| `giftGiver.progress.retirement` | giftGiver |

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

- Component: `PersonalizationModal.jsx` (lazy-loaded)
- Design data: `src/data/personalizationDesigns.js`
- `getDesignsForBrand()` and `getColorsForBrand()` provide brand-ordered arrays
- `onSave()` callback returns: text, designId, designName, colorId, colorName, price
