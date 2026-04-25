# PATINA-099: Rush Shipping Breakout Display


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-099 |
| **Title** | Rush shipping breakout display |
| **Epic / Theme** | Order Summary (Checkout) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

When next-day rush shipping is selected and eligible, a breakout sub-line appears below
the Shipping & Processing line showing the rush surcharge amount.

### Source Requirements
- REQ-CHKSUM-005: Rush shipping breakout note

## Acceptance Criteria

- [x] Rush surcharge ($27.50) shown as indented sub-line below shipping (`pl-5`)
- [x] Label: "Includes +$27.50 next-day rush" with Zap icon (amber-600)
- [x] Only visible when `shippingSpeed === 'nextDay'` and `rushEligibility.eligible`
- [x] Disappears when switching back to standard
- [x] Surcharge imported from `NEXT_DAY_SURCHARGE` constant in `shippingRates.js`
- [x] Rush auto-reverts to standard when eligibility is lost (e.g., all items ineligible)

## Dependencies

- [PATINA-097](../orderSummaryCheckout/PATINA-097-checkout-order-summary.md) — Checkout summary
- [PATINA-084](../deliveryScheduling/PATINA-084-shipping-speed-selector.md) — Shipping speed

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `rushShippingToggle` | boolean | `true` | Show rush/next-day shipping option. When off, shipping speed section is hidden entirely. |

## Copy Keys

| Key | Section |
|-----|--------|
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
| `summary.yourSavings` | summary |
| `summary.shippingProcessing` | summary |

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

- `getNextDayEligibility(items)` from `src/utils/eligibility.js` determines eligibility
- `NEXT_DAY_SURCHARGE = 27.50` from `src/data/shippingRates.js`
- Surcharge added to `effectiveShippingWithRush` for total calculation
