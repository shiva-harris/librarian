# UAT: Promo Code & Gift Card/Reward Certificate Redesign


> Feature: promo-gift-card-redesign | Version: v1.0.7.9 | Created: 2026-03-29

Covers the structural separation of promo codes (sidebar-only) from gift cards
and reward certificates (main column), promo state persistence across pages,
and gift card state persistence.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `CheckoutPage.jsx`, `FurnitureCheckoutPage.jsx`, `CartOrderSummary.jsx`
**Settings:** No new toggles (structural change, not feature toggle)

---

## Prerequisites

All tests assume:
- Cart has items (use any Quick Start preset)
- Signed in as any persona with saved payment cards
- Default brand: Pottery Barn unless noted

**Dev API shortcuts:**
```js
window.__PATINA.goTo('checkout')
```

**Test promo codes:** `SAVE20` (20% off), `FLAT10` ($10 off), `FREESHIP` (free shipping)

---

## 1. Promo Code -- Sidebar Only

### TC-1.1: Promo input in sidebar on standard checkout
**Steps:**
1. Navigate to standard checkout (Patina mode)
2. Locate the Order Summary sidebar

**Expected:**
- "Have a promo code?" collapsible section visible in sidebar
- Tag icon next to the label
- Clicking expands to show a text input and Apply button
- No promo code entry in the main payment column

### TC-1.2: Promo input in sidebar on furniture checkout
**Steps:**
1. Load a cart with White Glove items (triggers furniture checkout in Patina)
2. Navigate to checkout
3. Locate the Order Summary sidebar

**Expected:** Same "Have a promo code?" section in the sidebar. Promo entry
is sidebar-only on furniture checkout as well.

### TC-1.3: No promo link in main payment column
**Steps:**
1. Navigate to checkout
2. Scan the payment section in the main column

**Expected:** The link says "+ Add Gift Cards or Reward Certificates" -- no
mention of "Promo Code" in the main column. Promo lives exclusively in the sidebar.

### TC-1.4: Apply promo code
**Steps:**
1. Expand "Have a promo code?" in sidebar
2. Enter `SAVE20`
3. Click Apply

**Expected:**
- Promo applied: "SAVE20 -- 20% Off" shown inline in sidebar totals
- Remove button (X) next to the applied promo
- Discount reflected in the order total

### TC-1.5: Remove promo code
**Steps:**
1. Apply `SAVE20`
2. Click the X / remove button next to the applied promo

**Expected:** Promo removed. Order total recalculates without the discount.

### TC-1.6: Invalid promo code
**Steps:**
1. Enter `INVALIDCODE` in the promo input
2. Click Apply

**Expected:** Error message displayed (e.g., "Invalid promo code"). No discount applied.

---

## 2. Gift Cards & Reward Certificates -- Main Column

### TC-2.1: Own section in payment area
**Steps:**
1. Navigate to checkout
2. Locate the payment section in the main column

**Expected:**
- "Gift Cards & Reward Certificates" section visible below Key Rewards enrollment
- CreditCard icon next to the header
- Toggle tabs: "Gift Card" / "Reward Certificate"

### TC-2.2: Apply gift card
**Steps:**
1. Click "+ Add Gift Cards or Reward Certificates"
2. Select "Gift Card" tab
3. Enter a gift card number
4. Click Apply

**Expected:** Gift card applied. Shows inline with a remove button. Balance
deducted from order total.

### TC-2.3: Gift card blocker when buying gift card product
**Steps:**
1. Add a gift card product to the cart (via Quick Add widget)
2. Navigate to checkout
3. Try to apply a gift card as payment

**Expected:** Blocker message shown: cannot pay for gift card products with
gift cards.

### TC-2.4: Maximum 10 cards
**Steps:**
1. Apply 10 gift cards / reward certificates

**Expected:** Counter shows "10/10". Attempting to add an 11th shows a
limit message.

---

## 3. Promo State Persistence

### TC-3.1: Promo applied on cart persists to checkout
**Steps:**
1. Navigate to cart page
2. Apply `SAVE20` in the CartOrderSummary sidebar
3. Click "Proceed to Checkout"

**Expected:** Checkout page shows "SAVE20 -- 20% Off" in the sidebar totals.
No need to re-enter the promo code.

