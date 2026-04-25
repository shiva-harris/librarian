# Split Payment — UAT Test Cases

> Feature: Split Tender (2 Cards with Amount Allocation)
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-076

---

## Prerequisites

- Signed-in checkout (saved payment cards available)
- Cart with items totaling > $100 (to make split amounts meaningful)
- `splitPaymentToggle` = `true` (default)
- Navigate: `window.__PATINA.goTo('checkout')`

---

## Test Cases

### TC-SPLIT-001: Enable Split Payment

**Steps:**
1. Load checkout with a signed-in user.
2. Verify "+ Split across 2 cards" link is visible in the payment section.
3. Click the link.

**Expected:**
- Second card selection area expands below the primary card.
- Two options available: select a saved card or enter new card details.
- Amount input field appears for the second card.

---

### TC-SPLIT-002: Select Saved Card as Second Card

**Steps:**
1. Enable split payment (TC-SPLIT-001).
2. Click "Change" or the card selector to open PaymentMethodModal.

**Expected:**
- Modal opens in `mode='secondary'`.
- The primary card (e.g., Key Rewards Visa ***6839) is excluded from the list.
- Selecting a card closes the modal and shows it as the second card.

---

### TC-SPLIT-003: Enter Amount Allocation

**Steps:**
1. Enable split payment with two cards selected.
2. Enter "$50.00" in the second card amount field.
3. Click outside the field (blur).

**Expected:**
- Second card amount shows "$50.00" (auto-formatted).
- First card shows the remainder (order total minus $50.00).
- Order summary displays both cards with their respective amounts.

---

### TC-SPLIT-004: Order Summary Per-Card Breakdown

**Steps:**
1. Configure split payment with amount allocation (TC-SPLIT-003).
2. Scroll to order summary.

**Expected:**
- Order summary shows:
  - Card 1: label + charged amount
  - Card 2: label + charged amount
- Combined amounts equal the order total.

---

### TC-SPLIT-005: Mutual Exclusion — Split Disables Financing

**Steps:**
1. Load checkout with order total >= $750 and Key Rewards Visa selected.
2. Verify financing choice card is visible (earn vs 0% APR).
3. Enable split payment.

**Expected:**
- Financing choice card disappears.
- Financing resets to `'rewards'` (default).

---

### TC-SPLIT-006: Mutual Exclusion — Financing Disables Split

**Steps:**
1. Load checkout with order total >= $750 and Key Rewards Visa selected.
2. Select "0% APR for 12 months" financing option.
3. Verify split payment link is hidden.

**Expected:**
- "+ Split across 2 cards" link is not visible.

---

### TC-SPLIT-007: CBCC Recognition on Either Card

**Steps:**
1. Set primary card to a non-CBCC card (e.g., Mastercard ***4521).
2. Enable split payment.
3. Select Key Rewards Visa ***6839 as the second card.

**Expected:**
- Order earns at 5% Gold rate (Key Rewards Visa on either card triggers Gold).
- On WS brand: free standard parcel shipping activates.
- Gold promo banner appears in order summary.

---

### TC-SPLIT-008: Remove Second Card

**Steps:**
1. Configure split payment with two cards and amount allocation.
2. Click the remove/collapse control to disable split payment.

**Expected:**
- Second card section collapses.
- Full order total returns to the primary card.
- Financing choice card reappears (if eligible).

---

### TC-SPLIT-009: Setting Toggle Off

**Steps:**
1. Open Control Panel.
2. Set `splitPaymentToggle` to `false`.
3. Navigate to checkout.

**Expected:**
- "+ Split across 2 cards" link is not rendered.
- No way to enable split payment from the checkout page.

---

### TC-SPLIT-010: Guest Checkout — Inline Second Card

**Steps:**
1. Proceed as guest checkout (no saved cards).
2. Enter primary card details in the inline payment form.
3. Enable split payment.
4. Enter second card details inline (number, expiry, CVV).

**Expected:**
- Both cards entered via inline forms (no modal).
- Amount allocation works the same as signed-in flow.

---

### TC-SPLIT-011: Dark Mode Rendering

**Steps:**
1. Enable dark mode (Ctrl+Shift+M or setting).
2. Navigate to checkout with split payment enabled.

**Expected:**
- Split payment section uses dark backgrounds and light text.
- Card art thumbnails have appropriate contrast.
- Amount input uses dark background with warm borders.
- No white flashes or unreadable text.

---

### TC-SPLIT-012: Mobile Viewport

**Steps:**
1. Enable Device Preview → Mobile (375px).
2. Navigate to checkout with split payment enabled.

**Expected:**
- Split payment section stacks vertically.
- Amount input is full-width.
- No horizontal overflow or text truncation.
- PaymentMethodModal renders full-screen on mobile.
