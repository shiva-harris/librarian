# PATINA-116: Price Formatting Rules


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-116 |
| **Title** | Price formatting rules ($.97 clearance, $.99 sale, FREE display) |
| **Epic / Theme** | Pricing & Tax |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Pricing display formatting rules: clearance prices end in $.97, sale prices end in $.99,
regular prices strip trailing .00, and zero-dollar items display "FREE."

### Source Requirements
- REQ-PRICE-003: Clearance prices end in $.97
- REQ-PRICE-004: Sale prices end in $.99
- REQ-PRICE-005: Regular prices strip .00
- REQ-PRICE-006: Zero-dollar items display "FREE"

## Status: Implemented

## Acceptance Criteria

- [x] Clearance: `toClearancePrice()` rounds to nearest dollar then subtracts $0.03 → $X.97
- [x] `formatCurrency()` in formatting.js: strips trailing .00, adds commas (1234 → "1,234")
- [x] `formatPrice()`: returns "Free" for $0, otherwise "$X.XX"
- [x] Free items: "Free" text via formatPrice(), not $0.00
- [x] Formatting consistent across cart, checkout, and confirmation pages
- [x] Checkout price display: line total = `text-lg font-bold`, unit price = `text-sm font-medium`
- [x] "each" suffix shown when qty > 1

## Dependencies

- [PATINA-115](../pricingTax/PATINA-115-pricing-engine.md) — Pricing engine

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |
| `confirmation.printOrder` | confirmation |
| `confirmation.viewEmail` | confirmation |
| `confirmation.orderNumberLabel` | confirmation |
| `confirmation.emailReceiptLabel` | confirmation |
| `confirmation.printButton` | confirmation |
| `confirmation.emailPreviewButton` | confirmation |
| `confirmation.conciergeHeading` | confirmation |
| `confirmation.conciergeMessage` | confirmation |
| `confirmation.shippingDetailsHeading` | confirmation |
| `confirmation.noOrderData` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |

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

- `formatCurrency()` from `src/utils/formatting.js` — numbers without $ prefix
- `formatPrice()` from `src/utils/formatting.js` — with $ prefix, "Free" for zero
- `toClearancePrice()` from `src/utils/pricing.js` — $.97 ending for clearance
- No text-[Xpx] allowed for prices; rem-based sizing only (fontScale compliance)
