# PATINA-121: Standard Parcel Tier Calculation


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-121 |
| **Title** | Standard parcel tier calculation |
| **Epic / Theme** | Shipping & Delivery Costs |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Standard parcel shipping rates tiered by order total ($6-10% of total), with speed
multipliers. No automatic free shipping threshold — always promo-driven.

### Source Requirements
- REQ-SHIP-001: Standard parcel tiered by order total
- REQ-SHIP-008: No automatic free shipping threshold

## Status: Implemented

## Acceptance Criteria

- [x] 8 rate tiers from $6 (orders up to $15) to $30 (orders up to $300)
- [x] Orders over $300: 10% of merchandise total
- [x] Speed multiplier: standard (1.0x), expedited (1.75x), express (3.0x)
- [x] No free shipping without promo code or CBCC benefit
- [x] Rate updates when cart total changes
- [x] Free delivery types: BOPIS, Ship to Store, Digital, Free Swatch = $0

## Dependencies

- [PATINA-118](../pricingTax/PATINA-118-cart-totals-calculator.md) — Cart totals

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Shipping method cards use `isDark` conditional: #2e2a27 background with #3a3533 borders in dark mode.
- Free shipping badge: `isDark ? 'text-emerald-400' : 'text-emerald-600'` for promotional visibility.
- Shipping icon color: `isDark ? DS?.darkColors?.brandUi : brand?.uiColor` for brand-aware adaptation.
- Cost display inherits primary text color (#f5f0eb dark, #1f2937 light) from DS tokens.

## Mobile Notes

- Shipping method cards stack vertically on mobile; multi-column grid on desktop.
- Card padding reduces from `p-4` (desktop) to `p-3` (mobile).
- Delivery time text wraps to 2–3 lines on mobile; single line on desktop.
- Cost and estimated delivery time swap from side-by-side (desktop) to stacked (mobile).

## Technical Notes

- `STANDARD_PARCEL_TIERS` in `src/data/shippingRates.js`: 8 tiers (max $15/$25/$45/$65/$90/$125/$200/$300)
- `SHIPPING_SPEEDS`: standard/expedited/express with multipliers
- `PARCEL_DELIVERY_TYPES = ['shipToHome', 'perishable', 'backorder']`
- `FREE_DELIVERY_TYPES = ['bopis', 'shipToStore', 'digital', 'freeSwatch']`
