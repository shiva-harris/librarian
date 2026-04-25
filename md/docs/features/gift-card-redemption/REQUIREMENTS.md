# Gift Card Redemption — Requirements

> Feature: Gift Card + Reward Certificate Redemption as Payment
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-094, PATINA-095, PATINA-096

---

## Description

Gift card and reward certificate redemption on the checkout page. Shoppers enter a
16-digit gift card number (+ 8-digit PIN) or a 12-digit reward certificate number to
apply credit toward their order. The system auto-detects the entry type by digit count.
Full balance is applied, capped at the order total. A combined maximum of 10 gift cards
and reward certificates can be applied per order. Carts containing gift card products
cannot use gift cards as payment (reward certificates still allowed).

---

## Requirements

### Gift Card Entry (PATINA-094)

1. **REQ-GC-001** — Auto-detection by digit count: 16 digits = gift card, 12 digits =
   reward certificate.
2. **REQ-GC-002** — Gift card requires an 8-digit PIN. PIN field appears when 13+
   digits have been entered in the card number field.
3. **REQ-GC-003** — PIN validation: must be exactly 8 digits. Reject non-numeric or
   wrong-length entries.
4. **REQ-GC-004** — Balance lookup: simulated random balance between $50 and $500.
5. **REQ-GC-005** — Full remaining balance applied to the order, capped at the order
   total: `Math.min(totalCardBalance, totalBeforeGiftCard)`. Cannot create a negative
   balance.
6. **REQ-GC-006** — Carts containing a gift card product block gift card payment with
   an error message. The system auto-switches the entry type to reward certificate when
   `hasGiftCardProduct` is true.
7. **REQ-GC-007** — Applied gift card credit appears as a line item in the order
   summary, reducing the amount charged to the credit card.
8. **REQ-GC-008** — Applied cards listed with: type icon, last 4 digits, balance amount,
   and individual remove button.

### Reward Certificate Entry (PATINA-095)

9. **REQ-GC-009** — 12-digit number input. No PIN required for reward certificates.
10. **REQ-GC-010** — Certificate value applied as credit (simulated $50-$500 balance).
11. **REQ-GC-011** — Reward certificates are always allowed — not blocked by the
    GC-buys-GC rule. Even when the cart contains gift card products, reward certificates
    can be redeemed.
12. **REQ-GC-012** — Applied entries show `type='rewardCert'`, last 4 digits, and
    balance.

### Combined Limit (PATINA-096)

13. **REQ-GC-013** — Maximum 10 combined gift cards + reward certificates per order.
    The `MAX_CARDS = 10` constant is enforced in `handleApplyGiftCard()`.
14. **REQ-GC-014** — The 11th application attempt is silently blocked
    (`appliedCards.length >= MAX_CARDS` guard).
15. **REQ-GC-015** — Each applied entry can be individually removed via
    `handleRemoveCard(id)`.
16. **REQ-GC-016** — Total credit: sum of all applied card balances, capped at the
    order total before gift card credit.

### Validation

17. **REQ-GC-017** — Reject entries that are not exactly 12 or 16 digits.
18. **REQ-GC-018** — Cross-brand within same market: gift cards are accepted across
    all WSI brands (a PB gift card works at WS, etc.).

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. |

No dedicated toggle exists for gift card redemption — the feature is always available
on the checkout page.

---

## Copy Keys

| Key | Context |
|-----|---------|
| `summary.promoPlaceholder` | Promo/gift card input placeholder |
| `summary.promoLabel` | Promo code section label |
| `giftCard.heading` | Gift card section heading |
| `giftCard.description` | Gift card section description |
| `giftCard.physical` | Physical gift card tab label |
| `giftCard.egift` | eGift card tab label |
| `giftCard.addedConfirm` | Confirmation message after adding a card |

---

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page (GC/RC input in promo section) |

---

## Dark Mode Notes

- Promo input field uses `isDark` conditional: background `#1e1b18` with border
  `#3a3533` in dark mode.
- Applied promo badges use dark background (`#2e2a27`) with warm text (`#f5f0eb`).
- Gift card balance display uses gold styling:
  `isDark ? 'text-amber-400' : 'text-amber-600'`.
- Remove button contrast adapted for dark surfaces.

---

## Mobile Notes

- Promo input and Apply button stack vertically on mobile; side-by-side on desktop.
- Applied promo badges wrap to multiple rows on narrow viewports.
- Gift card entry tabs (Gift Card / Reward Cert) go full-width stacked on mobile vs
  horizontal tabs on desktop.
- PIN field appears below the card number field, full-width on mobile.

---

## Technical Notes

- **State in CheckoutPage:**
  - `appliedCards` — array of `{ id, type, lastFour, balance }`
  - `giftCardInput`, `giftCardPinInput` — entry field values
  - `effectiveEntryType` — auto-detected from digit count, overridden when
    `hasGiftCardProduct`
  - `showPinField` — `effectiveEntryType === 'giftCard' && gcDigits.length >= 13`
- **Core handler:** `handleApplyGiftCard()` validates format, checks GC-buys-GC rule,
  creates card entry with simulated balance.
- **Credit calculation:** `giftCardCredit = Math.min(totalCardBalance, totalBeforeGiftCard)`
- **Remove handler:** `handleRemoveCard(id)` filters out the card by id.
- **Limit constant:** `MAX_CARDS = 10` in CheckoutPage.
- **Key source files:**
  - `src/components/checkout/CheckoutPage.jsx` — GC/RC entry, validation, state
  - `src/components/cart-page/CartOrderSummary.jsx` — credit display in summary
  - `src/data/promoCodes.js` — promo code dictionary (separate from GC/RC)
