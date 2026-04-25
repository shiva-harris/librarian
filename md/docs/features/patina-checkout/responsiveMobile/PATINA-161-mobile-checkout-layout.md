# PATINA-161: Mobile-Responsive Checkout Layout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-161 |
| **Title** | Mobile-responsive checkout layout |
| **Epic / Theme** | Responsive & Mobile |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Checkout page renders as single column on mobile with stacked sections and bottom-placed
order summary.

### Source Requirements
- REQ-MOBILE-001: Single-column at 375px+
- REQ-MOBILE-007: Flyouts and modals overlay full viewport on mobile

## Acceptance Criteria

- [x] Single column with stacked checkout sections
- [x] Address form fields stack vertically
- [x] Payment form adapts to narrow width
- [x] Modals and flyouts overlay full viewport
- [x] No horizontal overflow
- [x] "Place Order" button full-width at bottom

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `checkout.heading` | checkout |
| `checkout.placeOrder` | checkout |
| `checkout.shippingHeading` | checkout |
| `checkout.paymentHeading` | checkout |
| `checkout.giftHeading` | checkout |
| `checkout.smsHeading` | checkout |
| `checkout.reviewHeading` | checkout |
| `checkout.legalPrefix` | checkout |
| `checkout.orderProtected` | checkout |
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Dark mode works independently of mobile layout — `isDark` and `isMobileLayout` are orthogonal properties.
- Both dark mode and mobile layout can be active simultaneously; components handle both conditions correctly.
- Dark mode CSS overrides (`.patina-dark`) apply globally regardless of viewport width.
- No mobile-specific dark palette — the warm charcoal palette works well on small screens.

## Mobile Notes

- `useMobileLayout()` hook returns `{ isMobileLayout, isTabletLayout }` — true when Device Preview is Mobile/Tablet or viewport <768px.
- `@container (max-width: 767px)` queries fire for both Device Preview (375px frame) and real mobile browsers.
- Key mobile overrides: `flex-direction: column`, `width: 100%`, `padding: 12px` (reduced from 24px), `gap: 12px` (from 16px+).
- Font sizes reduce ~1px on mobile: body goes from `text-sm` (14px) to 13px via container query.

## Technical Notes

- `CheckoutPage.jsx` uses `useMobileLayout()` context hook for responsive layout (migrated from `isMobilePreview` prop in v0.9.99.67)
- Flyout and modal components (FlyoutContainer, StorePickerFlyout) also consume `useMobileLayout()`
