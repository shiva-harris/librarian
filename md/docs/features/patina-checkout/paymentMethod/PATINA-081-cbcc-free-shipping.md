# PATINA-081: CBCC Free Shipping Auto-Detection


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-081 |
| **Title** | CBCC free shipping auto-detection (WS brand) |
| **Epic / Theme** | Payment Method |
| **Priority** | P2 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Automatically detect when a Key Rewards Visa is selected as payment on the Williams
Sonoma brand and apply free standard parcel shipping. Free shipping is a cardholder
benefit tied to card selection, not charge amount.

### Source Requirements
- REQ-PAY-012: CBCC free shipping detection
- REQ-PAY-013: Gift card + CBCC interaction (benefit tied to card selection)

## Acceptance Criteria

- [x] Free shipping auto-applied when: `isCbccFreeShippingEligible(cardId, brandId)` — Key Rewards Visa AND WS brand
- [x] Applies to standard parcel (UPS) shipping only — not WG, doorstep, or rush surcharge
- [x] Free shipping persists even when partial payment is by gift card (benefit tied to card selection)
- [x] Shipping line shows "FREE" when all shipping is free
- [x] Removing CBCC card reverts to calculated shipping (`cbccParcelDiscount` drops to 0)
- [x] CBCC parcel discount calculated: `shippingResult.parcelShipping` amount removed
- [x] Free shipping promo (`SHIP4FREE`) takes precedence over CBCC (zeroes all shipping, not just parcel)

## Dark Mode

- Free shipping banner adapts with dark mode text/background colors via checkout dark mode system.

## Font Scale

- Shipping line and banner text use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-074](../paymentMethod/PATINA-074-saved-payment-modal.md) — Saved payments

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `modal.payment.heading` | modal |
| `modal.payment.selectSecond` | modal |
| `rewards.goldBadge` | rewards |
| `rewards.silverBadge` | rewards |
| `rewards.programName` | rewards |
| `rewards.earnMessage` | rewards |
| `rewards.earningMessage` | rewards |
| `rewards.switchMessage` | rewards |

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

- `isCbccFreeShippingEligible()` in `src/data/paymentCards.js`
- Returns `true` when `isKeyRewardsCard(cardId) && brandId === 'williams-sonoma'`
- `cbccParcelDiscount` in CheckoutPage: equals `shippingResult.parcelShipping` when eligible
- `effectiveShipping = shippingCost - cbccParcelDiscount` (WG/doorstep fees remain)
- Rewards earned only on dollars charged to card, not gift card portion
