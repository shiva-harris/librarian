# Financing Choice — Requirements

> Feature: $750+ Financing Choice Card (Earn vs 0% APR)
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-080

---

## Description

When a signed-in shopper pays with their Key Rewards Visa on an order totaling $750 or
more, a financing choice card appears offering two options: earn 5% back in rewards
(default), or 0% APR for 12 months (forfeiting all rewards on that order). This is a
Key Rewards Visa cardholder benefit, not a third-party BNPL integration. Financing
choice and split payment are mutually exclusive.

---

## Requirements

1. **REQ-FIN-001** — Financing choice card renders when `isFinancingEligible(cardId,
   subtotal)` returns true: Key Rewards Visa selected AND order subtotal >= $750.
2. **REQ-FIN-002** — Option 1 (default): "Earn 5% back in rewards." Shows estimated
   rewards dollar amount based on order total.
3. **REQ-FIN-003** — Option 2: "0% APR for 12 months." Shows calculated monthly
   payment via `calculateMonthlyPayment(total, 12)`.
4. **REQ-FIN-004** — Selecting financing (Option 2) sets rewards earn rate to $0 for
   that order. The shopper forfeits all Key Rewards earnings.
5. **REQ-FIN-005** — Financing choice and split payment are mutually exclusive. The
   financing card is hidden when `splitPayment.enabled` is true.
6. **REQ-FIN-006** — Financing choice is persisted via `financingChoice` state:
   `'rewards'` (default) or `'financing'`.
7. **REQ-FIN-007** — Active option has a brand-colored border. Inactive option has a
   neutral border.
8. **REQ-FIN-008** — Card disappears when: switching away from Key Rewards Visa,
   order total drops below $750, or split payment is enabled.
9. **REQ-FIN-009** — Setting `financingChoiceToggle = false` hides the financing card
   entirely, regardless of eligibility.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `financingChoiceToggle` | boolean | `true` | Show/hide the financing choice card for eligible orders. |
| `splitPaymentToggle` | boolean | `true` | Split payment toggle (financing hidden when split is active). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. |

---

## Copy Keys

| Key | Context |
|-----|---------|
| `rewards.goldBadge` | Gold tier badge label |
| `rewards.silverBadge` | Silver tier badge label |
| `rewards.programName` | Key Rewards program name |
| `rewards.earnMessage` | Rewards earn rate message |
| `rewards.financingHeading` | Financing section heading |

---

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page (financing card visible here) |
| `MODAL-PAY-DEFAULT` | Payment method selection modal |

---

## Dark Mode Notes

- Financing choice cards use warm charcoal gradient backgrounds in dark mode.
- Active card border uses adapted brand color (`finBorderColor`) via
  `getDarkBrandColor()`.
- Gold/Silver promo tile styles adapted for dark backgrounds — text uses warm
  palette (`#f5f0eb` primary, `#d4ccc4` secondary).
- Monthly payment amount renders in primary text color for readability.

---

## Mobile Notes

- Financing choice cards stack vertically on mobile (375px) rather than
  side-by-side.
- Card padding reduces to `p-3` from `p-4` on mobile.
- Monthly payment calculation text wraps to 2 lines on narrow viewports.
- Brand-colored border remains visible at all viewport widths.

---

## Technical Notes

- **Eligibility functions** in `src/data/paymentCards.js`:
  - `isFinancingEligible(cardId, subtotal)` — returns true when Key Rewards Visa
    AND subtotal >= $750.
  - `calculateMonthlyPayment(total, months)` — `Math.ceil((total / months) * 100) / 100`.
- **State:** `financingChoice` prop on `CheckoutPage`, setter:
  `onFinancingChoiceChange`.
- **Mutual exclusion:** Enabling split payment auto-resets financing to `'rewards'`.
- **Key source files:**
  - `src/App.jsx` — state owner
  - `src/components/checkout/CheckoutPage.jsx` — financing choice UI
  - `src/data/paymentCards.js` — eligibility + calculation functions
