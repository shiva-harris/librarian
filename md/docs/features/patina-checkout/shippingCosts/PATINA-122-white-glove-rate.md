# PATINA-122: White Glove Flat Rate


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-122 |
| **Title** | White Glove flat rate by zone/threshold |
| **Epic / Theme** | Shipping & Delivery Costs |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

White Glove shipping: one flat rate for ALL WG items in the order, varying by zone and
order total threshold. $149 surcharge per item for in-home setup.

### Source Requirements
- REQ-SHIP-002: WG flat rate varies by zone and threshold

## Status: Implemented

## Acceptance Criteria

- [x] One flat rate covers ALL WG items in the order (unlimited items)
- [x] Rate varies by shipping zone (local/metro/regional/national)
- [x] Two thresholds per zone: upTo999 and over999
- [x] Rates: local ($179/$279), metro ($199/$299), regional ($229/$379), national ($309/$429)

## Dependencies

- [PATINA-124](../shippingCosts/PATINA-124-zip-zone-mapping.md) — ZIP-to-zone mapping

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `furniture.phoneLabel` | furniture |
| `furniture.phoneDescription` | furniture |
| `furniture.phonePlaceholder` | furniture |
| `furniture.phoneErrorTitle` | furniture |
| `furniture.phoneErrorMessage` | furniture |
| `furniture.phoneSubmit` | furniture |
| `furniture.smsHeading` | furniture |
| `furniture.reviewHeading` | furniture |
| `furniture.reviewSubheading` | furniture |
| `furniture.supportCopy` | furniture |
| `furniture.supportChat` | furniture |
| `furniture.whiteGloveTitle` | furniture |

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

- `WHITE_GLOVE_RATES` in `src/data/shippingRates.js`
- Calculation in `calculateShipping()` in `src/utils/pricing.js`
- WG items accumulate `whiteGloveTotal` for threshold check
