# UAT: Screen ID Navigation API


> Feature: screen-id-navigation | Version: v1.0.7.9 | Created: 2026-03-29

Covers the Screen ID registry, `goToScreenId()` API, `listScreenIds()` /
`getScreenId()` discovery methods, URL parameter support, and the requirement
that every UI state is addressable.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `screenIds.js`, `App.jsx`, `urlParams.js`, `ScreenID.jsx`
**Settings:** `showScreenIds` (bool) for badge visibility

---

## Prerequisites

All tests assume:
- App is running in dev mode (dev API available on `window.__PATINA`)
- Browser console accessible for API calls
- Default brand: Pottery Barn unless noted

**Dev API shortcuts:**
```js
window.__PATINA.goToScreenId('CART-FILLED')
window.__PATINA.listScreenIds()
window.__PATINA.getScreenId('MODAL-ADDR-LIST')
```

---

## 1. goToScreenId() -- Page Navigation

### TC-1.1: Navigate to cart page
**Steps:**
1. Open browser console
2. Run `window.__PATINA.goToScreenId('CART-FILLED')`

**Expected:**
- App navigates to cart page
- Cart is populated with items (Worst Case scenario loads)
- No manual UI traversal required

### TC-1.2: Navigate to empty cart
**Steps:**
1. Run `window.__PATINA.goToScreenId('CART-EMPTY')`

**Expected:** Cart page with no items. Empty cart landing experience renders
(Recently Viewed, Shop by Category, Recommendations).

### TC-1.3: Navigate to checkout
**Steps:**
1. Run `window.__PATINA.goToScreenId('CHECKOUT-DEFAULT')`

**Expected:** Checkout page renders with items in cart.

### TC-1.4: Navigate to confirmation
**Steps:**
1. Run `window.__PATINA.goToScreenId('CONFIRMATION-DEFAULT')`

**Expected:** Order confirmation page renders with mock order data.

### TC-1.5: Navigate to furniture checkout
**Steps:**
1. Run `window.__PATINA.goToScreenId('FURNITURE-CHECKOUT')`

**Expected:** Furniture checkout page renders (requires White Glove items
in cart -- the Screen ID setup loads them).

---

## 2. goToScreenId() -- Modal Navigation

### TC-2.1: Open address book modal
**Steps:**
1. Run `window.__PATINA.goToScreenId('MODAL-ADDR-LIST')`

**Expected:**
- App navigates to the correct page (checkout)
- Address book modal opens after a short delay for page render
- Modal displays saved addresses

### TC-2.2: Open payment modal
**Steps:**
1. Run `window.__PATINA.goToScreenId('MODAL-PAY-DEFAULT')`

**Expected:** Payment method modal opens on the checkout page.

### TC-2.3: Open sign-in gate
**Steps:**
1. Run `window.__PATINA.goToScreenId('MODAL-CHECKOUT-GATE')`

**Expected:** Checkout sign-in gate modal/flyout opens.

### TC-2.4: Open sign-in gate to specific screen
**Steps:**
1. Run `window.__PATINA.goToScreenId('MODAL-CHECKOUT-GATE-PASSWORD')` (if registered)

**Expected:** Sign-in gate opens directly to the password entry screen.

---

## 3. goToScreenId() -- Flyout Navigation

### TC-3.1: Open NLA flyout
**Steps:**
1. Run `window.__PATINA.goToScreenId('FLYOUT-NLA')`

**Expected:**
- NLA scenario loads
- Flyout triggers after scenario load (with appropriate delay)
- NLA group summary screen visible

### TC-3.2: Open store picker flyout
**Steps:**
1. Run `window.__PATINA.goToScreenId('FLYOUT-STORE-PICKER')`

**Expected:** Store picker flyout opens on the cart page.

---

## 4. goToScreenId() -- Styling Variants

### TC-4.1: Cart in Patina mode
**Steps:**
1. Run `window.__PATINA.goToScreenId('CART-PATINA')`

**Expected:** Cart page renders in Patina styling mode. Settings automatically
configured.

### TC-4.2: Cart in Patina dark mode
**Steps:**
1. Run `window.__PATINA.goToScreenId('CART-PATINA-DARK')`

**Expected:** Cart page renders in Patina + dark mode. Both settings applied
via the setup function.

### TC-4.3: Cart in Today mode
**Steps:**
1. Start in Patina mode
2. Run `window.__PATINA.goToScreenId('CART-CURRENT-DESIGN')` (or equivalent ID)

**Expected:** Cart page renders in Today styling mode.

---

## 5. listScreenIds() -- Discovery

