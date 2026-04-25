# PATINA-154: Skip Link and Semantic Landmarks


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-154 |
| **Title** | Skip link + semantic landmarks |
| **Epic / Theme** | Accessibility |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Skip-to-main-content link as the first focusable element. Semantic HTML landmarks
throughout all pages.

### Source Requirements
- REQ-A11Y-001: Skip-to-main-content link
- REQ-A11Y-011: Semantic HTML landmarks

## Acceptance Criteria

- [x] Skip link is the first focusable element on every page
- [x] Skip link visible on focus, hidden otherwise
- [x] Activating skip link moves focus to `#main-content`
- [x] `<main>`, `<nav>`, `<header>`, `<footer>` used in SiteChrome
- [ ] Navigation landmarks have descriptive `aria-label`s — _partial; not all navs labeled_
- [ ] All pages pass landmark validation — _not formally audited_

## Dependencies

- None (foundational)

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

- Skip link: `SiteChrome.jsx` line 42, `<a href="#main-content" className="skip-link">`
- CSS in `src/styles/index.css` (~line 575): off-screen by default, slides to top-left on focus
- Focus style: fixed position, dark background (#111827), white text, z-index 9999
- WCAG 2.1 section 2.4.1 compliance
