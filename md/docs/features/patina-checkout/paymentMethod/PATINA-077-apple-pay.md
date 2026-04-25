# PATINA-077: Apple Pay Integration


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-077 |
| **Title** | Apple Pay integration |
| **Epic / Theme** | Payment Method |
| **Priority** | P1 |
| **Status** | Partial — logo/button only, no native integration |
| **Story Points** | _To be estimated by engineering_ |

## Description

Apple Pay 3rd-party payment button displayed on checkout page. In Patina, this is
a visual representation only (SVG logo) — no native Apple Pay sheet integration.

### Source Requirements
- REQ-PAY-006: 3rd-party payment: Apple Pay

## Acceptance Criteria

- [x] Apple Pay logo displayed in payment section header Patina
- [x] Apple Pay tab in Today payment type tabs
- [x] Apple Pay option in PaymentMethodModal
- [x] `expressCheckout` setting controls Apple Pay button in order summary
- [ ] Native Apple Pay sheet — **not implemented** (not in scope)
- [ ] Device capability detection — **not implemented** (not in scope)

## Dark Mode

- Logo SVG renders in standard colors; no dark mode adaptation needed.

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `expressCheckout` | boolean | `false` | Show Apple Pay and PayPal third-party payment buttons in the order summary sidebar. |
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

- Logo: `public/images/apple-pay.svg`
- Displayed via `<img>` tag with `h-5` class
- Today: tab shows redirect placeholder ("You'll be redirected...")
