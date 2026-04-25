# PATINA-106: Server Error Recovery Page


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-106 |
| **Title** | Server error (500) recovery page |
| **Epic / Theme** | Place Order & Validation |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Full-page error recovery screen triggered by the `simulateServerError` control panel
setting. Replaces the checkout content with a branded error page.

### Source Requirements
- REQ-ORDER-006: Server error recovery screen

## Acceptance Criteria

- [x] Triggered by `simulateServerError` setting + Place Order click
- [x] Error type: `checkoutError.type === 'server'`
- [x] Clear message: "We hit an unexpected error... Your cart has been saved and no charges were made."
- [x] "Try Again" button clears error and retries Place Order
- [x] "Return to Cart" navigation available
- [x] Cart data preserved (not cleared on error)
- [x] Full-page crash recovery screen replaces normal checkout content

## Dependencies

- [PATINA-102](../placeOrder/PATINA-102-place-order-validation.md) — Validation
- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) — Brand theming

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `simulateServerError` | boolean | `false` | Simulate a 500 server error when Place Order is clicked. Shows a crash recovery screen with retry options. |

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

## Technical Notes

- `simulateServerError` prop passed from App.jsx settings
- Server error check happens after the 1.5s processing delay
