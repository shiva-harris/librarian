# PATINA-105: AVS Mismatch Error Handling


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-105 |
| **Title** | AVS mismatch error handling |
| **Epic / Theme** | Place Order & Validation |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Handle Address Verification System mismatch errors triggered by addresses with
`triggerError: 'address'`. Shows a "Did you mean?" suggestion with a corrected
address (street number +2, last ZIP digit changed).

### Source Requirements
- REQ-ORDER-005: AVS mismatch error handling

## Acceptance Criteria

- [x] Triggered by addresses with `triggerError: 'address'` property
- [x] Shows `addressSuggestion` state with original and suggested address
- [x] Suggested address modifies street number (+2) and last ZIP digit
- [x] User can accept suggested address or keep original
- [x] Processing stops before showing suggestion

## Dependencies

- [PATINA-102](../placeOrder/PATINA-102-place-order-validation.md) — Validation

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `addressVerification` | boolean | `true` | Simulate AVS (Address Verification System) on address submit. Shows close-match or not-found modals for addresses with casing, ZIP, or suffix issues. |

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

- `addressSuggestion` state: `{ original, suggested }` — rendered as a "Did you mean?" UI
- Suggestion generated via simple regex transforms on the original address
