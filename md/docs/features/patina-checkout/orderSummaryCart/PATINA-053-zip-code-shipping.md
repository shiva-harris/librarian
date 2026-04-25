# PATINA-053: ZIP Code Shipping Zone


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-053 |
| **Title** | ZIP code change with shipping zone recalculation |
| **Epic / Theme** | Order Summary (Cart) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

ZIP code and zone indicator shown below the shipping line in the order summary. ZIP is
owned by CartPage and edited inline in CartItemRow delivery lines. Changing the ZIP
recalculates shipping rates based on the new zone (Local, Metro, Regional, National).

Today mode shows "Shipping & Processing: TBD" instead of calculated rates.
Patina show actual rates or "Calculated at Checkout" depending on `cartShippingDisplay`.

### Source Requirements
- REQ-SUMMARY-006: ZIP code indicator with change/edit for shipping zone recalculation
- REQ-SUMMARY-008: Shipping display: "Calculated at Checkout" or calculated rates

## Acceptance Criteria

- [x] ZIP code displayed below shipping line as "Ship to {zip}" with zone label
- [x] ZIP/zone indicator shown only when shipping is calculated or free
- [x] `cartShippingDisplay` setting: `'checkout'` = "Calculated at Checkout", `'calculated'` = show actual cost
- [x] ZIP maps to zone via `getZoneForZip()` from `shippingRates.js` (3-digit prefix lookup)
- [x] Zones: local, metro, regional, national (CA-focused for demo)
- [x] Unknown ZIP prefixes fall back to 'national'
- [x] Free shipping (promo or natural) shows "FREE" with check icon and brand-colored truck
- [x] Today mode: "Shipping & Processing: TBD" (no calculated rates)

## Dependencies

- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Order summary sidebar
- [PATINA-124](../shippingCosts/PATINA-124-zip-zone-mapping.md) — ZIP-to-zone mapping

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `cartShippingDisplay` | string | `checkout` | How shipping costs display in the cart: At Checkout (deferred message) or Calculated (actual WSI rate). |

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

- CartOrderSummary computes `adaptedBrandColor`, `adaptedCtaColor`, and `adaptedCtaTextColor` via `getDarkBrandColor()` for dark mode.
- Promo tile uses `isDark` conditional: dark backgrounds (#2e2a27) with warm borders (#3a3533) in dark mode.
- Apple Pay / PayPal buttons invert via `filter: invert(1)` in dark mode to show light logos on dark surfaces.
- Shipping icon color uses `isDark ? DS?.darkColors?.brandUi : brand?.uiColor` for brand-aware adaptation.

## Mobile Notes

- Sidebar order summary is sticky on desktop but `position: static !important` on mobile via container query.
- Padding reduces from `p-6`/`p-7` to `p-4` on mobile for tighter spacing.
- Promo code input and Apply button stack vertically on mobile; side-by-side on desktop.
- Gift card tabs use `flex-wrap` on mobile to allow labels to wrap onto second line.

## Technical Notes

- ZIP state owned by `CartPage.jsx`, passed as prop to `CartOrderSummary.jsx`
- `getZoneForZip()` exported from `src/data/shippingRates.js`
- `calculateShipping()` from `src/utils/pricing.js` accepts zone option
