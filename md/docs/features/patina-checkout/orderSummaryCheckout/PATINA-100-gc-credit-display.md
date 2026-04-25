# PATINA-100: Gift Card Credit Display


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-100 |
| **Title** | Gift card credit display (itemized + combined) |
| **Epic / Theme** | Order Summary (Checkout) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Show applied gift card and reward certificate credits in the checkout order summary.
Displays are context-aware: single GC shows masked number, multiple GCs show count,
mixed GC + RC show separate lines with proportional allocation.

### Source Requirements
- REQ-CHKSUM-007: Gift card/reward cert credit itemized + combined line

## Acceptance Criteria

- [x] Single gift card: "Gift Card (****XXXX)" with credit amount
- [x] Multiple gift cards: "Gift Cards (N)" with combined credit
- [x] Single reward cert: "Reward Certificate (****XXXX)" with credit amount
- [x] Multiple reward certs: "Reward Certificates (N)" with combined credit
- [x] Mixed GC + RC: separate lines with proportionally allocated credits
- [x] Credit amounts reduce grand total (floor at $0)
- [x] Rewards earned only on card-charged dollars (excludes GC credit)
- [x] Promo tile suppressed when gift cards cover entire order

## Dependencies

- [PATINA-097](../orderSummaryCheckout/PATINA-097-checkout-order-summary.md) — Checkout summary
- [PATINA-094](../promoCodesGiftCards/PATINA-094-gift-card-redemption.md) — GC redemption

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Order summary sidebar inherits dark mode from CheckoutPage — `isDark` flag gates all color adaptations.
- Summary cards use `DS.card.base` → #242120 background in dark mode.
- Subtotal, shipping, and tax lines use `isDark` conditional text: #f5f0eb (dark) vs #1f2937 (light).
- Order total box uses `adaptedCtaColor` background with warm borders (#3a3533) in dark mode.

## Mobile Notes

- Order summary moves from right sidebar to below main content on mobile via container `order:` property.
- Width changes from `flex-1` / `300px` (desktop) to `100% !important` (mobile).
- Sticky position removed on mobile: `position: static !important`.
- Padding reduces from `p-6`/`p-7` to `p-4` on mobile.

## Technical Notes

- `appliedCards` array filtered by `type !== 'rewardCert'` to separate GCs from RCs
- Proportional allocation: `giftCardCredit * (gcTotal / rawTotal)` for mixed types
- `giftCardCredit` caps at the total amount owed (no overpayment)
