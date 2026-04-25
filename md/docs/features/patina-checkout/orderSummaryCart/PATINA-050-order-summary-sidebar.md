# PATINA-050: Order Summary Sidebar (Cart)


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-050 |
| **Title** | Order summary sidebar with real-time totals |
| **Epic / Theme** | Order Summary (Cart) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Sticky sidebar on the cart page showing: regular price, savings, subtotal, shipping
estimate, promo discount, donation, legal consent text, and "CHECKOUT" CTA. Values
update in real time on any cart change.

The sidebar adapts across all three design modes:
- **Today**: shows Regular Price, Savings, Subtotal, Shipping & Processing (TBD),
  Tax (TBD), and a production-style promo exclusions popover.
- **Patina**: shows Regular Price, Savings, Subtotal, Shipping (calculated or
  "Calculated at Checkout"), promo discount line, donation line, and disclaimer text.

### Dark Mode
In dark mode (Patina only), near-black brand colors (PB, WE) are replaced by
`DS.darkColors.brandUi` / `DS.darkColors.brandCta` for visibility. The CTA button,
promo pill, and promo toggle all use `adaptedBrandColor` / `adaptedCtaColor`.

### Source Requirements
- REQ-SUMMARY-001: Sticky sidebar with financial breakdown
- REQ-SUMMARY-002: "Proceed to Checkout" CTA
- REQ-SUMMARY-011: Legal consent text with T&C and Privacy links

## Acceptance Criteria

- [x] Sidebar is sticky (follows scroll on desktop via `md:sticky md:top-8`)
- [x] Shows: regular price (when savings > 0), savings, subtotal, shipping, promo discount
- [x] Today mode adds Shipping & Processing (TBD) and Tax (TBD) lines
- [x] "CHECKOUT" primary CTA button (brand ctaColor, uppercase, `tracking-widest`)
- [x] Legal text above CTA: Terms & Conditions and Privacy Policy as clickable buttons
- [x] All totals update instantly on quantity, attribute, or item changes
- [x] Savings line shows total discount amount (hidden when $0)
- [x] Donation tracked as separate "Charitable Donation" line item
- [x] Order ceiling error banner shown above CTA when subtotal exceeds $99,999
- [x] Promo tile suppressed when subtotal is $0 (swatch-only carts)
- [x] Dark mode: adapted brand colors for CTA, links, and promo tile

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management
- [PATINA-115](../pricingTax/PATINA-115-pricing-engine.md) — Pricing engine

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.legal.terms` | modal |
| `modal.legal.privacy` | modal |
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

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (Worst Case scenario) |
| `MODAL-LEGAL-TERMS` | Terms & Conditions legal modal |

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

- Component: `CartOrderSummary.jsx`
- Shipping calculated via `calculateShipping()` from `src/utils/pricing.js` using zone from `getZoneForZip()`
- `formatCurrency()` imported from `src/utils/formatting.js`
- Dark mode uses `DS.isDark`, `DS.darkColors.brandUi`, `DS.darkColors.brandCta`
