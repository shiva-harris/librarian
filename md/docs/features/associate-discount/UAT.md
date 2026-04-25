# Associate Discount — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Cart loaded with mixed items: regular-priced items, items on sale, and electrics (use
  WS brand for electrics eligibility).
- Associate test accounts: `jamie@wsi.com`, `casey@wsi.com`, `marcus@wsi.com`.

---

## Test Cases

### 1. Account Detection

1.1. Sign in with `jamie@wsi.com`. Verify the account is detected as an associate.

1.2. Verify an associate indicator is visible in the checkout account section.

1.3. Sign in with a non-associate email. Verify no associate discount appears.

### 2. Standard Merchandise Discount (40%)

2.1. Add a regular-priced item (not on sale, not electric) to the cart. Sign in as
`jamie@wsi.com`. Verify the item receives a 40% discount.

2.2. Add multiple regular-priced items. Verify each receives 40% and the "Associate
Discount" line in the order summary reflects the total savings.

### 3. Electrics Discount (20%)

3.1. Set brand to Williams Sonoma. Add a stand mixer. Sign in as associate. Verify the
stand mixer receives a 20% discount (not 40%).

3.2. Add a blender. Verify it also receives 20%.

3.3. Add an espresso machine and food processor. Verify both receive 20%.

### 4. Sale Items Discount (20%)

4.1. Add an item that is on sale (has `salePrice < price`). Sign in as associate. Verify
it receives a 20% discount on the sale price (not 40%).

4.2. Verify the discount is applied to the sale price, not the original price.

### 5. Mixed Cart

5.1. Build a cart with: 1 regular-priced item, 1 sale item, and 1 electric (WS brand).
Sign in as associate. Verify:
- Regular item: 40% off.
- Sale item: 20% off.
- Electric item: 20% off.
- "Associate Discount" line shows the combined savings.

5.2. Verify the order total is correct: `subtotal - combinedDiscounts + shipping + tax`.

### 6. Promo Code Lock

6.1. Sign in as associate. Verify the promo code field shows "Associate Discount" and
cannot be edited.

6.2. Verify there is no way to enter or apply a separate promo code.

### 7. Order Summary Display

7.1. Verify the order summary shows: subtotal, "Associate Discount" line with negative
amount, shipping, tax, and total.

7.2. Verify the discount amount matches the sum of per-item discounts.

### 8. Memphis DC Pickup

8.1. Sign in as `marcus@wsi.com` (Memphis DC eligible). Verify the Memphis Distribution
Center address appears as a shipping option.

8.2. Select the Memphis DC address. Verify the shipping address updates to the DC location.

8.3. Sign in as `jamie@wsi.com` (not Memphis DC eligible). Verify the Memphis DC address
does NOT appear as a shipping option.

### 9. Dark Mode

9.1. Enable dark mode. Sign in as associate. Verify:
- "Associate Discount" line in order summary is readable on dark surfaces.
- Associate badge/indicator uses warm accent colors.
- All text meets WCAG contrast requirements.

### 10. Mobile

10.1. Enable Device Preview (375px). Sign in as associate. Verify:
- Associate discount line renders in the mobile order summary without overflow.
- Promo code lock indicator is visible.
- Memphis DC address card (if applicable) follows mobile layout.

### 11. Sign-Out Reset

11.1. Sign in as associate. Verify discount is active and promo code is locked. Sign out.
Verify:
- "Associate Discount" line disappears from the order summary.
- Promo code field is unlocked and editable.
- Order total recalculates without the associate discount.

### 12. Brand Interaction

12.1. Sign in as associate on Williams Sonoma. Add electrics (20% rate). Switch brand to
Pottery Barn. Verify the electrics items are still in the cart but now evaluated at
whatever rate applies (electrics are WS-specific item types).

12.2. Verify the associate discount recalculates correctly after brand switch.
