# PATINA-128: Protection Plan Pricing Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-128 |
| **Title** | Protection plan pricing engine (11% of effective price) |
| **Epic / Theme** | Protection Plans (Allstate) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Calculate protection plan price as ~11% of effective unit price (sale price if on sale),
rounded to nearest dollar.

### Source Requirements
- REQ-PROT-001: ~11% of effective unit price, rounded

## Status: Implemented

## Acceptance Criteria

- [x] Plan price = `Math.round(effectiveUnitPrice * 0.11)`
- [x] Uses sale price when item is on sale, regular price otherwise
- [x] Promos do not affect protection plan base price
- [x] Rounded to nearest dollar
- [x] Plan amount shown inline on cart item rows
- [x] Price updates when item price changes

## Dependencies

- [PATINA-115](../pricingTax/PATINA-115-pricing-engine.md) — Pricing engine

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.protection.heading` | modal |
| `modal.protection.whatsCovered` | modal |
| `modal.protection.whatsNotCovered` | modal |
| `modal.protection.howToClaim` | modal |
| `modal.protection.addButton` | modal |
| `modal.allstate.heading` | modal |
| `modal.allstate.addProtection` | modal |
| `coverage.whatsLabel` | coverage |
| `protection.addButton` | protection |
| `protection.addedBadge` | protection |
| `protection.removeButton` | protection |
| `protection.detailsLink` | protection |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-ALLSTATE` | Allstate protection plan two-panel detail modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Protection plan checkbox area uses `isDark` conditional: #2e2a27 background in dark mode vs white.
- Plan details modal adapts via `DS.modal.*` tokens and `.patina-dark` CSS overrides.
- Plan comparison table borders: #3a3533 (dark) vs #e5e7eb (light) for cell separators.
- Checkmark icons in comparison: `isDark ? 'text-emerald-400' : 'text-emerald-600'` for feature indicators.

## Mobile Notes

- Plan details modal renders full-screen on mobile with `slideInUp`; centered overlay on desktop.
- Comparison table columns reduce from 3–4 to 2 on mobile; may reflow to stacked on smallest screens.
- Protection plan checkbox area appears below quantity stepper on both mobile and desktop.

## Technical Notes

- Protection plan price computed inline in `CartItemRow.jsx`
- ~11% of the effective unit price (sale price if on sale, regular otherwise)
