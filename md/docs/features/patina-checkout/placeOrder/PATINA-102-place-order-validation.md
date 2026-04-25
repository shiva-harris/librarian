# PATINA-102: Place Order Validation Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-102 |
| **Title** | Place Order validation engine |
| **Epic / Theme** | Place Order & Validation |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Validates required fields before order submission. Currently validates White Glove phone
number inline (before spinning). Other validations (card decline, AVS mismatch, server
error) happen after the processing delay.

### Source Requirements
- REQ-ORDER-001: Validate address, payment, inventory
- REQ-ORDER-007: Button disabled when validation incomplete

## Acceptance Criteria

- [x] White Glove phone validation: catches missing/incomplete phone immediately
- [x] Phone error messaging adapts to styling mode (warm / current design)
- [x] Card decline: caught after 1.5s processing (saved cards with `triggerError` or guest DECLINE_LAST4)
- [x] AVS mismatch: caught after processing (addresses with `triggerError: 'address'`)
- [x] Server error: caught after processing (when `simulateServerError` setting on)
- [x] Error clears on next Place Order attempt (`setCheckoutError(null)`)
- [x] Error auto-dismisses after 8 seconds
- [x] "PLACE YOUR ORDER" button disabled during processing (`isProcessing` state)
- [x] Swatch checkout bypasses payment validation entirely

## Dependencies

- [PATINA-097](../orderSummaryCheckout/PATINA-097-checkout-order-summary.md) — Checkout summary
- [PATINA-067](../shippingAddress/PATINA-067-inline-address-form.md) — Address form
- [PATINA-073](../paymentMethod/PATINA-073-inline-payment-form.md) — Payment form

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `stylingMode` | string | `currentDesign` | Current Design: production checkout as it exists today. Trendy: rounded corners + shadows. Patina: flat but warm, polished, and spacious. Atelier patinas (in the Atelier section): Galleria and 37 others. |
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
| `furniture.phoneLabel` | furniture |
| `furniture.phoneDescription` | furniture |
| `furniture.phonePlaceholder` | furniture |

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

- `handlePlaceOrderWithValidation()` in `CheckoutPage.jsx` orchestrates all validation
- Error state stored in `checkoutError` with `type` (phone/payment/server) and `message`
- Guest decline detection via `DECLINE_LAST4` set from `paymentCards.js`
