# Gift Card Redemption — UAT Test Cases

> Feature: Gift Card + Reward Certificate Redemption as Payment
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-094, PATINA-095, PATINA-096

---

## Prerequisites

- Cart with items
- Navigate: `window.__PATINA.goTo('checkout')`

---

## Test Cases

### TC-GC-001: Gift Card Entry — Auto-Detection

**Steps:**
1. Navigate to checkout.
2. Locate the promo/gift card input section.
3. Enter 16 digits (e.g., `1234567890123456`).

**Expected:**
- System auto-detects as "Gift Card" entry type.
- PIN field appears after 13+ digits entered.

---

### TC-GC-002: Gift Card PIN Validation

**Steps:**
1. Enter a 16-digit gift card number.
2. Enter an 8-digit PIN (e.g., `12345678`).
3. Click Apply.

**Expected:**
- Gift card accepted.
- Simulated balance ($50-$500) applied to the order.
- Applied card appears in the list: type icon, last 4 digits, balance, remove button.

---

### TC-GC-003: Invalid PIN Length

**Steps:**
1. Enter a 16-digit gift card number.
2. Enter a 5-digit PIN (too short).
3. Click Apply.

**Expected:**
- Validation error: PIN must be exactly 8 digits.
- Gift card not applied.

---

### TC-GC-004: Reward Certificate Entry

**Steps:**
1. Enter 12 digits (e.g., `123456789012`).

**Expected:**
- System auto-detects as "Reward Certificate" entry type.
- No PIN field appears.
- Click Apply: certificate accepted with simulated balance.

---

### TC-GC-005: Balance Capped at Order Total

**Steps:**
1. Build a cart with a low total (e.g., $100).
2. Apply a gift card that returns a $400 simulated balance.

**Expected:**
- Credit applied is capped at $100 (the order total), not $400.
- Remaining balance effectively unused for this order.
- Order total shows $0.00 after gift card credit.

---

### TC-GC-006: GC-Buys-GC Block

**Steps:**
1. Add an eGift Card or Physical Gift Card product to the cart.
2. Navigate to checkout.
3. Attempt to enter a 16-digit gift card number.

**Expected:**
- Gift card entry is blocked with an error message.
- System auto-switches entry type to reward certificate.
- Message: "Only reward certificates accepted (gift card product in cart)."

---

### TC-GC-007: Reward Cert Allowed with GC Product

**Steps:**
1. With a gift card product in the cart (from TC-GC-006).
2. Enter a 12-digit reward certificate number.
3. Click Apply.

**Expected:**
- Reward certificate accepted normally.
- GC-buys-GC rule does not apply to reward certificates.

---

### TC-GC-008: Multiple Cards Applied

**Steps:**
1. Apply 3 gift cards and 2 reward certificates (5 total).

**Expected:**
- All 5 entries listed with type, last 4, balance, and remove buttons.
- Total credit = sum of all balances, capped at order total.
- Credit shown as a line item in order summary.

---

### TC-GC-009: Remove Applied Card

**Steps:**
1. Apply 2 gift cards.
2. Click the remove button on the first card.

**Expected:**
- First card removed from the list.
- Total credit recalculated with remaining card only.
- Order total adjusts accordingly.

---

### TC-GC-010: Maximum 10 Cards

**Steps:**
1. Apply 10 gift cards/reward certificates (mix of both).
2. Attempt to apply an 11th.

**Expected:**
- 11th application is silently blocked.
- Apply button does not add the entry.
- Existing 10 cards remain in the list.

---

### TC-GC-011: Invalid Digit Count

**Steps:**
1. Enter 8 digits (neither 12 nor 16).
2. Click Apply.

**Expected:**
- Validation error: must be exactly 12 or 16 digits.
- Entry not applied.

---

### TC-GC-012: Order Summary Credit Display

**Steps:**
1. Apply a gift card with credit.

**Expected:**
- Gift card credit line appears in order summary between subtotal and total.
- Shows negative amount (credit against the order).
- Amount charged to credit card = total minus gift card credit.

---

### TC-GC-013: CBCC Free Shipping + Gift Card

**Steps:**
1. Set brand to WS, select Key Rewards Visa.
2. Apply a gift card that covers the full merchandise total.

**Expected:**
- Free shipping still applies (CBCC benefit tied to card selection, not amount).
- Rewards earned only on dollars charged to the card ($0 if GC covers everything).

---

### TC-GC-014: Dark Mode Rendering

**Steps:**
1. Enable dark mode.
2. Navigate to checkout with applied gift cards.

**Expected:**
- Input field uses dark background with warm border.
- Applied card badges use dark background with warm text.
- Balance amount in gold styling is readable on dark surface.
- Remove buttons have adequate contrast.

---

### TC-GC-015: Mobile Viewport

**Steps:**
1. Enable Device Preview (375px).
2. Navigate to checkout, apply a gift card.

**Expected:**
- Input and Apply button stack vertically.
- Applied badges wrap to multiple rows.
- PIN field full-width below card number.
- No horizontal overflow or text truncation.
