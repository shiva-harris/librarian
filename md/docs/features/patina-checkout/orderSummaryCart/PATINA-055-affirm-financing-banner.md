# PATINA-055: Affirm Financing Banner


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-055 |
| **Title** | Affirm financing banner |
| **Epic / Theme** | Order Summary (Cart) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Affirm financing message below the checkout buttons in the cart order summary.
Shows "As low as $118/month or 0% APR with [Affirm logo]. Prequalify now" followed
by a disclaimer about price and availability.

### Dark Mode
Affirm logo SVG gets `filter: brightness(0) invert(1)` in dark mode for visibility.

### Source Requirements
- REQ-SUMMARY-004: Affirm financing promotion banner with prequalification link

## Acceptance Criteria

- [x] Affirm logo inline with text from `public/images/affirm.svg`
- [x] "As low as $118/month or 0% APR" messaging
- [x] "Prequalify now" link (underlined)
- [x] Disclaimer: "Our Shopping cart reflects each item's most recent price."
- [x] Appears below Apple Pay / PayPal buttons
- [x] Dark mode: Affirm logo inverted for visibility

## Dependencies

- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Order summary sidebar

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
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

