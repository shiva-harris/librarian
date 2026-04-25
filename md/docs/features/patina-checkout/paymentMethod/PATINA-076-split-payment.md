# PATINA-076: Split Tender


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-076 |
| **Title** | Split payment (2 cards with amount allocation) |
| **Epic / Theme** | Payment Method |
| **Priority** | P2 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Allow splitting payment across 2 credit cards with custom amount allocation. Balance
auto-calculates on the second card. Split payment and financing are mutually exclusive.
CBCC recognition works on either card (either card = Gold tier for earn rate).

### Source Requirements
- REQ-PAY-005: Split payment across 2 cards
- REQ-PAY-011: Split payment and financing are mutually exclusive

## Acceptance Criteria

- [x] "Use a second card" / "Split payment with a second card" toggle
- [x] Second card: inline guest entry (card number, expiry, CVV) or saved card via modal
- [x] Amount allocation: second card amount input, first card gets remainder
- [x] Second card amount auto-formatted as currency
- [x] Order summary shows per-card breakdown (Card 1 amount, Card 2 amount)
- [x] Financing option disabled when split payment is active
- [x] Split payment option disabled when financing is active (mutual exclusion)
- [x] CBCC on either card triggers Gold earn rate (`isKeyRewardsCard` check on both)
- [x] PaymentMethodModal in `mode='secondary'` excludes primary card

## Dark Mode

- Split payment section inherits dark mode styling from checkout page.
- Card amount displays use adapted text colors.

## Font Scale

- Amount inputs and card labels use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-073](../paymentMethod/PATINA-073-inline-payment-form.md) — Payment form
- [PATINA-074](../paymentMethod/PATINA-074-saved-payment-modal.md) — Saved payment modal

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.payment.heading` | modal |
| `modal.payment.selectSecond` | modal |
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |
| `summary.freeShipping` | summary |
| `summary.regularPrice` | summary |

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

- State: `splitPayment = { enabled, secondCardId, secondCardAmount, secondCardGuest }` in App.jsx
- `onSplitPaymentChange` and `onOpenSecondCardModal` props on CheckoutPage
- Enabling split auto-resets financing to 'rewards' via `onFinancingChoiceChange`
- CBCC auth ordering: CBCC card is authorized last (business rule)
