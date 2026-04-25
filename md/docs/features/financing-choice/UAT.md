# Financing Choice — UAT Test Cases

> Feature: $750+ Financing Choice Card (Earn vs 0% APR)
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-080

---

## Prerequisites

- Signed-in checkout with Key Rewards Visa (***6839) selected
- Cart with subtotal >= $750
- `financingChoiceToggle` = `true` (default)
- Navigate: `window.__PATINA.goTo('checkout')`

---

## Test Cases

### TC-FIN-001: Financing Card Appears at $750+

**Steps:**
1. Build a cart with subtotal >= $750.
2. Navigate to checkout as signed-in user.
3. Ensure Key Rewards Visa ***6839 is selected.

**Expected:**
- Financing choice card appears in the payment section.
- Two options visible: "Earn 5% back" (selected by default) and "0% APR for 12 months."
- Monthly payment amount calculated and displayed (e.g., "$62.50/mo for 12 months"
  on a $750 order).

---

### TC-FIN-002: Select 0% APR Financing

**Steps:**
1. With financing card visible (TC-FIN-001), click the 0% APR option.

**Expected:**
- APR card gets a brand-colored border (active state).
- Rewards card loses its active border.
- Rewards earn amount shows $0 (forfeited).
- `financingChoice` state updates to `'financing'`.

---

### TC-FIN-003: Switch Back to Earn Rewards

**Steps:**
1. Select 0% APR (TC-FIN-002).
2. Click back on the "Earn 5% back" option.

**Expected:**
- Earn card reactivates with brand-colored border.
- Rewards amount recalculates to 5% of the order total.
- `financingChoice` resets to `'rewards'`.

---

### TC-FIN-004: Below $750 Threshold

**Steps:**
1. Build a cart with subtotal < $750 (e.g., $500).
2. Navigate to checkout with Key Rewards Visa selected.

**Expected:**
- Financing choice card does not appear.
- Only standard payment section with rewards earn rate visible.

---

### TC-FIN-005: Non-CBCC Card Selected

**Steps:**
1. Build a cart with subtotal >= $750.
2. Navigate to checkout.
3. Switch payment to Mastercard ***4521 (non-CBCC).

**Expected:**
- Financing choice card disappears.
- No financing option available for non-Key Rewards cards.

---

### TC-FIN-006: Mutual Exclusion with Split Payment

**Steps:**
1. Build a cart with subtotal >= $750, Key Rewards Visa selected.
2. Verify financing card is visible.
3. Enable split payment.

**Expected:**
- Financing choice card disappears immediately.
- `financingChoice` resets to `'rewards'`.
- Disabling split payment restores the financing card.

---

### TC-FIN-007: Setting Toggle Off

**Steps:**
1. Open Control Panel.
2. Set `financingChoiceToggle` to `false`.
3. Navigate to checkout with eligible order ($750+, Key Rewards Visa).

**Expected:**
- Financing choice card does not render despite eligibility.

---

### TC-FIN-008: Monthly Payment Calculation Accuracy

**Steps:**
1. Build carts at various totals: $750, $1,000, $2,499.99.
2. Check the monthly payment displayed on the 0% APR option.

**Expected:**
- $750: $62.50/mo (750 / 12 = 62.50)
- $1,000: $83.34/mo (1000 / 12 = 83.33... rounded up)
- $2,499.99: $208.34/mo (2499.99 / 12 = 208.33... rounded up)
- Calculation uses `Math.ceil` to the nearest cent.

---

### TC-FIN-009: Dark Mode Rendering

**Steps:**
1. Enable dark mode (Ctrl+Shift+M).
2. Navigate to checkout with financing card visible.

**Expected:**
- Financing cards use warm charcoal gradient backgrounds.
- Active card border uses adapted brand color.
- All text (monthly payment, rewards amount) is readable on dark surface.
- No white backgrounds or unreadable text.

---

### TC-FIN-010: Mobile Viewport

**Steps:**
1. Enable Device Preview (375px).
2. Navigate to checkout with financing card visible.

**Expected:**
- Financing option cards stack vertically.
- Monthly payment text wraps cleanly.
- Brand-colored active border visible on narrow viewport.
- No horizontal overflow.
