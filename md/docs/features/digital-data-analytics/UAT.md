# UAT Script: digitalData Analytics Simulation


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Simulated `digitalData` object mirroring production analytics payloads
**Initial Pilot Brand:** TBD (single brand rollout, then expansion to remaining brands)

---

## In This Release

### Release Notes

- Patina now exposes a `window.digitalData` object on every page (cart, checkout, furniture checkout, confirmation) when the `showAnalytics` toggle is enabled.
- The object structure mirrors production as closely as possible, with values pulled from Patina's actual state (cart items, authentication status, loyalty tier, page name, checkout type).
- A slide-out **Analytics panel** provides two tabs: **Data Object** (formatted JSON tree of the current `digitalData`) and **Event Log** (chronological list of simulated analytics events).
- Changed values in the JSON tree briefly flash amber when they update, so viewers can see what's changing as they interact with checkout.
- The panel opens via **Ctrl+Shift+A** keyboard shortcut or via the Control Panel toggle.
- Simulated analytics events include: `PAGE_VIEW`, `ADD_TO_CART`, `REMOVE_FROM_CART`, `CHECKOUT_STARTED`, `PAYMENT_SELECTED`, `PROMO_APPLIED`, `PROMO_REMOVED`, `ORDER_PLACED`, `LOYALTY_ENROLLED`, `PROTECTION_PLAN_ADDED`, `PROTECTION_PLAN_REMOVED`, and `DELIVERY_METHOD_CHANGED`.

---

## User Scenarios: Panel Access

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Open via keyboard shortcut** | 1. Enable `showAnalytics` in the Control Panel. <br> 2. Press `Ctrl+Shift+A`. <br> 3. Verify the Analytics panel slides in from the left or bottom edge. <br> 4. Verify the checkout page remains visible behind the panel (not a modal overlay). <br> 5. Press `Ctrl+Shift+A` again. <br> 6. Verify the panel closes (toggle behavior). | |
| **Open via Control Panel toggle** | 1. Open the Control Panel. <br> 2. Find the `showAnalytics` toggle under Debug Tools. <br> 3. Enable it. <br> 4. Verify the Analytics panel becomes accessible (visible or openable via shortcut). <br> 5. Disable the toggle. <br> 6. Verify the panel closes and `window.digitalData` is removed from the window object. | |
| **Shortcut only works when enabled** | 1. Ensure `showAnalytics` is OFF in the Control Panel. <br> 2. Press `Ctrl+Shift+A`. <br> 3. Verify nothing happens — the shortcut is inactive when analytics is disabled. | |
| **Escape to close** | 1. Open the Analytics panel via `Ctrl+Shift+A`. <br> 2. Press the Escape key. <br> 3. Verify the panel closes. <br> 4. Verify the checkout page is unaffected. | |

---

## User Scenarios: Data Object Tab

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Correct structure on cart page** | 1. Enable `showAnalytics` and navigate to the cart page. <br> 2. Open the Analytics panel and select the Data Object tab. <br> 3. Verify the JSON tree shows the expected top-level keys: `events`, `page`, `x_cart`, `x_state`, `x_user`, `type`, `version`. <br> 4. Verify `page.pageName` is `"SHOPPING CART"`. <br> 5. Verify `page.attributes.shoppingCartPage` is `true`. | |
| **Correct structure on checkout page** | 1. Navigate to the standard checkout page. <br> 2. Open the Analytics panel. <br> 3. Verify `page.pageName` is `"CHECKOUT: SINGLE_PAGE"`. <br> 4. Verify `page.attributes.checkoutType` is `"regular"`. <br> 5. Verify `cart.items` reflects the actual cart contents. | |
| **Correct structure on furniture checkout** | 1. Set styling mode to "Patina" and load a cart with White Glove items. <br> 2. Navigate to checkout (furniture checkout auto-routes). <br> 3. Open the Analytics panel. <br> 4. Verify `page.attributes.checkoutType` is `"furniture"`. | |
| **Correct structure on confirmation page** | 1. Complete an order (Place Order). <br> 2. On the confirmation page, open the Analytics panel. <br> 3. Verify the data object includes order details: items purchased, payment method, shipping address, applied promos. | |
| **Cart item count reflects reality** | 1. Add 3 items to the cart. <br> 2. Open the Analytics panel on the cart page. <br> 3. Verify `x_cart.attributes.itemCount` is `3`. <br> 4. Remove 1 item from the cart. <br> 5. Verify `x_cart.attributes.itemCount` updates to `2`. | |
| **Authentication status — guest** | 1. Do not sign in (stay as guest). <br> 2. Open the Analytics panel. <br> 3. Verify `x_user.profile.authenticationStatus` is `"Anonymous"`. | |
| **Authentication status — signed in** | 1. Sign in with any persona (e.g., `sarah.mitchell@example.com`). <br> 2. Open the Analytics panel. <br> 3. Verify `x_user.profile.authenticationStatus` is `"Authenticated"`. | |
| **Loyalty tier reflects signed-in persona** | 1. Sign in with a Gold persona (e.g., `gold@rewards.com`). <br> 2. Open the Analytics panel. <br> 3. Verify `x_user.profile.loyaltyTier` is `"gold"`. <br> 4. Sign out and verify it changes to `"non-member"`. | |
| **JSON tree expand/collapse** | 1. Open the Analytics panel on the Data Object tab. <br> 2. Verify the JSON tree has collapsible nodes (click to expand/collapse nested objects). <br> 3. Collapse the `page` node. <br> 4. Verify its children are hidden. <br> 5. Expand it again. <br> 6. Verify children reappear. | |

