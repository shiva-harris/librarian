# CBCC Free Shipping — Requirements

> Feature: Key Rewards Visa Free Standard Shipping (Williams-Sonoma)
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-081, PATINA-127

---

## Description

Key Rewards Visa (CBCC) cardholders receive free standard parcel shipping on the
Williams-Sonoma brand. This is a cardholder benefit tied to card selection, not charge
amount — it applies even when a gift card covers the full order total. The benefit
applies only to standard parcel (UPS) shipping; White Glove, doorstep delivery, and rush
surcharges are not included. A free shipping promo code (`SHIP4FREE`) takes precedence
over CBCC because it zeroes all shipping, not just parcel.

---

## Requirements

1. **REQ-CBCC-001** — Free shipping auto-applies when `isCbccFreeShippingEligible(cardId,
   brandId)` returns true: Key Rewards Visa AND Williams-Sonoma brand.
2. **REQ-CBCC-002** — Benefit applies to standard parcel (UPS) shipping only. White Glove
   delivery, doorstep delivery, and rush shipping surcharges are not discounted.
3. **REQ-CBCC-003** — Free shipping persists even when a gift card covers the full
   merchandise total ($0 charged to the card). The benefit is tied to card selection,
   not the dollar amount charged to the card.
4. **REQ-CBCC-004** — Shipping line in order summary shows "FREE" when all eligible
   shipping is zeroed out by the CBCC discount.
5. **REQ-CBCC-005** — Removing or switching away from the Key Rewards Visa reverts
   shipping to the calculated rate (`cbccParcelDiscount` drops to $0).
6. **REQ-CBCC-006** — `cbccParcelDiscount` equals `shippingResult.parcelShipping` (the
   parcel portion of total shipping). Effective shipping =
   `totalShipping - cbccParcelDiscount`.
7. **REQ-CBCC-007** — Free shipping promo code `SHIP4FREE` takes precedence: it zeroes
   all shipping categories (parcel + WG + doorstep), making the CBCC discount redundant.
8. **REQ-CBCC-008** — In a split tender, the CBCC benefit triggers if either the primary
   or secondary card is a Key Rewards Visa.
9. **REQ-CBCC-009** — WS-only: the benefit does not apply to any other brand (PB, WE,
   PBK, PBT, MG, RJ, GR).
10. **REQ-CBCC-010** — Key Rewards are earned only on dollars actually charged to the
    card, not on the gift card portion. Free shipping is separate from rewards earning.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitPaymentToggle` | boolean | `true` | Enables split payment, which affects CBCC detection on either card. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. |

No dedicated toggle exists for CBCC free shipping — it activates automatically based on
card selection and brand. The behavior cannot be disabled independently.

---

## Copy Keys

| Key | Context |
|-----|---------|
| `rewards.freeShippingMessage` | Free shipping cardholder benefit message |
| `rewards.goldBadge` | Gold tier badge label |
| `rewards.earnMessage` | Rewards earn rate message |
| `summary.shipping` | Shipping line label |
| `summary.freeShipping` | "FREE" shipping display |

---

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page (shipping line visible in order summary) |
| `MODAL-PAY-DEFAULT` | Payment method selection modal |

---

## Dark Mode Notes

- Free shipping badge uses `isDark ? 'text-emerald-400' : 'text-emerald-600'` for
  promotional visibility on dark surfaces.
- Shipping line inherits primary text color from DS tokens.
- CBCC promo banner adapts with dark mode text/background colors via the checkout
  dark mode system.

---

## Mobile Notes

- Shipping line in order summary renders identically on mobile and desktop — single
  row with label and amount/FREE.
- CBCC promo banner (if shown) uses mobile-appropriate padding (`p-3` vs `p-4`).
- No layout changes specific to this feature on narrow viewports.

---

## Technical Notes

- **Core function:** `isCbccFreeShippingEligible(cardId, brandId)` in
  `src/data/paymentCards.js` — returns `isKeyRewardsCard(cardId) && brandId === 'williams-sonoma'`.
- **Discount calculation:** `cbccParcelDiscount` in `CheckoutPage.jsx` equals
  `shippingResult.parcelShipping` when eligible, 0 otherwise.
- **Effective shipping:** `effectiveShipping = shippingCost - cbccParcelDiscount` (WG
  and doorstep fees remain).
- **Split tender:** Both `selectedPayment` and `splitPayment.secondCardId` are checked.
- **Key source files:**
  - `src/data/paymentCards.js` — `isCbccFreeShippingEligible()`, `isKeyRewardsCard()`
  - `src/components/checkout/CheckoutPage.jsx` — discount application
  - `src/components/cart-page/CartOrderSummary.jsx` — shipping line display
