# PATINA-124: ZIP-to-Zone Mapping Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-124 |
| **Title** | ZIP-to-zone mapping engine |
| **Epic / Theme** | Shipping & Delivery Costs |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Map ZIP codes to shipping zones (Local, Metro, Regional, National) for rate calculation.

### Source Requirements
- REQ-SHIP-005: ZIP code to zone mapping

## Status: Implemented

## Acceptance Criteria

- [x] ZIP code maps to one of 4 zones: local, metro, regional, national
- [x] 3-digit ZIP prefix lookup via `ZIP_ZONE_MAP` constant
- [x] CA-focused mapping: local (SF Bay Area 940-947), metro (948-954), regional (CA cities)
- [x] Unknown prefixes fall back to 'national'
- [x] Default zone: 'metro' (SF Bay Area warehouse assumed)
- [x] Zone updates when ZIP changes (recalculates shipping in real time)

## Dependencies

- None (foundational shipping data)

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

- `getZoneForZip(zip)` exported from `src/data/shippingRates.js`
- `ZIP_ZONE_MAP` maps ~25 CA-area 3-digit prefixes
- `DEFAULT_ZONE = 'metro'` for demo default
