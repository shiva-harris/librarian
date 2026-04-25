# PATINA-115: Pricing Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-115 |
| **Title** | Pricing engine (effective price, discounts, line totals) |
| **Epic / Theme** | Pricing & Tax |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Core pricing engine: effective unit price calculation, discount application (one sale
type per item), line total computation, and delivery surcharges.

### Source Requirements
- REQ-PRICE-001: Effective unit price formula
- REQ-PRICE-002: Discount priority (onSale > clearance > outlet)
- REQ-PRICE-007: Line total calculation

## Acceptance Criteria

- [x] Effective price: `basePrice * (1 - discount% / 100)`
- [x] Only ONE sale type active per item (checked in order: onSale, clearance, outlet)
- [x] Clearance prices snap to $.97 ending via `toClearancePrice()`
- [x] Line total: effectivePrice * quantity, rounded to nearest cent
- [x] Delivery surcharges: `calculateSurcharge(attributes, quantity)` for per-item surcharges
- [x] Zero-dollar items display "Free" via `formatPrice()` in formatting.js

## Dependencies

- None (foundational)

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

- Implementation in `src/utils/pricing.js`
- `calculateItemPrice(basePrice, attributes)` — effective unit price
- `calculateLineTotal(basePrice, quantity, attributes)` — line total
- `calculateSurcharge(attributes, quantity)` — delivery surcharges
- `calculateCartTotals(cartItems)` — full cart summary
- All pricing computed client-side (simulation shortcut noted in code)
