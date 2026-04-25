# Promo Code Engine — Requirements

> Feature: promo-code-engine | Source: PATINA-091, PATINA-092, PATINA-093 | Status: Done (v0.9.30+)

## Description

Three-layer promotional discount system: customer-entered promo codes, discount stacking
rules, and system-applied automatic promos. Supports percentage off, flat dollar off, and
free shipping discount types. State is shared between cart and checkout pages via App.jsx
so a promo applied on the cart page persists into checkout.

The engine models a simplified version of WSI's real promo rules engine. Production supports
SKU inclusions/exclusions, payment type gates, minimum cart amounts, brand restrictions, and
category targeting — that complexity is out of scope for Patina. We demonstrate the concept
with 6 demo codes and a handful of system-applied promos.

---

## Requirements

### Customer-Entered Promo Codes (PATINA-091)

1. One customer-entered promo code per order. Applying a new code replaces the old one.
2. Three discount types defined in `PROMO_CODES` dictionary (`src/data/promoCodes.js`):
   - `percent` — percentage off subtotal (e.g., SAVE10 = 10% off)
   - `flat` — fixed dollar amount off (e.g., TAKE25 = $25 off)
   - `freeShipping` — zeroes all shipping charges
3. Six demo codes available:
   - `SAVE10` — 10% Off
   - `SAVE20` — 20% Off
   - `WELCOME15` — 15% Off (Welcome!)
   - `SHIP4FREE` — Free Shipping
   - `TAKE25` — $25 Off
   - `VIP50` — $50 Off
4. Promo input field with "Apply" button in the order summary section.
5. 450ms simulated loading shimmer on apply (presentation realism).
6. Invalid code: inline error message appears below the input.
7. Valid code: success display with code name, discount label, calculated amount, and
   a remove (X) button.
8. Remove button clears the promo and resets the input.

### Discount Calculation

9. Percent discount: `Math.round(subtotal * (value / 100) * 100) / 100`.
10. Flat discount: capped at subtotal — `Math.min(value, subtotal)`. Cannot exceed the
    merchandise total (no negative orders).
11. Free shipping: overrides all shipping charges to $0, including CBCC partial free shipping.
12. Promo discount applied after sale prices, before tax.

### State Management

13. Promo state lifted to App.jsx and passed as props to both CartPage and CheckoutPage:
    - `appliedPromo` — the active promo object (or null)
    - `promoInput` — current input field value
    - `promoError` — error message string (or null)
    - `onApplyPromo` — handler to validate and apply a code
    - `onClearPromo` — handler to remove the active promo
    - `onPromoInputChange` — controlled input handler
14. `promoLoading` is local to each page component (transient UI shimmer state).

### Discount Stacking (PATINA-092)

15. Patina enforces a simpler rule than production: exactly 1 customer promo code per order.
16. Multi-promo stacking (percent + free shipping, etc.) is described in PATINA-092 but
    **not implemented**. Applying a new code replaces the previous one.
17. System-applied promos (B2B, associate, CBCC) coexist with the customer code as
    independent discount lines — they are not "stacked promos" in the traditional sense.

### System-Applied Promos (PATINA-093)

18. Automatically detected based on payment card type or account status.
19. Never shown as promo code pills — they appear as separate discount lines in the
    order summary.
20. System-applied promo types:
    - `_WSFREESHIP` — Free parcel shipping for Key Rewards CBCC cardholders on WS brand
    - `_B2BPROMO5/10/15/20` — Trade tier discounts (5-20%) based on B2B account level
    - `_REGCOMP15` — 15% Registry Completion Discount (post-event unfulfilled items)
    - `_ASSOC40` — Associate (employee) discount: 40% standard items
    - `_ASSOC20E` — Associate discount: 20% on electrics
    - `_ASSOC20S` — Associate discount: 20% on sale items
21. System promos are tracked in the `digitalData` analytics layer for attribution.
22. B2B and associate discounts are mutually exclusive personas (never both active).
23. CBCC free shipping via `isCbccFreeShippingEligible()` in `paymentCards.js`.
24. B2B tier discount via `getTierDiscount()` in `b2bAccounts.js`.
25. Associate discount via `getAssociateDiscountRate()` in `associateAccounts.js`.

### Discount Application Order

26. Sale prices (per-item) -> customer promo code -> B2B tier discount -> associate discount.
27. `subtotalAfterPromo = subtotal - promoDiscount - b2bDiscount - associateDiscount`.
28. Tax calculated on the post-discount subtotal.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode adaptation for promo section |
| `promoViz` | boolean | `false` | Inline promo messages on eligible cart items |

## Copy Keys

| Key | Section | Default |
|-----|---------|---------|
| `summary.promoPlaceholder` | summary | "Enter promo code" |
| `summary.promoLabel` | summary | "Promo Code" |
| `summary.subtotal` | summary | "Subtotal" |
| `summary.shipping` | summary | "Shipping" |
| `summary.tax` | summary | "Estimated Tax" |
| `summary.total` | summary | "Estimated Total" |

## Screen IDs

The promo code input renders within the order summary sidebar on both cart and checkout
pages. It inherits the `CART-FILLED` or `CHECKOUT-DEFAULT` screen context.

---

## Dark Mode Notes

- Promo input field: `isDark` → background `#1e1b18`, border `#3a3533`.
- Applied promo badge: dark background (`#2e2a27`) with warm text (`#f5f0eb`).
- Gift card balance: gold styling `text-amber-400` (dark) vs `text-amber-600` (light).
- Savings/discount text adapts for visibility on dark surfaces.

## Mobile Notes

- Promo input and Apply button stack vertically on mobile; side-by-side on desktop.
- Applied promo badges wrap to multiple rows on narrow viewports.
- Discount line items in the order summary use full-width layout.

## Technical Notes

- **Promo dictionary:** `PROMO_CODES` in `src/data/promoCodes.js`
- **System promos:** `SYSTEM_APPLIED_PROMOS` in `src/data/promoCodes.js`
- **State:** Lifted to App.jsx, shared between CartPage and CheckoutPage via props
- **Calculation:** `promoDiscount` computed in CheckoutPage after sale prices, before tax
- **Loading shimmer:** 450ms `setTimeout` in the apply handler (local `promoLoading` state)
- **CBCC detection:** `isCbccFreeShippingEligible()` in `src/data/paymentCards.js`
- **B2B tiers:** `getTierDiscount()` in `src/data/b2bAccounts.js`
- **Associate rates:** `getAssociateDiscountRate()` in `src/data/associateAccounts.js`
