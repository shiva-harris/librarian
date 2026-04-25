# PATINA-084: Shipping Speed Selector


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-084 |
| **Title** | Shipping speed selector (Standard / Expedited / Express / Next-Day Rush) |
| **Epic / Theme** | Delivery Display & Scheduling |
| **Priority** | P1 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Shipping speed selector on checkout. Current implementation: Standard vs Next-Day Rush
(+$27.50 flat surcharge). Rate table also defines Expedited (1.75x) and Express (3x)
tiers. Section hidden when cart contains ineligible items.

### Source Requirements
- REQ-DELIV-005: Shipping speed selection

## Acceptance Criteria

- [x] Shipping speed radio buttons on checkout
- [x] Next-Day Rush: +$27.50 flat surcharge (`NEXT_DAY_SURCHARGE`)
- [x] Order summary reflects rush surcharge in shipping line
- [x] Section hidden when any item is rush-ineligible (`rushEligibility.eligible === false`)
- [x] Auto-reset to standard when cart changes make rush ineligible
- [x] Only Ship to Home parcel items eligible for rush

## Dark Mode

- Shipping speed section inherits dark mode styling from checkout page.

## Font Scale

- Speed labels and surcharge amounts use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-085](../deliveryScheduling/PATINA-085-rush-eligibility.md) — Rush eligibility
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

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

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- DeliveryDatePicker uses `isDark` flag: dark backgrounds for selected dates, warm borders for focus states.
- Delivery window urgency text uses `isDark` conditional: `text-amber-400` (dark) vs `text-amber-600` (light).
- Calendar modal uses `DS.modal.*` tokens which adapt via `.patina-dark` CSS overrides for backgrounds, borders, text.

## Mobile Notes

- Date picker calendar renders full-width modal on mobile; inline picker or popover on desktop.
- Calendar grid cells reduce from 56px to 44px on mobile to fit within 375px viewport.
- Delivery window text stacks vertically on mobile instead of horizontal on desktop.

## Technical Notes

- `shippingSpeed` state in App.jsx ('standard' | 'nextDay')
- `NEXT_DAY_SURCHARGE = 27.50` in `src/data/shippingRates.js`
- `SHIPPING_SPEEDS` array in `shippingRates.js`: standard (1x), expedited (1.75x), express (3x)
- `rushSurcharge` computed in CheckoutPage and added to `effectiveShippingWithRush`
- `useEffect` auto-resets speed when `rushEligibility.eligible` becomes false
