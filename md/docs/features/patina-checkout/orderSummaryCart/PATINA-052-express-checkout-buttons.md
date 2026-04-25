# PATINA-052: 3rd-Party Payment Provider Buttons (Cart)


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-052 |
| **Title** | 3rd-party payment provider buttons (Apple Pay, PayPal) |
| **Epic / Theme** | Order Summary (Cart) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Apple Pay and PayPal 3rd-party payment provider buttons in the cart order summary sidebar,
always visible below the CHECKOUT CTA (not gated by a setting on cart page).

### Dark Mode
Apple Pay button inverts in dark mode: white background with `filter: invert(1)` on the
SVG (Apple's official white variant). PayPal yellow button stays yellow in both modes
(brand requirement). Border adapts: dark mode uses `#FFC439`, light uses `#d1d5db`.

### Source Requirements
- REQ-SUMMARY-003: 3rd-party payment provider buttons: Apple Pay, PayPal

## Acceptance Criteria

- [x] Apple Pay button with official SVG from `public/images/apple-pay-button.svg`
- [x] PayPal button with official branding (text-based: "PayPal Checkout")
- [x] Buttons appear below "CHECKOUT" CTA in cart sidebar
- [x] Apple Pay: black background in light mode, white in dark mode with inverted SVG
- [x] PayPal: yellow (#FFC439) background in both modes (brand guidelines)
- [x] Both buttons have hover opacity transitions
- [x] On checkout page: controlled by `expressCheckout` setting

## Dependencies

- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Order summary sidebar

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `expressCheckout` | boolean | `false` | Show Apple Pay and PayPal third-party payment buttons in the order summary sidebar. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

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

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (Worst Case scenario) |
| `CHECKOUT-DEFAULT` | Standard checkout page |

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

