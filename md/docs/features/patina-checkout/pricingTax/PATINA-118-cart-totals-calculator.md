# PATINA-118: Cart Totals Calculator


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-118 |
| **Title** | Cart totals calculator (subtotal, surcharges, tax, grand total) |
| **Epic / Theme** | Pricing & Tax |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Master cart totals calculator that produces: subtotal, totalSurcharges, totalSavings,
estimatedTax, grandTotal, and donationTotal.

### Source Requirements
- REQ-PRICE-012: Grand total formula
- REQ-PRICE-014: Savings calculation

## Status: Implemented

## Acceptance Criteria

- [x] `subtotal`: sum of discounted merchandise line totals (donations excluded)
- [x] `totalSurcharges`: per-item delivery surcharges (from `attributes.deliverySurcharge`)
- [x] `totalSavings`: `(basePrice * qty) - (effectivePrice * qty)`, summed across items
- [x] `estimatedTax`: `subtotal * SF_TAX_RATE` (8.75%)
- [x] `grandTotal`: `subtotal + totalSurcharges + estimatedTax + donationTotal`
- [x] `donationTotal`: tracked separately (no discounts, no tax on donation portion)
- [x] `itemCount`: total product quantity (excludes donations)
- [x] All values rounded to nearest cent
- [x] All values update in real time (useMemo-derived)

## Dependencies

- [PATINA-115](../pricingTax/PATINA-115-pricing-engine.md) — Pricing engine
- [PATINA-117](../pricingTax/PATINA-117-vertex-tax.md) — Tax engine

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Tax and pricing labels use `isDark` conditional: `#b8a99a` (warm muted) in dark mode vs `#6b7280` (light gray).
- Subtotal line uses primary text color: `isDark ? '#f5f0eb' : '#1f2937'`.
- Tax detail breakdown text uses muted dark tone (#7a726b) for secondary information in dark mode.
- Currency formatting inherits from parent text color — no special dark handling needed.

## Mobile Notes

- Pricing summary lines maintain horizontal label–value layout on both mobile and desktop (`text-right` alignment).
- Tax breakdown detail accordion stacks on mobile; values right-aligned.
- Font sizes may reduce from `text-sm` to `text-xs` on mobile for summary sidebar fit.

## Technical Notes

- `calculateCartTotals(cartItems)` in `src/utils/pricing.js`
- Returns object: `{ subtotal, totalSurcharges, totalSavings, estimatedTax, grandTotal, itemCount, donationTotal }`
- Note: shipping and promo/GC credits are handled separately in CheckoutPage.jsx (not in calculateCartTotals)
