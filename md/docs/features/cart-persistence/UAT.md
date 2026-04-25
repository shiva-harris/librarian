# Cart Persistence -- UAT Test Plan

> Source ticket: PATINA-029
> Components: `useCart.js`, `App.jsx`

## Status: NOT IMPLEMENTED

Cart persistence is a defined production requirement that has not been built in Patina.
Cart state is in-memory only (`useReducer` in `useCart.js`) and is lost on page refresh.

The test cases below document what **would** need to pass if persistence were implemented.
They also include verification of the current intentional behavior (no persistence).

---

## Current Behavior Verification

### TC-PERSIST-001: Cart is lost on refresh

1. Load a cart with 3+ items via Cart Builder preset.
2. Note the items and subtotal.
3. Refresh the browser page (F5 or Ctrl+R).
4. **Verify**: cart is empty. All items are gone.
5. **Verify**: no error message or stale-data notification.

### TC-PERSIST-002: Cart is lost on tab close and reopen

1. Load a cart with items.
2. Close the browser tab.
3. Navigate back to the Patina URL.
4. **Verify**: cart is empty.

### TC-PERSIST-003: URL deep links restore presentation state

1. Navigate to the URL with `?brand=west-elm&preset=livingRoom`.
2. **Verify**: West Elm brand is active and the Living Room preset loads.
3. Refresh the page without URL parameters.
4. **Verify**: cart is empty, brand resets to default.

---

## Future Implementation Test Cases

The following test cases would apply if REQ-PERSIST-001 through REQ-PERSIST-007
were implemented.

### TC-PERSIST-010: Guest cart survives refresh

1. Add 3 items to cart as a guest.
2. Refresh the page.
3. **Expected**: all 3 items are restored with correct prices, quantities, and attributes.

### TC-PERSIST-011: Guest cart survives browser close

1. Add items to cart. Close the browser entirely.
2. Reopen the browser and navigate to Patina.
3. **Expected**: cart is restored from localStorage/cookies.

### TC-PERSIST-012: 30-day expiry

1. Add items to cart.
2. Simulate 31 days passing (advance localStorage timestamp).
3. Reload the page.
4. **Expected**: cart is silently cleared. No error message.

### TC-PERSIST-013: Timer reset on visit

1. Add items to cart.
2. Simulate 25 days passing. Visit the page (resets timer).
3. Simulate another 25 days (50 total, but only 25 since last visit).
4. **Expected**: cart is still present (timer reset on day 25).

### TC-PERSIST-014: Price update on restore

1. Add an item at $149.
2. Simulate a catalog price change (item now $159).
3. Restore the cart.
4. **Expected**: item shows $159 (current price), not $149 (stale price).

### TC-PERSIST-015: Out-of-stock item handling

1. Add an item to cart.
2. Simulate the item going out of stock.
3. Restore the cart.
4. **Expected**: item is flagged or removed with a notification.

### TC-PERSIST-016: Signed-in cross-device

1. Sign in and add items on device A.
2. Sign in on device B.
3. **Expected**: cart from device A is available on device B (server-side storage).

### TC-PERSIST-017: No explicit save action

1. Add items to cart.
2. Navigate away (close tab, different URL).
3. Return to Patina.
4. **Expected**: cart is restored automatically. No "save cart" button was needed.
