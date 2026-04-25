# PATINA-123: Doorstep Flat Rate


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-123 |
| **Title** | Doorstep flat rate by zone/tier |
| **Epic / Theme** | Shipping & Delivery Costs |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Doorstep delivery: one flat rate for ALL doorstep items, three tiers per zone. $49
surcharge per item.

### Source Requirements
- REQ-SHIP-003: Doorstep flat rate by zone/tier

## Status: Implemented

## Acceptance Criteria

- [x] One flat rate covers ALL doorstep items in the order
- [x] Three rate tiers per zone: upTo499, upTo999, over999
- [x] Rates: local ($59/$79/$179), metro ($69/$99/$199), regional ($99/$129/$279), national ($159/$209/$309)

## Dependencies

- [PATINA-124](../shippingCosts/PATINA-124-zip-zone-mapping.md) — ZIP-to-zone mapping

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

- `DOORSTEP_RATES` in `src/data/shippingRates.js`
- Calculation in `calculateShipping()` in `src/utils/pricing.js`
- Doorstep items accumulate `doorstepTotal` for tier selection
