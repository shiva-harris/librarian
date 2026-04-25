# PATINA-119: Savings Calculation and Display


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-119 |
| **Title** | Savings calculation and display |
| **Epic / Theme** | Pricing & Tax |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Calculate and display total savings: difference between original prices and discounted
prices across all cart items.

### Source Requirements
- REQ-PRICE-014: Savings calculation
- REQ-SUMMARY-009: Savings line item in order summary

## Status: Implemented

## Acceptance Criteria

- [x] Per-item savings: `(basePrice * qty) - (effectivePrice * qty)`
- [x] Total savings: sum across all discounted items (donations excluded)
- [x] Cart sidebar: "Your Savings" line in red-600 with Tag icon (hidden when $0)
- [x] Cart sidebar: "Regular Price" line shown above savings when savings > 0
- [x] Checkout sidebar: "Your Savings" line in red-600 with Tag icon
- [x] Savings updates in real time on cart changes

## Dependencies

- [PATINA-115](../pricingTax/PATINA-115-pricing-engine.md) — Pricing engine

## Setting Keys

No dedicated setting keys for this ticket.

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

- Tax and pricing labels use `isDark` conditional: `#b8a99a` (warm muted) in dark mode vs `#6b7280` (light gray).
- Subtotal line uses primary text color: `isDark ? '#f5f0eb' : '#1f2937'`.
- Tax detail breakdown text uses muted dark tone (#7a726b) for secondary information in dark mode.
- Currency formatting inherits from parent text color — no special dark handling needed.

## Mobile Notes

- Pricing summary lines maintain horizontal label–value layout on both mobile and desktop (`text-right` alignment).
- Tax breakdown detail accordion stacks on mobile; values right-aligned.
- Font sizes may reduce from `text-sm` to `text-xs` on mobile for summary sidebar fit.

