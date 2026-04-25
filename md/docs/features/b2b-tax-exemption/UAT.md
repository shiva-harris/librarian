# B2B Tax Exemption — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Cart loaded with items (any preset).
- B2B test accounts: `alex@b2b.com` (Gold/10%, CA+NV exempt),
  `morgan@b2b.com` (Diamond/15%, CA+OR+WA exempt),
  `jordan@b2b.com` (Platinum/20%, CA+NY+TX+FL exempt),
  `sam@b2b.com` (Gold/10%, TX exempt).

---

## Test Cases

### 1. B2B Account Detection

1.1. Sign in with `alex@b2b.com`. Verify the account is detected as B2B (Gold tier).

1.2. Verify a B2B badge is visible in the account section of checkout.

1.3. Sign in with a non-B2B email (e.g., a regular persona). Verify no B2B badge or
discount appears.

### 2. Tiered Discounts

2.1. Sign in as `alex@b2b.com`. Verify a 10% business discount line appears in the order
summary.

2.2. Sign in as `morgan@b2b.com`. Verify a 15% discount line appears.

2.3. Sign in as `jordan@b2b.com`. Verify a 20% discount line appears.

2.4. Verify the discount label reads "Business discount applied" (not the tier name).

2.5. Verify the discount is calculated on the cart subtotal and the order total reflects
the reduction.

### 3. Protection Plan Strip

3.1. Add protection plans to 2 eligible items. Sign in as `alex@b2b.com`. Verify all
protection plan checkboxes disappear from the cart.

3.2. Verify the cart total decreases by the sum of the removed plan amounts.

3.3. Verify protection plan checkboxes remain hidden throughout the B2B session.

### 4. Promo Code Lock

4.1. Sign in as any B2B account. Verify the promo code field is locked or hidden.

4.2. Verify the user cannot enter or apply a promo code while signed in as B2B.

### 5. Tax Exemption — Exempt State

5.1. Sign in as `alex@b2b.com`. Set shipping address to California (CA). Verify the tax
line shows "$0.00" with "(Tax Exempt)" label.

5.2. Sign in as `jordan@b2b.com`. Set shipping to New York (NY). Verify tax exempt.

5.3. Sign in as `morgan@b2b.com`. Set shipping to Oregon (OR). Verify tax exempt.

### 6. Tax Exemption — Non-Exempt State

6.1. Sign in as `alex@b2b.com`. Set shipping to Texas (TX). Verify normal tax is
calculated (Alex is NOT exempt in TX).

6.2. Sign in as `sam@b2b.com`. Set shipping to California (CA). Verify normal tax is
calculated (Sam is only exempt in TX).

### 7. Dynamic Address Change

7.1. Sign in as `jordan@b2b.com`. Set shipping to California (exempt). Verify "$0.00 (Tax
Exempt)".

7.2. Change shipping to Illinois (not in Jordan's exempt list). Verify tax recalculates to
a non-zero amount.

7.3. Change back to Florida (exempt). Verify tax returns to "$0.00 (Tax Exempt)".

### 8. Order Summary Display

8.1. Sign in as B2B. Verify the order summary shows: subtotal, B2B discount line, shipping,
tax (or Tax Exempt), and total.

8.2. Verify the discount reduces the total correctly.

8.3. Verify the tax exemption (when applicable) further reduces the total.

### 9. Dark Mode

9.1. Enable dark mode. Sign in as B2B. Verify:
- B2B discount badge is readable on dark surfaces.
- "(Tax Exempt)" label uses dark mode muted text color.
- Order summary lines are legible.

### 10. Mobile

10.1. Enable Device Preview (375px). Sign in as B2B. Verify:
- B2B badge renders within the mobile layout without overflow.
- Discount line and tax exempt indicator are visible in the mobile order summary.
- No horizontal scrolling.

### 11. Sign-Out Reset

11.1. Sign in as B2B. Verify discount and tax exemption are active. Sign out. Verify:
- B2B discount line disappears from order summary.
- Tax exemption reverts to normal tax calculation.
- Protection plan checkboxes reappear on eligible items.
- Promo code field is unlocked.
