# PATINA-080: $750+ Financing Choice


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-080 |
| **Title** | $750+ financing choice card (earn vs 0% APR) |
| **Epic / Theme** | Payment Method |
| **Priority** | P2 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

For orders $750+ paid with Key Rewards Visa: choice between earning 5% back or 0% APR
for 12 months. Choosing financing forfeits all rewards on that order. Mutually exclusive
with split payment.

### Source Requirements
- REQ-PAY-009: $750+ financing choice
- REQ-PAY-010: Financing forfeits all rewards
- REQ-PAY-011: Split payment and financing mutually exclusive

## Acceptance Criteria

- [x] Financing choice card appears when: `isFinancingEligible(cardId, subtotal)` — order >= $750 AND Key Rewards Visa selected
- [x] Option 1: Earn 5% back in rewards (default)
- [x] Option 2: 0% APR for 12 months with `calculateMonthlyPayment(total, 12)`
- [x] Selecting financing: rewards earn rate shows $0
- [x] Mutually exclusive with split payment (`!splitPayment.enabled` guard)
- [x] Choice persisted via `financingChoice` state ('rewards' | 'financing') in App.jsx
- [x] Visual: two selectable cards with brand-colored border on active choice

## Dark Mode

- Financing choice cards use warm charcoal gradients in dark mode.
- Active card border uses adapted brand color (`finBorderColor`).
- Gold/Silver promo tile styles adapted for dark backgrounds.

## Font Scale

- Monthly payment amount and reward estimates use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-074](../paymentMethod/PATINA-074-saved-payment-modal.md) — Saved payments
- [PATINA-148](../loyaltyProgram/PATINA-148-key-rewards-engine.md) — Key Rewards

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |
| `financingChoiceToggle` | boolean | `true` | Show earn-rewards vs interest-free financing choice card for orders $750+. When off, financing card is hidden. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.payment.heading` | modal |
| `modal.payment.selectSecond` | modal |
| `rewards.goldBadge` | rewards |
| `rewards.silverBadge` | rewards |
| `rewards.programName` | rewards |
| `rewards.earnMessage` | rewards |
| `rewards.earningMessage` | rewards |
| `rewards.switchMessage` | rewards |
| `rewards.switchHeading` | rewards |
| `rewards.upgradeMessage` | rewards |
| `rewards.newCardMessage` | rewards |
| `rewards.freeShippingMessage` | rewards |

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

- `isFinancingEligible()` and `calculateMonthlyPayment()` in `src/data/paymentCards.js`
- `financingChoice` prop on CheckoutPage, setter: `onFinancingChoiceChange`
- Enabling split payment auto-resets financing to 'rewards'
