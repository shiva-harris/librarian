# PATINA-098: Real-Time Summary Update Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-098 |
| **Title** | Real-time summary update engine |
| **Epic / Theme** | Order Summary (Checkout) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Order summary updates in real time on any checkout change: address selection, payment
method, promo code application, gift card apply/remove, shipping speed change, split
payment toggle, financing choice, or B2B/associate discount application.

### Source Requirements
- REQ-CHKSUM-004: Real-time update on any checkout change

## Acceptance Criteria

- [x] Summary recalculates on address change (shipping rates, AK/HI surcharge, tax exemption)
- [x] Summary recalculates on payment change (CBCC free shipping, financing, rewards rate)
- [x] Summary recalculates on promo code apply/remove
- [x] Summary recalculates on gift card/reward cert apply/remove
- [x] Summary recalculates on shipping speed change (standard vs next-day rush)
- [x] Summary recalculates on split payment amount change
- [x] Summary recalculates on financing choice toggle (rewards vs 0% APR)
- [x] No perceptible delay in updates (all useMemo-based, synchronous)
- [x] All line items stay in sync

## Dependencies

- [PATINA-097](../orderSummaryCheckout/PATINA-097-checkout-order-summary.md) — Checkout summary

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |
| `financingChoiceToggle` | boolean | `true` | Show earn-rewards vs interest-free financing choice card for orders $750+. When off, financing card is hidden. |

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

- All calculations are `useMemo`-derived from state in `CheckoutPage.jsx`
- No async calls; all pricing is client-side from hardcoded rate tables
