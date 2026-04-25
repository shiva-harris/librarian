# PATINA-091: Promo Code Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-091 |
| **Title** | Promo code entry, validation, and display (cart + checkout) |
| **Epic / Theme** | Promo Codes & Gift Cards |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Promo code validation engine supporting three promo types (percentage off, flat dollar off,
free shipping). One customer-entered code per order. State shared between cart and checkout
pages via App.jsx.

### Source Requirements
- REQ-PROMO-001 through REQ-PROMO-008

## Acceptance Criteria

- [x] One customer-entered promo code per order
- [x] Three promo types: percent, flat, freeShipping (from `PROMO_CODES` dictionary)
- [x] 6 demo codes: SAVE10, SAVE20, WELCOME15, SHIP4FREE, TAKE25, VIP50
- [x] Applied promo: success display with code, label, discount amount, remove button
- [x] Invalid code: inline error message
- [x] Promo state shared between cart and checkout (lifted to App.jsx):
  - `appliedPromo`, `promoInput`, `promoError`, `onApplyPromo`, `onClearPromo`, `onPromoInputChange`
- [x] 450ms simulated loading shimmer on apply (simulation shortcut)
- [x] Percent discount: `Math.round(subtotal * (value / 100) * 100) / 100`
- [x] Flat discount: capped at subtotal (`Math.min(value, subtotal)`)
- [x] Free shipping: zeroes all shipping (overrides CBCC partial)

## Dark Mode

- Promo section inherits dark mode styling from checkout/cart page.
- Apply button uses `brandColor` which adapts in dark mode.

## Font Scale

- Promo input, labels, and discount display use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Cart summary
- [PATINA-097](../orderSummaryCheckout/PATINA-097-checkout-order-summary.md) — Checkout summary

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `giftCard.heading` | giftCard |
| `giftCard.description` | giftCard |
| `giftCard.physical` | giftCard |
| `giftCard.egift` | giftCard |
| `giftCard.addedConfirm` | giftCard |
| `error.generic` | error |
| `error.serverCrash` | error |
| `error.serverCrashDesc` | error |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (Worst Case scenario) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Promo input field uses `isDark` conditional: background #1e1b18 with border #3a3533 in dark mode.
- Applied promo badges use dark background (#2e2a27) with warm text (#f5f0eb) in dark mode.
- Gift card balance display uses gold styling: `isDark ? 'text-amber-400' : 'text-amber-600'`.
- Savings text adapts for visibility on dark surfaces.

## Mobile Notes

- Promo input and Apply button stack vertically on mobile; side-by-side on desktop.
- Applied promo badges wrap to multiple rows on mobile due to narrow viewport.
- Gift card entry tabs go full-width stacked on mobile vs horizontal tabs on desktop.

## Technical Notes

- `PROMO_CODES` dictionary in `src/data/promoCodes.js`
- Promo state lifted to App.jsx, passed as props to both CartPage and CheckoutPage
- `promoDiscount` computed in CheckoutPage: applied after sale discounts, before tax
- `promoLoading` is local to CheckoutPage (transient UI shimmer)
