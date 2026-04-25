# PATINA-126: Next-Day Rush Surcharge


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-126 |
| **Title** | Next-day rush surcharge |
| **Epic / Theme** | Shipping & Delivery Costs |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

$27.50 flat surcharge for next-day rush shipping, added on top of standard shipping cost.

### Source Requirements
- REQ-SHIP-007: Next-day rush $27.50 flat

## Status: Implemented

## Acceptance Criteria

- [x] `NEXT_DAY_SURCHARGE = 27.50` flat surcharge added to standard shipping
- [x] Shown as amber sub-line: "Includes +$27.50 next-day rush" with Zap icon
- [x] Applied only when `shippingSpeed === 'nextDay'` AND `rushEligibility.eligible`
- [x] Removed when switching back to standard
- [x] Rush surcharge included in `effectiveShippingWithRush` and grand total
- [x] Rush auto-reverts when eligibility lost

## Dependencies

- [PATINA-084](../deliveryScheduling/PATINA-084-shipping-speed-selector.md) — Shipping speed
- [PATINA-121](../shippingCosts/PATINA-121-standard-parcel.md) — Standard parcel

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `rushShippingToggle` | boolean | `true` | Show rush/next-day shipping option. When off, shipping speed section is hidden entirely. |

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

- `NEXT_DAY_SURCHARGE` exported from `src/data/shippingRates.js`
- Eligibility via `getNextDayEligibility()` from `src/utils/eligibility.js`