### TC-5.1: Returns all registered IDs
**Steps:**
1. Run `window.__PATINA.listScreenIds()` in console

**Expected:**
- Returns an array of strings
- All IDs are UPPER-KEBAB-CASE
- Includes entries from every category: CART-, CHECKOUT-, FURNITURE-,
  CONFIRMATION-, MODAL-, FLYOUT-, DEV-
- Array is non-empty (dozens to hundreds of entries)

### TC-5.2: IDs are sorted or grouped logically
**Steps:**
1. Run `window.__PATINA.listScreenIds()`
2. Review the output

**Expected:** IDs are organized by prefix (all CART- together, all MODAL-
together, etc.). Useful for discovery.

---

## 6. getScreenId() -- Inspection

### TC-6.1: Returns registry entry for valid ID
**Steps:**
1. Run `window.__PATINA.getScreenId('CART-FILLED')`

**Expected:** Returns the registry object with `page`, `scenario`,
`description`, and any other fields for that Screen ID.

### TC-6.2: Returns undefined for unknown ID
**Steps:**
1. Run `window.__PATINA.getScreenId('NONEXISTENT-ID')`

**Expected:** Returns `undefined`. No error thrown.

---

## 7. URL Parameter Support

### TC-7.1: screenId URL parameter navigates on load
**Steps:**
1. Navigate to `http://localhost:5173/patina/?screenId=CART-PATINA`

**Expected:**
- App loads and automatically calls `goToScreenId('CART-PATINA')`
- Cart page renders in Patina mode
- URL is cleaned after navigation (no `?screenId=` remains)

### TC-7.2: screenId takes precedence over other params
**Steps:**
1. Navigate to `http://localhost:5173/patina/?screenId=CART-FILLED&scenario=nla`

**Expected:** `screenId` param wins. Cart renders with the Worst Case scenario
(as defined by `CART-FILLED`), not the NLA scenario.

### TC-7.3: URL cleaned after navigation
**Steps:**
1. Navigate with `?screenId=CHECKOUT-PATINA`
2. After the page renders, check the URL bar

**Expected:** `?screenId=` parameter is removed from the URL via
`history.replaceState`. Clean URL remains.

### TC-7.4: Invalid screenId in URL
**Steps:**
1. Navigate to `?screenId=FAKE-SCREEN`

**Expected:** Console warning logged. App loads normally (default state).
No crash, no blank screen.

---

## 8. Unknown ID Handling

### TC-8.1: Unknown ID logs warning
**Steps:**
1. Run `window.__PATINA.goToScreenId('DOES-NOT-EXIST')`
2. Check browser console

**Expected:** Warning message in console (e.g., "Unknown Screen ID:
DOES-NOT-EXIST"). No navigation occurs. No error thrown.

---

## 9. Screen ID Badges

### TC-9.1: Badges visible in dev mode
**Steps:**
1. Enable `showScreenIds` in Control Panel
2. Navigate through cart, checkout, confirmation

**Expected:** Screen ID badges visible on each page, modal, and flyout.
Badge text matches the registered Screen ID string.

### TC-9.2: Badges hidden when toggle off
**Steps:**
1. Disable `showScreenIds`
2. Navigate through the app

**Expected:** No Screen ID badges visible anywhere.

---

## 10. Completeness

### TC-10.1: Every page has a Screen ID
**Steps:**
1. Navigate to: cart, checkout, furniture checkout, confirmation, master card list
2. Check for Screen ID badges (with `showScreenIds` enabled)

**Expected:** Every page has at least one Screen ID badge.

### TC-10.2: Every modal has a Screen ID
**Steps:**
1. Open: address book, payment, gift options, sign-in gate, legal,
   personalization, share cart, email preview
2. Check for Screen ID badges

**Expected:** Every modal displays a Screen ID badge.

### TC-10.3: Dev tools have Screen IDs
**Steps:**
1. Navigate to Master Card List
2. Open Analytics Panel

**Expected:** Both dev tools display Screen ID badges (DEV- prefix).

---

## 11. Edge Cases

### TC-11.1: Rapid successive goToScreenId calls
**Steps:**
1. Run `window.__PATINA.goToScreenId('CART-FILLED')` immediately followed by
   `window.__PATINA.goToScreenId('CHECKOUT-PATINA')`

**Expected:** App settles on the last-called Screen ID (checkout in Patina).
No crashes or stuck states from rapid calls.

### TC-11.2: goToScreenId with open modal
**Steps:**
1. Open the address book modal
2. Run `window.__PATINA.goToScreenId('CART-EMPTY')`

**Expected:** Modal closes first, then navigation proceeds to the empty cart.
No stale modal left on screen.
