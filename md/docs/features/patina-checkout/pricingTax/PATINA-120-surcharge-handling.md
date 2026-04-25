# PATINA-120: Personalization + Gift Wrap Surcharge Handling


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-120 |
| **Title** | Personalization + gift wrap surcharge handling |
| **Epic / Theme** | Pricing & Tax |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Handle per-item surcharges for personalization ($17) and gift wrap ($9.50) in the
pricing engine and order summary display.

### Source Requirements
- REQ-PRICE-008: Personalization surcharge $17
- REQ-PRICE-009: Gift wrap fee $9.50

## Status: Implemented

## Acceptance Criteria

- [x] Delivery surcharges: `attributes.deliverySurcharge * quantity` per item
- [x] `calculateSurcharge()` in pricing.js computes per-item surcharges
- [x] Surcharges included in `totalSurcharges` in `calculateCartTotals()`
- [x] Grand total includes surcharges
- [x] Personalization price ($17) shown inline on cart item rows
- [x] AK/HI surcharge ($25) shown as separate line in checkout summary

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

## Technical Notes

- `calculateSurcharge(attributes, quantity)` returns delivery surcharge amount
- Personalization surcharge handled per-item in cart item row display
- AK/HI surcharge ($25) is a checkout-only line based on shipping state
