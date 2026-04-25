# Promo Code Engine — UAT Test Cases

> Feature: promo-code-engine | Source: PATINA-091, PATINA-092, PATINA-093 | Status: Done

---

## Prerequisites

- Load a cart with 2+ items (any preset works).
- Navigate to the cart page or checkout page (promo input is on both).
- No promo code applied at start.

---

## Test Cases

### Customer Promo Codes

### TC-001: Apply Percent Discount — SAVE10

1. Enter `SAVE10` in the promo code input.
2. Click Apply.
3. **Expected:** 450ms loading shimmer, then success display: "SAVE10" badge with
   "10% Off" label, calculated discount amount (10% of subtotal), and X remove button.
   Order summary total decreases by the discount amount.

### TC-002: Apply Percent Discount — SAVE20

1. Enter `SAVE20` and apply.
2. **Expected:** 20% discount applied. Discount amount = `Math.round(subtotal * 0.20 * 100) / 100`.

### TC-003: Apply Percent Discount — WELCOME15

1. Enter `WELCOME15` and apply.
2. **Expected:** 15% discount with "15% Off -- Welcome!" label.

### TC-004: Apply Flat Discount — TAKE25

1. Enter `TAKE25` and apply.
2. **Expected:** $25 off the subtotal. If subtotal < $25, discount is capped at subtotal
   (no negative totals).

### TC-005: Apply Flat Discount — VIP50

1. Enter `VIP50` and apply.
2. **Expected:** $50 off. Capped at subtotal if subtotal < $50.

### TC-006: Apply Free Shipping — SHIP4FREE

1. Enter `SHIP4FREE` and apply.
2. **Expected:** All shipping charges zeroed. Shipping line shows "$0.00" or "FREE."
   Overrides any partial free shipping (e.g., CBCC).

### TC-007: Invalid Promo Code

1. Enter `NOTREAL` and apply.
2. **Expected:** Inline error message below the input field. No discount applied.
   Previous promo (if any) remains unchanged.

### TC-008: Empty Input — Apply

1. Leave the promo input blank and click Apply.
2. **Expected:** Error message or no action. No discount applied.

### TC-009: Remove Applied Promo

1. Apply `SAVE10` successfully.
2. Click the X (remove) button on the promo badge.
3. **Expected:** Promo cleared. Discount removed from order summary. Input field
   resets to empty. Total returns to pre-discount amount.

### TC-010: Replace Promo Code

1. Apply `SAVE10`.
2. Enter `SAVE20` and apply.
3. **Expected:** SAVE10 is replaced by SAVE20. Only one promo active. Discount amount
   updates to 20% of subtotal.

### TC-011: Loading Shimmer

1. Apply any valid code.
2. **Expected:** 450ms shimmer animation on the promo section during validation.
   Success state appears after the shimmer completes.

### TC-012: Case Sensitivity

1. Enter `save10` (lowercase) and apply.
2. **Expected:** Code validation should handle the case. Test whether the lookup is
   case-sensitive or case-insensitive (promo codes are uppercase in the dictionary).

### Promo State Persistence

### TC-013: Promo Persists Cart to Checkout

1. Apply `SAVE10` on the cart page.
2. Navigate to checkout.
3. **Expected:** `SAVE10` is still applied in the checkout order summary. Discount
   amount is the same.

### TC-014: Promo Persists Checkout to Cart

1. Apply `TAKE25` on the checkout page.
2. Navigate back to cart.
3. **Expected:** `TAKE25` is still applied in the cart order summary.

### TC-015: Remove Promo on Cart — Cleared on Checkout

1. Apply a promo on the cart, then remove it.
2. Navigate to checkout.
3. **Expected:** No promo applied on checkout. State is shared.

### Discount Calculation

### TC-016: Percent Discount Rounding

1. Load a cart with subtotal of $123.45.
2. Apply `SAVE10`.
3. **Expected:** Discount = `Math.round(123.45 * 0.10 * 100) / 100` = $12.35 (or
   $12.34 depending on rounding). Verify precise calculation.

### TC-017: Flat Discount Capped at Subtotal

