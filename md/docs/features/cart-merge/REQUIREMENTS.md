# Cart Merge Strategy

> Source ticket: PATINA-016

## Description

When a guest user signs in with items already in their cart, the guest cart takes
precedence. No server-side saved cart items are merged in, and the cart total does
not change unexpectedly. This is the "guest cart wins" strategy -- the principle is
no surprises at the point of purchase.

The implementation is straightforward in a client-side simulation: the existing cart
state is simply left unchanged when `isSignedIn` flips to true. Sign-in unlocks
address book and saved payment modals but does not add items to the cart.

A related behavior: signing in from the cart page (not the checkout gate) may restore
2-3 Save for Later items from the user's account if the SFL list is empty. This is
separate from cart merge -- SFL items are not active cart items and do not affect
the cart total.

Signing in from the checkout gate explicitly suppresses SFL restore to prevent
surprise cart inflation at the payment step.

## Requirements

1. **REQ-MERGE-001** -- Guest cart items are preserved after sign-in. No items are
   added, removed, or modified.
2. **REQ-MERGE-002** -- No server-side saved cart items are merged into the active
   cart on sign-in.
3. **REQ-MERGE-003** -- Cart total does not change on sign-in. The subtotal, tax,
   and estimated shipping remain identical before and after authentication.
4. **REQ-MERGE-004** -- Cart quantity badge in the masthead does not jump on sign-in.
5. **REQ-MERGE-005** -- Sign-in from cart page (banner or masthead): SFL restore is
   allowed. If the SFL list is empty, 2-3 random products from the current brand's
   catalog are added to SFL (not the cart).
6. **REQ-MERGE-006** -- Sign-in from checkout gate: SFL restore is suppressed. The
   `handleCheckoutGateComplete()` handler sets auth state directly without calling
   the SFL restore logic. This prevents a scenario where a user with saved items
   unexpectedly sees thousands of dollars of merchandise appear.
7. **REQ-MERGE-007** -- B2B sign-in side-effect: if the user signs in with a B2B
   email (`@b2b.com`), protection plans are stripped from all cart items (B2B
   accounts are ineligible for Allstate protection). A notice is shown.
8. **REQ-MERGE-008** -- Sign-in unlocks address book (100 saved addresses, or 537
   for B2B accounts) and saved payment card modals. These are auth-gated features,
   not cart modifications.

## Setting Keys

No dedicated setting keys. Cart merge behavior is always active.

## Copy Keys

| Key | Used In |
|-----|---------|
| `signIn.linkText` | Sign-in link in masthead/banner |
| `signIn.signedOut` | Signed-out state text |
| `signIn.signedIn` | Signed-in state text |
| `signIn.gateHeading` | Checkout gate modal heading |
| `signIn.gateSubtext` | Checkout gate modal subtext |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Cart page where sign-in can occur via banner/masthead |
| `CHECKOUT-GATE` | Checkout sign-in gate modal |

## Dark Mode Notes

- Cart merge is a state operation with no direct UI rendering. Dark mode applies to
  the sign-in modal and gate components that trigger the merge.
- B2B protection plan removal notice renders in the cart area and inherits dark mode
  styling from the CartPage wrapper.

## Mobile Notes

- Sign-in flows (banner, masthead, checkout gate) are fully responsive. The merge
  strategy applies identically regardless of viewport.
- On mobile, the checkout gate modal renders full-screen with `slideInUp` animation.

## Technical Notes

- **How it works**: There is no merge logic. The `handleSignIn()` function in App.jsx
  sets `isSignedIn = true` and populates `signedInUser` but does not touch the cart
  state. The cart is managed by `useCart` hook, which is completely independent of
  auth state.
- **Previous localStorage implementation** (removed v0.9.99.8): An earlier version
  auto-restored carts from localStorage on page load, which created confusion --
  users would sign in and see stale items from a previous session. The removal of
  localStorage persistence effectively eliminated the "server-side cart merge"
  problem by ensuring the cart always starts fresh.
- **Checkout gate handler**: `handleCheckoutGateComplete()` is a separate callback
  from `handleSignIn()`. It sets auth state directly (`setIsSignedIn(true)`,
  `setSignedInUser(user)`) without the SFL restore block. This separation is
  intentional -- the checkout gate is the payment-intent path, not the browsing path.
- **B2B protection plan strip**: When `getB2BAccount(email)` returns a match,
  `cart.stripProtectionPlans()` dispatches `STRIP_PROTECTION_PLANS` to the useCart
  reducer, which sets `protectionPlan: false` on every item. A notice string is
  stored in `b2bPlanNotice` state for display.
