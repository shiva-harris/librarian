# Key Rewards Loyalty Program — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Test accounts from `rewardsAccounts.js`:
  - Gold member (has Key Rewards Visa): sign in with a Gold persona email.
  - Silver member: sign in with a Silver persona email.
  - Non-member: use guest checkout or a non-rewards email.
- Cart loaded with items (any preset).

---

## Test Cases

### 1. Gold Tier — Earn Rate

1.1. Sign in as a Gold member. Select Key Rewards Visa as payment. Verify the earn rate
displays as 5%.

1.2. Switch payment to a non-Visa card. Verify the earn rate drops to 2%.

1.3. Verify the rewards earned amount = `Math.floor(subtotal * earnRate)` where subtotal
excludes gift card credit.

### 2. Silver Tier — Earn Rate

2.1. Sign in as a Silver member. Verify the earn rate displays as 2% regardless of payment
method.

2.2. Verify rewards earned amount is calculated correctly.

### 3. Non-Member — Earn Rate

3.1. Proceed as a guest. Verify no rewards earn rate is displayed.

3.2. Verify the credit card acquisition CTA appears instead of a tier badge.

### 4. Payment Section Tier Badge

4.1. Sign in as Gold. Navigate to checkout. Verify the Gold badge with gradient background
and "Gold Member" label appears in the payment section.

4.2. Sign in as Silver. Verify the Silver badge with silver gradient appears.

4.3. Guest checkout. Verify the acquisition CTA appears (no badge).

4.4. As Gold, switch from Visa to a different card. Verify the badge copy updates to
reflect the lower earn rate and nudge to switch back.

### 5. Sidebar Promo Tile — Cart Page

5.1. Sign in as Gold with Visa selected. On the cart page, verify the sidebar promo tile
shows a thank-you message with 5% earn rate.

5.2. As Gold, switch to a non-Visa card. Verify the tile updates to nudge switching to
Visa.

5.3. Sign in as Silver. Verify the tile shows the credit card acquisition CTA.

5.4. As a guest (not signed in). Verify the tile shows the acquisition CTA with
KeyHouseIcon.

### 6. Sidebar Promo Tile — Checkout Page

6.1. Repeat tests 5.1 through 5.4 on the checkout page sidebar. Verify the same tile
variants render.

### 7. Confirmation Page Rewards Summary

7.1. Complete an order as a Gold member with Visa. On the confirmation page, verify
"You earned $X in Key Rewards on this order (5% back)" appears.

7.2. Verify the Gold display uses warm gold gradient background.

7.3. Complete an order as a Silver member. Verify the rewards summary shows 2% back with
neutral gray background.

7.4. Complete an order as a guest. Verify no rewards summary appears.

7.5. Complete an order with `financingChoice === 'financing'`. Verify the monthly payment
display appears INSTEAD of the rewards summary (mutually exclusive).

### 8. Gift Card Credit Exclusion

8.1. Add a $100 gift card credit to the order. Sign in as Gold with Visa. Verify the
rewards earned amount is based on `subtotal - giftCardCredit`, not the full subtotal.

8.2. If the gift card covers the entire order, verify rewards earned shows $0.

### 9. CBCC Free Shipping

9.1. Set brand to Williams Sonoma. Sign in as Gold with Key Rewards Visa. Verify the CBCC
free shipping banner appears.

9.2. Switch to a non-Visa card. Verify the CBCC free shipping banner disappears.

9.3. Switch to a non-WS brand (e.g., PB). Verify CBCC free shipping is not available
(WS-specific benefit).

### 10. Payment Method Modal

10.1. Sign in as Gold. Open the Payment Method modal. Verify the Key Rewards Visa card
row shows a "Gold Member - 5% Back" chip.

10.2. Verify selecting the Visa updates the earn rate display on the checkout page.

### 11. Dark Mode

11.1. Enable dark mode. Sign in as Gold. Verify:
- Gold tier color adapts to warm gold (#F5E1A0 / #d4a84b on dark).
- Rewards enrollment section has dark card background.
- Points earned text uses `text-emerald-400`.
- Key Rewards Visa card art is legible (inverted for dark).

11.2. In dark mode, verify the Gold gradient badge on the payment section is readable.

### 12. Mobile

12.1. Enable Device Preview (375px). Sign in as Gold. Verify:
- Key Rewards enrollment section goes full-width.
- Tier badge and points stack vertically.
- Sidebar promo tile is visible in the mobile layout.

### 13. Split Tender

13.1. Enable split payment. Use Key Rewards Visa as one of the two cards. Verify the
entire order earns at the Gold rate (5%) because a CBCC is present in the tender.

13.2. Split between two non-Visa cards as a Gold member. Verify earn rate is 2%.
