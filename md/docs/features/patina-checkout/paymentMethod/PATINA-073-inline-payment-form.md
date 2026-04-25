# PATINA-073: Inline Payment Form


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-073 |
| **Title** | Inline payment form with card type auto-detection |
| **Epic / Theme** | Payment Method |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Inline payment form for guest checkout: card number (auto-formatted with spaces),
expiry (MM/YY), CVV (masked), and cardholder name. Card type (Visa, MC, Amex, Discover)
auto-detected from number prefix. Today mode includes payment type tabs
(Credit Card, PayPal, Venmo, Apple Pay, Affirm).

### Source Requirements
- REQ-PAY-001: Inline payment form fields
- REQ-PAY-002: Card type auto-detection

## Acceptance Criteria

- [x] Card number field with auto-formatting (`formatCardNumber()`)
- [x] Card type badge auto-detected from prefix (4=Visa, 5=MC, 3=Amex, 6=Discover) with colored label
- [x] Expiry field: MM/YY format (`formatExpiry()`)
- [x] CVV field: masked (password type), 3 digits standard, 4 for Amex
- [x] Cardholder name ("Name on Card") field
- [x] Billing address: "Same as shipping" checkbox (default checked)
- [x] Separate billing form when unchecked (same field layout as shipping)
- [x] Today: payment type tabs (Credit Card | PayPal | Venmo | Apple Pay | Affirm)
- [x] Non-credit-card tabs show redirect placeholder message
- [x] Today: "Split payment with a second card" link
- [x] 3rd-party payment provider logos (Apple Pay, PayPal, Affirm) in header Patina

## Dark Mode

- Form tokens (`DS.input.inline`, `DS.input.inlineLabel`) adapt via DS layer.
- Billing address divider uses `DS.patina.divider`.

## Font Scale

- All labels and inputs use `rem` — scale with `brand.fontScale`.
- Card number uses `font-mono tracking-wider` for readability.

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout
- [PATINA-021](../designSystem/PATINA-021-form-tokens.md) — Form tokens

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitName` | boolean | `false` | Full Name = single name field (WSI default). Split Name = separate First and Last name fields. |
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.payment.heading` | modal |
| `modal.payment.selectSecond` | modal |
| `payment.bookHeading` | payment |
| `payment.addNew` | payment |
| `payment.endingIn` | payment |
| `payment.expires` | payment |
| `payment.cvnLabel` | payment |
| `payment.errorDeclined` | payment |
| `payment.errorCvv` | payment |
| `payment.errorFunds` | payment |
| `payment.errorTimeout` | payment |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `MODAL-PAY-DEFAULT` | Payment method selection modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- PaymentMethodModal gates dark styling via `isDark = DS?.isDark`.
- Saved card tiles use `isDark` conditional for divider colors: `#3a3533` (dark) vs `border-gray-200` (light).
- PayPal and Apple Pay buttons get `filter: invert(1)` in dark mode to invert logos on dark backgrounds.
- Card art backgrounds adapt: brand-colored card surface with white text in both modes maintains contrast.

## Mobile Notes

- Payment modal renders full-screen on mobile with `slideInUp` animation; centered overlay on desktop.
- Card tile grid single-column on mobile vs 2-column on desktop via container query override.
- Card art image height constrained to ~100px on mobile vs 150px desktop.
- Modal padding reduces to `p-4` on mobile from `p-6` desktop.

## Technical Notes

- Component: `InlinePaymentForm.jsx` (extracted from CheckoutPage)
- Props: `payment`, `onChange`, `DS`, `brand`, `guestAddress`, `splitName`
- Card detection: `detectCardType()` from `utils/pricing.js`
- Imports `US_STATES` from `InlineAddressForm.jsx` for billing address state dropdown
- Container uses `DS.input.inlineMaxWidth` (not full-width like Today address form)
