# PATINA-104: Payment Declined Error Flow


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-104 |
| **Title** | Payment declined error flow |
| **Epic / Theme** | Place Order & Validation |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Handle payment declined errors triggered by saved cards with `triggerError: 'decline'`
or guest-entered cards whose last 4 digits match `DECLINE_LAST4`.

### Source Requirements
- REQ-ORDER-004: Payment declined error with retry and card-switch

## Acceptance Criteria

- [x] Error message: "We weren't able to process this payment. Please try a different card..."
- [x] Error type: `checkoutError.type === 'payment'`
- [x] Error clears on next Place Order attempt
- [x] Auto-dismisses after 8 seconds
- [x] Processing animation stops on decline (setIsProcessing(false) before error set)
- [x] Saved cards: Visa ***0002 (Update Required) and MC ***9999 (Expired) trigger decline
- [x] Guest checkout: last-4 matching via `DECLINE_LAST4` set

## Dependencies

- [PATINA-102](../placeOrder/PATINA-102-place-order-validation.md) — Validation
- [PATINA-073](../paymentMethod/PATINA-073-inline-payment-form.md) — Payment form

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

## Technical Notes

- `DECLINE_LAST4` from `src/data/paymentCards.js`: Set of last-4 digits that trigger decline
- `triggerError: 'decline'` property on saved card objects in `SAVED_CARDS`
