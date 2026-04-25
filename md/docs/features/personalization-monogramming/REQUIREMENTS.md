# Personalization & Monogramming — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

Three-step personalization editor for eligible items (pillows, towels, stockings, robes,
tote bags). Supports 8 design templates with live web font rendering, brand-specific
color palettes, and a $17 per-item surcharge. Personalized items are non-returnable with
extended delivery windows.

Consolidates PATINA-133, PATINA-134, PATINA-135, PATINA-136, and PATINA-137.

## Requirements

1. **REQ-PM-001**: Three-step modal flow:
   - Step 1: Select a design from 8 templates displayed in a 3x3 grid with live web font
     previews.
   - Step 2: Enter personalization text and select thread color from a swatch palette.
   - Step 3: Summary showing preview, design name, text, color, and an APPLY button.
2. **REQ-PM-002**: 8 design templates, each with: `id`, `name`, `type` (monogram or
   name), `fontFamily` (Google Web Font), `maxChars`, `sampleText`.
3. **REQ-PM-003**: Monogram type enforces 3-character limit with auto-uppercase.
   Name type enforces 9-character limit.
4. **REQ-PM-004**: Live preview renders the entered text in the selected font and color
   as the user types.
5. **REQ-PM-005**: Brand-specific design ordering via `getDesignsForBrand(brandId)`:
   formal/classic designs surface first for PB/MG, playful styles first for PBK/PBT/DM.
6. **REQ-PM-006**: Brand-specific color ordering via `getColorsForBrand(brandId)`:
   PB/MG lead with navy, gold, charcoal; PBK/PBT/DM lead with pink, coral, lavender.
7. **REQ-PM-007**: Color swatches displayed as selectable circles with a Check icon on the
   selected swatch.
8. **REQ-PM-008**: $17 personalization surcharge per item, displayed alongside
   personalization details in the cart row and checkout.
9. **REQ-PM-009**: Personalization details (text, design name, color) visible on both cart
   item rows and checkout delivery group items, with an "Edit Design" link to reopen the
   modal.
10. **REQ-PM-010**: Personalized items display a "Non-returnable" warning on both cart and
    checkout pages.
11. **REQ-PM-011**: Personalized items add 2 business days to the standard delivery window.
12. **REQ-PM-012**: Existing personalization data pre-populates the modal when editing.
13. **REQ-PM-013**: Modal uses `useFocusTrap` for keyboard accessibility.
14. **REQ-PM-014**: `onSave()` returns: `text`, `designId`, `designName`, `colorId`,
    `colorName`, `price`.

## Setting Keys

No dedicated setting keys. Personalization is always available on eligible item types.

## Copy Keys

| Key | Section |
|-----|---------|
| `personalization.heading` | personalization |
| `personalization.editButton` | personalization |
| `personalization.applyButton` | personalization |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-PERSONALIZATION` | Personalization / monogramming editor modal |

## Dark Mode Notes

- Input backgrounds: `isDark ? '#1e1b18' : 'white'`.
- Preview box background: `isDark ? '#2e2a27' : '#f9fafb'`.
- Monogram text preview: `isDark ? '#f5f0eb' : '#1f2937'` for contrast.
- Font selector dropdown adapts option backgrounds and hover states.
- Color palette swatches are absolute colors (not theme-dependent).

## Mobile Notes

- Modal renders full-screen on mobile with `slideInUp`; centered overlay on desktop.
- Monogram preview scales larger on mobile to show design detail.
- Input fields stack vertically on mobile; horizontal on desktop.
- Font selector becomes single-column dropdown on mobile.

## Technical Notes

- Component: `src/components/checkout/PersonalizationModal.jsx` (lazy-loaded).
- Design data: `src/data/personalizationDesigns.js`.
- Exports: `getDesignsForBrand(brandId)`, `getColorsForBrand(brandId)`.
- Google Fonts loaded via `<link>` in `index.html` (Great Vibes, Playfair Display,
  Cormorant Garamond, and others).
- Eligible item types: those with `personalizable: true` in the item type definitions.
- 5 personalizable item types: pillow, towel, stocking, robe, toteBag.