1. Load a cart with a single cheap item (subtotal < $25).
2. Apply `TAKE25`.
3. **Expected:** Discount equals the subtotal (not $25). Order total is $0.00 for
   merchandise. Shipping and tax still apply.

### TC-018: Free Shipping Overrides CBCC

1. Sign in with a Key Rewards CBCC card on WS brand (eligible for free parcel shipping).
2. Apply `SHIP4FREE`.
3. **Expected:** `SHIP4FREE` overrides CBCC partial free shipping. All shipping = $0.

### TC-019: Discount Before Tax

1. Apply `SAVE20` on a cart.
2. **Expected:** Tax is calculated on `subtotal - promoDiscount`, not on the original
   subtotal. Grand total reflects reduced tax.

### System-Applied Promos

### TC-020: CBCC Free Shipping — WS Only

1. Sign in as a Key Rewards cardholder with a CBCC card.
2. Set brand to Williams Sonoma.
3. **Expected:** Free parcel shipping applied automatically. Appears as a separate
   discount line, not a promo code badge. No code visible to the user.

### TC-021: CBCC Free Shipping — Non-WS Brand

1. Same cardholder, switch brand to Pottery Barn.
2. **Expected:** CBCC free shipping does NOT apply (WS-only benefit). Standard shipping
   charges remain.

### TC-022: B2B Tier Discount

1. Sign in with a B2B account (use test accounts from `b2bAccounts.js`).
2. Navigate to checkout.
3. **Expected:** Tier discount (5-20% depending on tier level) applied automatically
   as a separate line item. No promo code badge.

### TC-023: Associate Discount — Standard Items

1. Sign in with an associate account.
2. Load a cart with standard merchandise.
3. **Expected:** 40% associate discount applied automatically. Shown as a discount
   line, not a promo code.

### TC-024: Associate Discount — Electrics

1. Sign in as associate. Load WS cart with electric items (stand mixer, etc.).
2. **Expected:** Electric items get 20% discount (not 40%). Different rate for electrics.

### TC-025: Associate Discount — Sale Items

1. Sign in as associate. Load cart with on-sale items.
2. **Expected:** Sale items get 20% associate discount (reduced rate on already-discounted
   merchandise).

### TC-026: System Promo + Customer Code Coexist

1. Sign in as B2B account (tier discount auto-applied).
2. Enter `SAVE10` as a customer promo code.
3. **Expected:** Both discounts apply. B2B tier discount appears as one line,
   SAVE10 appears as another. They are independent, not "stacked."

### TC-027: B2B and Associate Mutually Exclusive

1. Verify that B2B accounts and associate accounts are different personas.
2. **Expected:** Never see both B2B tier discount and associate discount on the same
   order. They are mutually exclusive account types.

### Discount Order

### TC-028: Application Order

1. Load a cart with on-sale items, apply `SAVE10`, sign in as B2B.
2. **Expected:** Discounts applied in order: sale prices (per-item) -> SAVE10 (on post-
   sale subtotal) -> B2B tier discount. Each applies to the remaining balance, not the
   original subtotal.

### Dark Mode

### TC-029: Dark Mode — Promo Input

1. Enable dark mode in Patina mode.
2. View the promo code input.
3. **Expected:** Input has dark background (`#1e1b18`) with `#3a3533` border. Placeholder
   text is warm muted. Apply button uses adapted brand CTA color.

### TC-030: Dark Mode — Applied Promo Badge

1. Apply a promo in dark mode.
2. **Expected:** Success badge has dark background (`#2e2a27`) with warm text (`#f5f0eb`).
   Remove button is visible and tappable.

### Mobile

### TC-031: Mobile — Promo Input Layout

1. Enable Device Preview (mobile, 375px).
2. View the promo code input.
3. **Expected:** Input and Apply button stack vertically. Full-width input.

### TC-032: Mobile — Applied Badge Wrapping

1. Apply a promo on mobile.
2. **Expected:** Promo badge and discount amount fit within 375px. No horizontal overflow.

### Registry Completion Discount

### TC-033: Registry Completion Discount

1. Sign in with a registry account that has post-event unfulfilled items.
2. **Expected:** 15% registry completion discount (`_REGCOMP15`) auto-applied to
   registry items. Shown as a discount line, not a promo badge.
