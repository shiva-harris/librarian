# PATINA-158: Live Region Audit


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-158 |
| **Title** | Live region audit (role=alert, role=status, aria-live) |
| **Epic / Theme** | Accessibility |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Partially Implemented

## Description

Ensure all dynamic content updates are announced to screen readers via appropriate
ARIA live regions.

### Source Requirements
- REQ-A11Y-006: role="alert" on error banners
- REQ-A11Y-007: role="status" + aria-live="polite" on toasts

## Acceptance Criteria

- [x] Error banners: `role="alert"` for immediate announcement (server error, GC error, promo error, WG phone alert)
- [x] Toast notifications: `role="status"`, `aria-live="polite"` (ConfirmationToasts.jsx)
- [ ] Cart total updates announced politely — _not implemented (no live region on cart totals)_
- [x] Form validation errors announced — _error messages use `role="alert"` (GiftOptionsModal, CheckoutPage)_
- [x] No live region overuse (avoid announcement spam)

## Dependencies

- None (audit of existing components)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `simulateServerError` | boolean | `false` | Simulate a 500 server error when Place Order is clicked. Shows a crash recovery screen with retry options. |

## Copy Keys

| Key | Section |
|-----|--------|
| `error.generic` | error |
| `error.serverCrash` | error |
| `error.serverCrashDesc` | error |
| `error.retryButton` | error |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-GIFT-ITEMS` | Gift options modal (message + wrap) |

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

- `role="alert"` used in: CheckoutPage (server error page, GC error, promo error, WG phone alert),
  GiftOptionsModal (email validation error)
- `role="status"` + `aria-live="polite"` used in: ConfirmationToasts.jsx (flyout resolution toasts)
- Cart sidebar total updates do not have a live region — would need `aria-live="polite"` on
  the totals container for real-time screen reader announcement
