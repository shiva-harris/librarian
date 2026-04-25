# PATINA-103: Processing Animation


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-103 |
| **Title** | Processing animation with auth simulation |
| **Epic / Theme** | Place Order & Validation |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

After clicking "Place Order," a 1.5s processing delay simulates card authorization.
During processing, the button shows a spinner + "PROCESSING..." text. A full-width
shimmer overlay also appears above the Place Order section.

Swatch checkout uses a shorter 600ms delay (no real card auth needed).

### Source Requirements
- REQ-ORDER-002: Processing animation with card authorization simulation
- REQ-ORDER-003: Order data snapshot before clearing cart

## Acceptance Criteria

- [x] Processing delay: 1.5s for normal orders, 600ms for swatch orders
- [x] Button text changes to spinner + "PROCESSING..." (uppercase)
- [x] Spinner: CSS `border`-based rotating circle (`border-white/30`, `border-t-white`)
- [x] Full-width shimmer animation overlay during processing
- [x] Both "Place Order" buttons (bottom of form + sidebar top) disabled during processing
- [x] Order data snapshot created via `onPlaceOrder({ giftCardCredit })` callback
- [x] Cart cleared after snapshot (in App.jsx)

## Dependencies

- [PATINA-102](../placeOrder/PATINA-102-place-order-validation.md) — Validation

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
| `checkout.errorServerTitle` | checkout |
| `checkout.errorServerMessage` | checkout |
| `checkout.errorDeclineTitle` | checkout |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Place order button uses `adaptedCtaColor` and `adaptedCtaTextColor` from `getDarkBrandColor()` — white text on warm brand colors.
- Button hover state adjusts opacity in dark mode for subtle interactive feedback.
- Loading spinner inherits `currentColor` from the button, so it adapts automatically.
- Error messages use `isDark` conditional: `text-red-400` (dark) vs `text-red-600` (light) for visibility.

## Mobile Notes

- Place order button stretches to full-width on mobile (`width: 100%`); constrained width on desktop.
- Button padding adjusts: `py-3` on mobile vs `py-4` on desktop via container queries.
- Form submission prevents scroll jump on mobile by disabling body scroll during processing.

