# PATINA-074: Saved Payment Modal


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-074 |
| **Title** | Saved payment modal with card selection |
| **Epic / Theme** | Payment Method |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Modal for signed-in users to select from saved payment methods. Shows 5 saved cards
(3 active + 2 error-trigger cards), plus PayPal, Apple Pay, and Affirm options.
Card art thumbnails rendered via `CreditCardSVG`.

### Source Requirements
- REQ-PAY-003: Saved payment modal with card selection, brand/tier display

## Acceptance Criteria

- [x] Modal lists 5 saved cards from `SAVED_CARDS` in `paymentCards.js`
- [x] Each card shows: miniature card art SVG, masked number (last 4), expiry
- [x] Key Rewards Visa card uses active brand color for card art
- [x] Error-trigger cards: Visa ***0002 "Update Required", MC ***9999 "Expired" (red tint)
- [x] Default card pre-selected
- [x] "Add New Card" option
- [x] PayPal, Apple Pay, Affirm as alternative payment options
- [x] Secondary mode (`mode='secondary'`): excludes primary card for split payment
- [x] Focus trap and Escape key dismiss (WCAG 2.1)

## Dark Mode

- Modal container uses `DS.modal.container` which adapts to dark mode.

## Font Scale

- All text uses `rem` — scales with `brand.fontScale`.

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) — Sign-in
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `carouselExpand` | boolean | `false` | Auto-widen flyout to 50vw on alternative item screens. |
| `modalDisplay` | string | `flyout` | Popup shows modals centered on screen. Flyout slides panels in from the side. |
| `showScreenIds` | boolean | `false` | Show screen ID debug badges on every screen for cross-referencing. |
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |
| `splitScreen` | boolean | `false` | Side-by-side A/B comparison: Current Design on the left, your active styling mode on the right. Same cart, same brand — different experience. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.payment.heading` | modal |
| `modal.payment.selectSecond` | modal |
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |
| `rewards.goldBadge` | rewards |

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

- Component: `PaymentMethodModal.jsx`
- Data: 5 cards in `SAVED_CARDS` array in `src/data/paymentCards.js`
- Props: `selectedMethod`, `onSelect`, `onClose`, `DS`, `brand`, `rewardsTier`, `mode`, `excludeCardId`
- Max dimensions: 600px wide, max 700px height
- Screen ID: `MODAL-PAY-DEFAULT`