---

## User Scenarios: Value Change Flash

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Flash on cart modification** | 1. Open the Analytics panel with the Data Object tab visible. <br> 2. Add an item to the cart. <br> 3. Verify the `x_cart.attributes.itemCount` value briefly flashes amber to indicate it changed. <br> 4. Verify the flash fades after a short duration (1-2 seconds). | |
| **Flash on brand switch** | 1. Open the Analytics panel. <br> 2. Switch the brand in the Control Panel (e.g., PB to WS). <br> 3. Verify relevant values flash amber as they update (e.g., page attributes, brand-related fields). | |
| **Flash on page navigation** | 1. Open the Analytics panel. <br> 2. Navigate from the cart page to checkout. <br> 3. Verify `page.pageName` flashes amber as it changes from `"SHOPPING CART"` to `"CHECKOUT: SINGLE_PAGE"`. | |

---

## User Scenarios: Event Log Tab

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **PAGE_VIEW event on navigation** | 1. Open the Analytics panel and select the Event Log tab. <br> 2. Navigate from the cart page to checkout. <br> 3. Verify a `PAGE_VIEW` event appears in the log with the new page name. <br> 4. Verify the event shows a timestamp. | |
| **ADD_TO_CART event** | 1. Open the Event Log tab. <br> 2. Add an item to the cart (via cart builder or scenario). <br> 3. Verify an `ADD_TO_CART` event appears in the log with the item details in the payload. | |
| **REMOVE_FROM_CART event** | 1. Remove an item from the cart. <br> 2. Verify a `REMOVE_FROM_CART` event appears in the log. | |
| **CHECKOUT_STARTED event** | 1. Navigate to checkout from the cart. <br> 2. Verify a `CHECKOUT_STARTED` event appears in the log. | |
| **PAYMENT_SELECTED event** | 1. On the checkout page, select a payment method. <br> 2. Verify a `PAYMENT_SELECTED` event appears in the log with the payment type. | |
| **PROMO_APPLIED / PROMO_REMOVED events** | 1. Enter a valid promo code on the cart or checkout page. <br> 2. Verify a `PROMO_APPLIED` event appears with the code. <br> 3. Remove the promo code. <br> 4. Verify a `PROMO_REMOVED` event appears. | |
| **ORDER_PLACED event** | 1. Complete a full checkout and click Place Order. <br> 2. On the confirmation page, check the Event Log. <br> 3. Verify an `ORDER_PLACED` event appears with the order total and item count. | |
| **PROTECTION_PLAN events** | 1. Add a protection plan to an eligible item. <br> 2. Verify a `PROTECTION_PLAN_ADDED` event appears. <br> 3. Remove the protection plan. <br> 4. Verify a `PROTECTION_PLAN_REMOVED` event appears. | |
| **DELIVERY_METHOD_CHANGED event** | 1. Change a delivery method (e.g., toggle White Glove options). <br> 2. Verify a `DELIVERY_METHOD_CHANGED` event appears. | |
| **Newest events at top** | 1. Perform several actions (navigate, add item, apply promo). <br> 2. Verify the Event Log displays newest events at the top of the scrollable list. | |
| **Event color coding** | 1. Trigger multiple event types (page view, cart change, order placement). <br> 2. Verify events are visually differentiated by type — different colors, icons, or labels for each event category. <br> 3. Verify the color coding is consistent and readable. | |

---

## User Scenarios: window.digitalData on Window

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **window.digitalData populated when enabled** | 1. Enable `showAnalytics` in the Control Panel. <br> 2. Open browser DevTools console. <br> 3. Type `window.digitalData` and press Enter. <br> 4. Verify the object is present and contains the expected structure. | |
| **window.digitalData absent when disabled** | 1. Disable `showAnalytics` in the Control Panel. <br> 2. Open browser DevTools console. <br> 3. Type `window.digitalData` and press Enter. <br> 4. Verify the object is `undefined` (clean window). | |
| **Real-time updates on window object** | 1. Enable analytics. <br> 2. In the DevTools console, run `window.digitalData.x_cart.attributes.itemCount` — note the value. <br> 3. Add an item to the cart. <br> 4. Re-run the same command. <br> 5. Verify the item count has incremented. | |

---

## User Scenarios: Panel Behavior

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Panel does not block checkout** | 1. Open the Analytics panel. <br> 2. Interact with the checkout page (click buttons, fill forms, navigate). <br> 3. Verify the checkout page remains fully functional with the panel open. <br> 4. Verify the panel is a slide-out, not a modal overlay. | |
| **Panel resize** | 1. Open the Analytics panel. <br> 2. If the panel supports resizing (drag edge), drag to resize. <br> 3. Verify the panel resizes smoothly and the JSON tree / event log adapts to the new width. <br> 4. Verify the checkout page layout adjusts appropriately. | |
| **Panel persists across page navigation** | 1. Open the Analytics panel on the cart page. <br> 2. Navigate to checkout. <br> 3. Verify the panel remains open. <br> 4. Verify the Data Object tab updates to reflect the new page. | |
