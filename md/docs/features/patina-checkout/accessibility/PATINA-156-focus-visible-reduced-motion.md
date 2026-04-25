# PATINA-156: Focus-Visible Outline and Reduced Motion CSS


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-156 |
| **Title** | Focus-visible outline + reduced motion CSS |
| **Epic / Theme** | Accessibility |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

`:focus-visible` outline on all interactive elements (2px blue, 2px offset).
`prefers-reduced-motion` disables all animations site-wide.

### Source Requirements
- REQ-A11Y-008: Focus-visible outline (2px blue, 2px offset)
- REQ-A11Y-009: Reduced motion kills all animations

## Acceptance Criteria

- [x] `:focus-visible` outline: 2px solid #2563eb, 2px offset
- [x] Applied to all interactive elements (global CSS rule)
- [x] No focus outline on mouse click (`:focus-visible` only fires for keyboard navigation)
- [x] `prefers-reduced-motion: reduce` disables all CSS transitions and animations
- [ ] JavaScript animations also check reduced motion preference — _CSS-only; JS animations not gated_
- [x] No feature requires a mouse (all keyboard-operable)

## Dependencies

- None (CSS-level implementation)

## Setting Keys

No dedicated setting keys for this ticket.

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

- CSS in `src/styles/index.css`:
  - `:focus-visible` rule at line 604: `outline: 2px solid #2563eb; outline-offset: 2px`
  - `prefers-reduced-motion: reduce` at line 562: kills `animation-duration`, `animation-iteration-count`,
    `transition-duration`, and `scroll-behavior` on all elements via `!important`
- WCAG 2.1 sections 2.4.7 (focus visible) and 2.3.3 (reduced motion)
