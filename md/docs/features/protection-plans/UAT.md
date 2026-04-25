# Allstate Protection Plans — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Load a cart with furniture items using the "Living Room" Quick Start preset.
- Have at least one non-eligible item in the cart (e.g., candle, pillow) for comparison.
- B2B test: sign in as `jordan@b2b.com` (Platinum tier).

---

## Test Cases

### 1. Eligibility

1.1. Load the "Living Room" preset. Verify protection plan checkboxes appear on furniture
items (sofa, accent chair, coffee table).

1.2. Verify no protection plan checkbox appears on non-eligible items (throw pillow,
candle, vase).

1.3. Switch to Williams Sonoma. Add a stand mixer via Cart Builder. Verify the protection
plan checkbox appears (electrics eligible on WS).

1.4. Add a rug. Verify the protection plan checkbox appears.

1.5. Add a lamp. Verify the protection plan checkbox appears.

1.6. Add a gift card. Verify no protection plan checkbox appears.

### 2. Pricing

2.1. Add a sofa priced at $2,499. Verify the plan price shows as $275
(`Math.round(2499 * 0.11) = 275`).

2.2. Add an item on sale (e.g., regular $899, sale $649). Verify the plan price uses the
sale price: `Math.round(649 * 0.11) = 71`.

2.3. Apply a promo code to the cart. Verify the protection plan price does NOT change
(promos don't affect plan base price).

### 3. Opt-In Checkbox

3.1. Check the protection plan checkbox on a sofa. Verify the plan amount is added to the
cart total in the order summary.

3.2. Uncheck the plan. Verify the plan amount is removed from the cart total.

3.3. Check plans on multiple items. Verify all plan amounts are reflected in the total.

3.4. Verify the checkbox label shows: "Add 3-Year Protection Plan — $XX".

### 4. Brand-Specific Copy

4.1. Switch to Pottery Barn. Verify the protection plan headline matches PB's copy from
`PROTECTION_COPY`.

4.2. Switch to Williams Sonoma. Verify the headline matches WS's copy.

4.3. Switch to West Elm. Verify the headline matches WE's copy.

### 5. "What's Covered" Modal

5.1. Click "What's covered" on a sofa. Verify `ProtectionPlanModal` opens with
"Upholstered Furniture" category details.

5.2. Verify the modal lists covered incidents (7-8 items), exclusions (6-7 items), and a
3-step claim process.

5.3. Click "What's covered" on a dining table. Verify "Hard Surface Furniture" category.

5.4. Click "What's covered" on a lamp. Verify "Lighting" category.

5.5. Click "What's covered" on a rug. Verify "Rug" category.

5.6. Click "What's covered" on a stand mixer (WS). Verify "Electric" category.

### 6. Allstate Detail Modal

6.1. Open the full Allstate detail modal (via "Learn More" or direct link). Verify the
two-panel layout renders: plan comparison on the left, terms on the right.

6.2. Verify the Allstate logo/branding is visible.

6.3. Verify plan fine print and terms are present.

### 7. B2B Protection Strip

7.1. Add protection plans to 3 items. Sign in as `jordan@b2b.com`. Verify all protection
plan checkboxes disappear.

7.2. Verify the cart total decreases by the sum of the removed plans.

7.3. Verify no protection plan checkboxes are visible anywhere in the cart.

7.4. Sign out. Verify protection plan checkboxes reappear on eligible items (plans
themselves remain unchecked after strip).

### 8. Dark Mode

8.1. Enable dark mode. Verify protection plan checkbox area has dark background
(`#2e2a27`).

8.2. Open "What's covered" modal. Verify dark modal background, dark table borders
(`#3a3533`), and light text.

8.3. Verify checkmark icons use `text-emerald-400` (not `text-emerald-600` which would
fail contrast on dark).

### 9. Mobile

9.1. Enable Device Preview (375px). Verify protection plan checkbox renders below the
quantity stepper.

9.2. Open "What's covered" modal. Verify it renders full-screen with `slideInUp`.

9.3. Verify the comparison table reflows to 2 columns on mobile.

### 10. Furniture Checkout Integration

10.1. In Patina mode, load a cart with White Glove furniture. Proceed to checkout (routes
to Furniture Checkout). Verify protection plan options appear in the furniture checkout
flow.

10.2. Toggle `coverageDisplay` between `inline` and `modal`. Verify "What's Covered"
renders inline (expanding) or as a modal, respectively.
