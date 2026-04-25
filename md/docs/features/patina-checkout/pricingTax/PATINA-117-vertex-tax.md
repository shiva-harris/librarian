# PATINA-117: Vertex Tax Integration


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-117 |
| **Title** | Vertex tax integration (item-level, category-aware) |
| **Epic / Theme** | Pricing & Tax |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented (Simplified)

## Description

Tax calculation using a fixed San Francisco combined rate (8.75%). Production would use
Vertex for item-level, jurisdiction-aware tax. B2B tax exemption is implemented.

### Simulation Shortcut
Uses a single flat rate (`SF_TAX_RATE = 0.0875`) applied to the merchandise subtotal.
Production would call Vertex or Avalara for real jurisdiction-based, category-aware rates.

### Source Requirements
- REQ-PRICE-010: Vertex integration for item-level tax
- REQ-PRICE-011: Tax exclusions
- REQ-PRICE-013: B2B tax exemption

## Acceptance Criteria

- [x] Tax calculated as `subtotal * SF_TAX_RATE` (8.75%)
- [x] Donations excluded from tax base (tax-deductible, handled in `calculateCartTotals`)
- [x] B2B exemption: $0 tax with "Apply tax exemption" button when cert matches shipping state
- [x] B2B exemption hint when certs exist but not for current state
- [x] Tax line shows "(Exempt)" badge and $0.00 in sky-600 when exemption applied
- [ ] Item-level tax by category (not implemented — flat rate used)
- [ ] Tax rate varies by jurisdiction (not implemented — fixed SF rate)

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

- `SF_TAX_RATE = 0.0875` in `src/utils/constants.js`
- B2B tax exemption via `getTaxExemption()` from `src/data/b2bAccounts.js`
- `taxExemptApplied` state toggled by button in checkout order summary
