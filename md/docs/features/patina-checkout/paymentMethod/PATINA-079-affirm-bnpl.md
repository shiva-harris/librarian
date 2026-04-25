# PATINA-079: Affirm BNPL Integration


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-079 |
| **Title** | Affirm BNPL integration (modal flow) |
| **Epic / Theme** | Payment Method |
| **Priority** | P1 |
| **Status** | Partial — logo/button only, no Affirm SDK integration |
| **Story Points** | _To be estimated by engineering_ |

## Description

Affirm Buy Now Pay Later integration as a payment option. In Patina, this is
a visual representation only — no Affirm prequalification or terms acceptance flow.

### Source Requirements
- REQ-PAY-007: Affirm BNPL integration (modal, not redirect)

## Acceptance Criteria

- [x] Affirm logo displayed in payment section header Patina
- [x] Affirm tab in Today payment type tabs
- [x] Affirm option in PaymentMethodModal
- [ ] Affirm modal for application/prequalification — **not implemented** (not in scope)
- [ ] Monthly payment estimate — **not implemented** (separate from financing choice)

## Dark Mode

- Logo SVG renders in standard colors; no dark mode adaptation needed.

## Dependencies

- [PATINA-073](../paymentMethod/PATINA-073-inline-payment-form.md) — Payment form

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `financingChoiceToggle` | boolean | `true` | Show earn-rewards vs interest-free financing choice card for orders $750+. When off, financing card is hidden. |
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
| `MODAL-LEGAL-TERMS` | Terms & Conditions legal modal |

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

- Logo: `public/images/affirm.svg`
- Today: Affirm tab with redirect placeholder
- Note: This is distinct from the $750+ financing choice (PATINA-080), which is a Key
  Rewards Visa cardholder benefit, not a third-party BNPL provider.
