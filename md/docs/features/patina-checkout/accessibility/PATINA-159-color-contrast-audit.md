# PATINA-159: Color Contrast Audit


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-159 |
| **Title** | Color contrast audit and hardening pass |
| **Epic / Theme** | Accessibility |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Partially Implemented

## Description

Ensure minimum 4.5:1 contrast ratio on all text. Gray-500+ on white backgrounds.
Audit all brand colors for contrast compliance.

### Source Requirements
- REQ-A11Y-010: Minimum 4.5:1 contrast ratio

## Acceptance Criteria

- [x] All body text meets 4.5:1 contrast ratio — _generally maintained with gray-700+ text_
- [x] No text lighter than gray-500 on white backgrounds — _mostly enforced; some gray-500 helper text_
- [x] All 9 brand colors tested for text readability — _brand.uiColor used for buttons, not body text_
- [x] Brand-colored buttons pass contrast requirements — _white text on brand color backgrounds_
- [x] Links distinguishable from body text (not just by color) — _LINK_COLOR #11618c + underline_
- [ ] Error text, helper text, and labels all pass contrast — _not formally audited_

## Dependencies

- [PATINA-023](../designSystem/PATINA-023-brand-color-integration.md) — Brand color integration

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Focus indicators use `outline: 2px solid #2563eb` (blue) which maintains visibility on both light and dark backgrounds.
- `.patina-dark .ring-gray-900` remaps ring color to warm off-white (#f5f0eb) for focus states on dark surfaces.
- All text contrast ratios maintained in dark mode — `getDarkBrandColor()` ensures CTA text meets WCAG AA 4.5:1 minimum.
- WCAG dark mode palette verified: primary #f5f0eb (13.2:1), secondary #d4ccc4 (8.5:1), muted #b8a99a (5.5:1) on #1a1714.

## Mobile Notes

- Skip link renders at `position: fixed top-0 left-0` on focus (WCAG 2.4.1), visible at both mobile and desktop widths.
- Focus indicators (2px solid blue) visible on all interactive elements at 375px and desktop.
- `@media (prefers-reduced-motion: reduce)` disables all animations system-wide.
- Touch targets meet WCAG 2.5.5 minimum 44×44px on mobile (buttons, checkboxes, radio inputs).

## Technical Notes

- Dark mode adds a second layer of contrast considerations: `getDarkBrandColor()` adapts
  brand colors for dark backgrounds, `adaptedBrandColor`/`adaptedCtaColor` used throughout
- Link color defined as `LINK_COLOR = '#11618c'` in `src/utils/constants.js`
- Gray scale usage: body text = `gray-700`/`800`/`900`, helper text = `gray-500`/`600`,
  disabled = `gray-400` (may need audit for 4.5:1 on white)
- A formal automated contrast audit has not been run
