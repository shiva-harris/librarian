# Split Payment — Requirements

> Feature: Split Tender (2 Cards with Amount Allocation)
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-076

---

## Description

Split payment lets a signed-in shopper divide their order across two credit cards with
custom amount allocation. The second card amount is entered manually; the first card
covers the remainder. Split payment and financing choice are mutually exclusive — enabling
one disables the other. If either card in the split is a Key Rewards Visa (CBCC), the
entire order earns at the Gold 5% rate and qualifies for CBCC benefits (free shipping
on WS, etc.).

---

## Requirements

1. **REQ-SPLIT-001** — A "+ Split across 2 cards" link appears in the payment section
   when `splitPaymentToggle` is enabled.
2. **REQ-SPLIT-002** — Clicking the link expands a second card selection area with two
   options: pick a saved card via PaymentMethodModal (mode `'secondary'`), or enter a
   new card inline (guest-style card number, expiry, CVV fields).
3. **REQ-SPLIT-003** — The PaymentMethodModal in secondary mode excludes the card already
   selected as the primary payment method.
4. **REQ-SPLIT-004** — A currency-formatted amount input lets the shopper set how much
   to charge to the second card. The first card is charged the remainder
   (`orderTotal - secondCardAmount`).
5. **REQ-SPLIT-005** — Second card amount auto-formats as currency on blur.
6. **REQ-SPLIT-006** — Order summary displays a per-card breakdown: Card 1 label + amount,
   Card 2 label + amount.
7. **REQ-SPLIT-007** — Enabling split payment automatically resets financing choice to
   `'rewards'` and hides the financing choice card.
8. **REQ-SPLIT-008** — The split payment option is hidden when financing choice is set
   to `'financing'` (mutual exclusion).
9. **REQ-SPLIT-009** — CBCC detection runs on both cards. If either card's
   `isKeyRewardsCard` returns true, the order earns at 5% Gold rate and qualifies for
   CBCC free shipping (WS brand).
10. **REQ-SPLIT-010** — Authorization ordering: the CBCC/PLCC card is always authorized
    last (business rule for co-branded cards).
11. **REQ-SPLIT-011** — Removing the second card (collapsing the split) reverts to
    single-card payment with full order total on the primary card.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitPaymentToggle` | boolean | `true` | Show/hide the "+ Split across 2 cards" link in the payment section. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. |

---

## Copy Keys

| Key | Context |
|-----|---------|
| `modal.payment.heading` | PaymentMethodModal title |
| `modal.payment.selectSecond` | Secondary card selection prompt |
| `summary.heading` | Order summary section heading |
| `summary.total` | Estimated total label |
| `summary.checkoutCta` | Place Order button text |

---

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page (split payment section visible here) |
| `MODAL-PAY-DEFAULT` | Payment method selection modal (secondary mode) |

---

## Dark Mode Notes

- Split payment section inherits dark mode styling from the checkout page container.
- Card amount displays use `isDark` conditional text colors (`#f5f0eb` primary,
  `#b8a99a` muted) for readability on dark canvas.
- Second card art thumbnail adapts via `getDarkBrandColor()` when brand color is
  near-black.
- Inline guest card inputs use dark backgrounds (`#1e1b18`) with warm borders
  (`#3a3533`) in dark mode.

---

## Mobile Notes

- Split payment section stacks vertically on mobile (375px). Amount input goes
  full-width below the card selector.
- PaymentMethodModal renders full-screen with `slideInUp` animation on mobile;
  centered overlay on desktop.
- Card art thumbnail height constrained to ~100px on mobile vs 150px desktop.
- Per-card breakdown in order summary stacks (Card 1 row, Card 2 row) rather than
  side-by-side.

---

## Technical Notes

- **State:** `splitPayment = { enabled, secondCardId, secondCardAmount, secondCardGuest }`
  in `App.jsx`.
- **Props:** `onSplitPaymentChange` and `onOpenSecondCardModal` passed to
  `CheckoutPage.jsx`.
- **Mutual exclusion:** Enabling split calls `onFinancingChoiceChange('rewards')` to
  reset financing.
- **CBCC auth ordering:** Business rule — CBCC card is always authorized last in a
  split tender.
- **Key source files:**
  - `src/App.jsx` — state owner
  - `src/components/checkout/CheckoutPage.jsx` — split payment UI
  - `src/components/checkout/PaymentMethodModal.jsx` — secondary card selection
  - `src/data/paymentCards.js` — `isKeyRewardsCard()`, `getEarnRate()`