### TC-3.2: Promo applied on checkout persists back to cart
**Steps:**
1. Navigate to checkout
2. Apply `FLAT10` in the sidebar
3. Navigate back to cart

**Expected:** Cart page shows "FLAT10 -- $10 Off" in the CartOrderSummary sidebar.
Promo persists.

### TC-3.3: Promo shows on confirmation page
**Steps:**
1. Apply a promo on either cart or checkout
2. Complete the order (Place Order)
3. View confirmation page

**Expected:** Promo discount line visible in the order totals on confirmation.

### TC-3.4: Removing promo on any page removes everywhere
**Steps:**
1. Apply `SAVE20` on the cart page
2. Navigate to checkout -- verify promo shows
3. Remove the promo on checkout
4. Navigate back to cart

**Expected:** Promo is gone on both pages. Single source of truth in App.jsx.

---

## 4. Gift Card State Persistence

### TC-4.1: Gift card applied on checkout persists to cart
**Steps:**
1. Navigate to checkout
2. Apply a gift card
3. Navigate back to cart

**Expected:** Gift card balance still reflected in cart order summary.

### TC-4.2: Gift card shows on confirmation
**Steps:**
1. Apply a gift card on checkout
2. Complete the order

**Expected:** Gift card payment line visible in confirmation page totals.

---

## 5. Styling Modes

### TC-5.1: Today mode
**Steps:**
1. Set styling mode to Today
2. Navigate to checkout

**Expected:**
- Promo section in sidebar with flat styling
- Gift card section in main column with flat styling
- No rounded corners, no shadows

### TC-5.2: Patina mode
**Steps:**
1. Set styling mode to Patina
2. Navigate to checkout

**Expected:**
- Warm, polished sidebar promo section
- Sharp edges, Patina typography
- Gift card section with Patina card styling

### TC-5.3: Dark mode
**Steps:**
1. Patina mode, dark mode enabled (Ctrl+Shift+M)
2. Navigate to checkout

**Expected:**
- Sidebar promo section adapts to dark palette
- Gift card section adapts to dark palette
- All text readable, WCAG AA contrast passes
- Applied promo/gift card labels visible on dark background

---

## 6. Mobile Responsiveness

### TC-6.1: Sidebar collapses on mobile
**Steps:**
1. Set Device Preview to mobile (375px)
2. Navigate to checkout

**Expected:** Sidebar collapses below main content. Promo section accessible
in the collapsed sidebar area. No horizontal overflow.

### TC-6.2: Gift card section at 375px
**Steps:**
1. Mobile viewport
2. Expand gift card section in payment area

**Expected:** Tab toggles (Gift Card / Reward Certificate) fit within 375px.
Input fields stack if needed. No overflow.

---

## 7. Edge Cases

### TC-7.1: Associate discount blocks promo
**Steps:**
1. Sign in as an associate (e.g., `jamie@wsi.com`)
2. Navigate to checkout
3. Look for promo code input in sidebar

**Expected:** Promo code field shows "Associate Discount" and is not editable.
Associate discount and promo codes are mutually exclusive.

### TC-7.2: Free shipping promo + CBCC free shipping
**Steps:**
1. Apply `FREESHIP` promo code
2. Sign in with a Key Rewards Visa on WS brand

**Expected:** Free shipping applies (both sources agree). No double-free or
conflict. Shipping shows $0.00.

### TC-7.3: Promo survives brand switch
**Steps:**
1. Apply `SAVE20` on PB
2. Switch brand to West Elm in Control Panel

**Expected:** Promo remains applied. Discount recalculates on the new
cart totals.

---

## 8. Atelier Copy

### TC-8.1: Patina copy on promo section
**Steps:**
1. Switch to an Atelier patina (e.g., Zen)
2. Navigate to checkout

**Expected:** "Have a promo code?" label adapts via `getPatinaCopy()`.
Applied promo display uses patina-specific styling.

### TC-8.2: Production modes show default copy
**Steps:**
1. Switch to Today
2. Navigate to checkout

**Expected:** Default copy: "Have a promo code?", "+ Add Gift Cards or
Reward Certificates". No patina-specific overrides.
