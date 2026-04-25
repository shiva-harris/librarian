# Cart Merge Strategy -- UAT Test Plan

> Source ticket: PATINA-016
> Components: `App.jsx`, `useCart.js`

## Prerequisites

- Cart loaded with 3+ items via Cart Builder preset.
- User signed out (guest mode).
- Styling mode: Patina (default).

---

## Happy Path

### TC-MERGE-001: Guest cart preserved on sign-in

1. Load a cart with 3 items. Note the exact items, quantities, and subtotal.
2. Sign in via the masthead "Sign In" link (any test persona email).
3. **Verify**: all 3 items remain in the cart, unchanged.
4. **Verify**: subtotal is identical before and after sign-in.
5. **Verify**: quantity badge in the masthead is unchanged.

### TC-MERGE-002: No phantom items added

1. Load a cart with 2 items.
2. Sign in.
3. **Verify**: cart still has exactly 2 items. No additional items appeared.
4. **Verify**: no "items from your account" notification or merge dialog.

### TC-MERGE-003: Sign-in unlocks address book

1. Load a cart. Proceed to checkout as guest.
2. Note that address book shows inline form (no saved addresses).
3. Go back to cart. Sign in via masthead.
4. Proceed to checkout again.
5. **Verify**: saved address cards are now available (100 addresses for regular,
   537 for B2B accounts).

### TC-MERGE-004: Sign-in unlocks payment cards

1. While signed in, view the payment section on checkout.
2. **Verify**: saved payment cards are available for selection.
3. Sign out. View payment section.
4. **Verify**: inline payment form shown (guest mode, no saved cards).

---

## SFL Restore Behavior

### TC-MERGE-010: SFL restore on cart page sign-in

1. Ensure SFL list is empty.
2. Load a cart with items.
3. Sign in via the masthead (NOT checkout gate).
4. **Verify**: 2-3 items appear in the Save for Later section.
5. **Verify**: these SFL items are NOT in the active cart.
6. **Verify**: cart subtotal is unchanged (SFL items excluded from totals).

### TC-MERGE-011: No SFL restore from checkout gate

1. Ensure SFL list is empty. Load a cart with items.
2. Click "Proceed to Checkout" to trigger the checkout sign-in gate.
3. Sign in via the gate modal.
4. **Verify**: SFL list remains empty. No items restored.
5. **Verify**: cart items are unchanged.
6. **Verify**: user proceeds to checkout (not back to cart).

### TC-MERGE-012: SFL not overwritten when already populated

1. Save 2 items for later manually.
2. Sign in via the masthead.
3. **Verify**: SFL still has exactly 2 items (the ones you saved manually).
4. No additional items were added.

---

## B2B Sign-In Side Effects

### TC-MERGE-020: B2B strips protection plans

1. Load a cart with 3 furniture items. Add protection plans to all 3.
2. **Verify**: 3 protection plans are active (visible in item rows).
3. Sign in with a B2B email (e.g., `buyer@b2b.com`).
4. **Verify**: all 3 protection plans are removed.
5. **Verify**: a notice appears: "3 protection plans were removed -- trade accounts
   are not eligible for Allstate protection plans."
6. **Verify**: cart items themselves are preserved (only plans removed).

### TC-MERGE-021: B2B sign-in from checkout gate

1. Load a cart with 2 items with protection plans.
2. Click "Proceed to Checkout" to trigger the gate.
3. Sign in as B2B via the gate.
4. **Verify**: protection plans are stripped.
5. **Verify**: B2B notice appears.
6. **Verify**: user is routed to checkout (not back to cart).

### TC-MERGE-022: Non-B2B sign-in preserves plans

1. Load a cart with protection plans on 2 items.
2. Sign in with a regular email (non-B2B).
3. **Verify**: protection plans remain intact.
4. **Verify**: no plan removal notice.

---

## Checkout Gate Routing

### TC-MERGE-030: Guest checkout from gate

1. Load a cart. Click "Proceed to Checkout".
2. On the sign-in gate, click "Continue as Guest" (enter email).
3. **Verify**: cart items are unchanged.
4. **Verify**: user is routed to checkout with guest email set.
5. **Verify**: SFL is not populated (guest checkout, no account restore).

### TC-MERGE-031: Sign-in from gate routes to checkout

1. Load a cart. Click "Proceed to Checkout".
2. Sign in via the gate.
3. **Verify**: user is routed directly to checkout (not back to cart).
4. **Verify**: cart items are unchanged.

### TC-MERGE-032: Furniture checkout routing from gate

1. In Patina mode, load a cart with White Glove furniture items.
2. Click "Proceed to Checkout". Sign in via the gate.
3. **Verify**: user is routed to Furniture Checkout (not standard checkout).
4. **Verify**: all furniture items are present.

---

## Edge Cases

### TC-MERGE-040: Sign-in with empty cart

1. Start with an empty cart (no items).
2. Sign in via the masthead.
3. **Verify**: cart remains empty. No items magically appear.
4. **Verify**: SFL may receive 2-3 items (per REQ-MERGE-005).

### TC-MERGE-041: Sign out clears cart

1. Sign in with items in cart.
2. Sign out.
3. **Verify**: cart is cleared (all items removed).
4. **Verify**: page returns to empty cart state.

### TC-MERGE-042: Rapid sign-in / sign-out

1. Load cart. Sign in. Sign out. Sign in again.
2. **Verify**: no stale state, no duplicate items, no crashes.

---

## Brand Variants

### TC-MERGE-050: SFL restore uses current brand catalog

1. Switch to Williams-Sonoma. Ensure SFL is empty.
2. Sign in.
3. **Verify**: restored SFL items are WS products.
4. Sign out. Switch to West Elm. Ensure SFL is empty.
5. Sign in.
6. **Verify**: restored SFL items are WE products (not WS).

---

## Dark Mode

### TC-MERGE-060: B2B notice in dark mode

1. Enable dark mode in Patina.
2. Load cart with protection plans.
3. Sign in as B2B.
4. **Verify**: plan removal notice is readable against the dark background.
