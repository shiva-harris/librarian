# PATINA-075: Billing Address Same-as-Shipping Toggle


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-075 |
| **Title** | Billing address same-as-shipping toggle |
| **Epic / Theme** | Payment Method |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

"Billing address same as shipping" checkbox (default checked) that controls whether a
separate billing address form appears below the payment section.

### Source Requirements
- REQ-PAY-004: Billing address "Same as shipping" with separate form when unchecked

## Acceptance Criteria

- [x] Checkbox defaults to checked (`billingSameAsShipping` state, default `true`)
- [x] When checked: billing address mirrors shipping (no separate form)
- [x] When unchecked: separate billing address form appears with same field layout
- [x] Billing form respects `splitName` prop (First/Last vs Full Name)
- [x] Billing form fields: name, street, city, state dropdown, ZIP
- [x] Separated by `border-t` divider with `DS.patina.divider` styling
- [ ] Billing address used for AVS verification — **implicit** (AVS is simulated via error-trigger addresses)

## Dark Mode

- Checkbox, divider, and form fields inherit DS token adaptation.

## Font Scale

- All labels and inputs use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-073](../paymentMethod/PATINA-073-inline-payment-form.md) — Payment form
- [PATINA-067](../shippingAddress/PATINA-067-inline-address-form.md) — Address form

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitName` | boolean | `false` | Full Name = single name field (WSI default). Split Name = separate First and Last name fields. |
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

- Implemented within `InlinePaymentForm.jsx`
- `billingSameAsShipping` is local state (not lifted to App.jsx)
- `billingAddress` is local state with same field shape as shipping address
