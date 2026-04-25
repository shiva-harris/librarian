# PATINA-125: AK/HI Surcharge


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-125 |
| **Title** | AK/HI surcharge |
| **Epic / Theme** | Shipping & Delivery Costs |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

$25 flat surcharge for Alaska and Hawaii shipping addresses, displayed as a separate
line item in the order summary.

### Source Requirements
- REQ-SHIP-006: Alaska/Hawaii $25 flat surcharge
- REQ-CHKSUM-008: AK/HI surcharge as separate line item

## Status: Implemented

## Acceptance Criteria

- [x] $25 flat surcharge for AK/HI addresses
- [x] Shown as separate line: "Alaska Surcharge" or "Hawaii Surcharge" with $25.00
- [x] Applied automatically when `selectedAddress.state` is 'AK' or 'HI'
- [x] Removed when address changed to contiguous US
- [x] Surcharge included in grand total

## Dependencies

- [PATINA-124](../shippingCosts/PATINA-124-zip-zone-mapping.md) — ZIP-to-zone mapping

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

- `isLongDistance` computed from `selectedAddress.state === 'AK' || 'HI'`
- Rendered in checkout order summary section of `CheckoutPage.jsx`
