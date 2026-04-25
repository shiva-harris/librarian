# PATINA-148: Key Rewards Tier Detection and Earn Rate Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-148 |
| **Title** | Key Rewards tier detection and earn rate engine |
| **Epic / Theme** | Loyalty Program (Key Rewards) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Detect customer's Key Rewards tier (Gold, Silver, Non-member) and calculate earn rate
based on tier and selected payment method.

### Source Requirements
- REQ-LOYALTY-001: Three tiers with earn rates
- REQ-LOYALTY-007: Earn rate matrix
- REQ-LOYALTY-008: US-only program

## Acceptance Criteria

- [x] Gold tier: 5% with Visa, 2% with other cards
- [x] Silver tier: 2% regardless of card
- [x] Non-member: 0%
- [x] Earn rate calculated on order total (gift card portion excluded)
- [ ] Rewards earned in $10 increments, 30-day vesting — _earn display uses `Math.floor(base * rate)`, no $10 rounding_
- [ ] First-time CBCC bonus: 10% on first purchase (5% + 5%) — _not implemented in Patina_
- [ ] US-only (not available on CA sites) — _Patina has no locale switching_

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) — Sign-in

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `modal.payment.heading` | modal |
| `modal.payment.selectSecond` | modal |
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-PAY-DEFAULT` | Payment method selection modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Key Rewards Gold tier color adapts: `isDark ? '#F5E1A0' : '#96700A'` for warm gold on dark.
- Rewards enrollment section uses dark card background (#2e2a27) in dark mode.
- Points earned text: `isDark ? 'text-emerald-400' : 'text-emerald-600'` for positive reinforcement.
- Key Rewards Visa card art inverts via `filter: invert(1)` in dark mode to maintain legibility.

## Mobile Notes

- Key Rewards enrollment section goes full-width on mobile; constrained column width on desktop.
- Tier badge and points display stack vertically on mobile; horizontal on desktop.
- Rewards section accordion expands full-width within the mobile content area.

## Technical Notes

- Engine: `getEarnRate(rewardsTier, cardId)` in `src/data/paymentCards.js`
- Helper: `isKeyRewardsCard(cardId)` — the Visa IS Gold membership
- Rewards tier set on sign-in from `rewardsAccounts.js` persona data
- Gold members default to Key Rewards Visa; others use Mastercard (in `App.jsx`)
- Rewards base excludes gift card credit: `Math.max(0, subtotal - giftCardCredit)`
