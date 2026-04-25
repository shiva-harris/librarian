# PATINA-107: Swatch-Only Order Submission


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-107 |
| **Title** | Swatch-only order submission flow |
| **Epic / Theme** | Place Order & Validation |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Special submission flow for swatch-only orders: bypasses payment validation entirely,
uses 600ms processing delay (vs 1.5s), and shows "REQUEST FREE SWATCHES" CTA text.

### Source Requirements
- REQ-ORDER-008: Swatch order specifics

## Acceptance Criteria

- [x] No payment validation for swatch-only orders (fast path in `handlePlaceOrderWithValidation`)
- [x] CTA text: "REQUEST FREE SWATCHES" (uppercase) instead of "PLACE YOUR ORDER"
- [x] Shorter processing: 600ms vs 1.5s
- [x] Items filtered to swatch-only: `itemTypeId === 'freeSwatch'` or `deliveryGroupType === 'freeSwatch'`
- [x] Payment, gift, and promo sections hidden (`swatchCheckoutMode` prop)
- [x] Address still required (swatches need a shipping destination)
- [x] Promo tile suppressed (swatch orders = $0 subtotal)

## Dependencies

- [PATINA-086](../deliveryScheduling/PATINA-086-swatch-checkout-flow.md) — Swatch checkout flow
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

