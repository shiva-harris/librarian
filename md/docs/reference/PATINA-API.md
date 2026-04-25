# `window.__PATINA` — Dev Console API


> Created: 2026-03-16 | Last updated: 2026-03-29 | v1.0.7.5

> Programmatic access to Patina's UI state from the browser console or preview tools.
> Defined in `src/App.jsx`. Available whenever the app is mounted.

---

## Screen ID Navigation

### `goToScreenId(id)`
Navigate to any screen state by its unique Screen ID. Handles page navigation, settings
configuration, modal/flyout opening, scenario loading, and sign-in gate screen selection
in a single call. See `SCREEN-IDS.md` for the full registry.

```js
__PATINA.goToScreenId('CART-PATINA-DARK')       // Cart in Patina dark mode
__PATINA.goToScreenId('CHECKOUT-PATINA')        // Checkout in Patina styling
__PATINA.goToScreenId('MODAL-ADDR-LIST')        // Address book modal on checkout
__PATINA.goToScreenId('FLYOUT-NLA')             // NLA inventory resolution flyout
__PATINA.goToScreenId('FURNITURE-CHECKOUT')     // Furniture checkout Patina
__PATINA.goToScreenId('CONFIRMATION-DEFAULT')   // Order confirmation with mock data
```

Also available as a URL parameter: `?screenId=CART-PATINA-DARK`

### `listScreenIds()`
Returns an array of all registered Screen ID strings. Useful for discovery.

```js
__PATINA.listScreenIds()
// → ['CART-EMPTY', 'CART-FILLED', 'CART-PATINA', 'CART-PATINA-DARK', ...]
```

### `getScreenId(id)`
Returns the registry entry for a Screen ID, or `undefined` if not found.
Useful for inspecting what a Screen ID does before navigating.

```js
__PATINA.getScreenId('CHECKOUT-PATINA')
// → { page: 'checkout', scenario: 'worstCase', setup: fn, description: 'Checkout in Patina styling mode' }
```

---

## Navigation

### `goTo(page)`
Navigate directly to a page without clicking through the UI.

```js
__PATINA.goTo('cart')                    // Shopping cart
__PATINA.goTo('checkout')                // Standard checkout (Patina Checkout)
__PATINA.goTo('furnitureCheckout')       // Furniture checkout (Patina + WG items)
__PATINA.goTo('confirmation')            // Standard order confirmation
__PATINA.goTo('furnitureConfirmation')   // Furniture order confirmation
__PATINA.goTo('masterCardList')          // Master Card List (dev tool)
```

### `goToConfirmation()`
Jump straight to the confirmation page with mock order data — no cart or checkout required.
Generates a random 12-digit order number and populates two demo items (sofa + pillow).

```js
__PATINA.goToConfirmation()
```

---

## Scenarios & Flyout

### `loadScenario(key)`
Load a pre-built cart scenario.

```js
__PATINA.loadScenario('nla')        // No Longer Available
__PATINA.loadScenario('backorder')  // Extreme Backorder
__PATINA.loadScenario('partial')    // Partial Availability
__PATINA.loadScenario('worstCase')  // Worst Case (all types)
```

### `triggerFlyout()`
Trigger the NLA/XBO flyout. Requires a scenario to be loaded first.

```js
__PATINA.loadScenario('nla')
__PATINA.triggerFlyout()
```

---

## Brand & Settings

### `setBrand(id)`
Switch the active brand. Updates colors, fonts, logo, navigation, and product catalog.

```js
__PATINA.setBrand('pottery-barn')
__PATINA.setBrand('williams-sonoma')
__PATINA.setBrand('west-elm')
__PATINA.setBrand('pottery-barn-kids')
__PATINA.setBrand('pottery-barn-teen')
__PATINA.setBrand('mark-and-graham')
__PATINA.setBrand('rejuvenation')
__PATINA.setBrand('green-row')
__PATINA.setBrand('dormify')
```

### `setSetting(key, value)`
Update any control panel setting by key.

```js
__PATINA.setSetting('stylingMode', 'patina')  // 'currentDesign' | 'patina'
__PATINA.setSetting('demoMode', true)
__PATINA.setSetting('isGroupedMode', true)
__PATINA.setSetting('showScreenIds', true)
__PATINA.setSetting('holidayMode', true)
__PATINA.setSetting('saleMode', true)
```

### `setDemoMode(on)`
Shorthand for toggling demo mode.

```js
__PATINA.setDemoMode(true)   // Simplified control panel for presentations
__PATINA.setDemoMode(false)  // Full dev control panel
```

---

## Modals

### `openModal(name)`
Open a specific modal by name.

```js
__PATINA.openModal('addressBook')      // 100-address book
__PATINA.openModal('payment')          // Payment method selector
__PATINA.openModal('gift')             // Gift options (message + wrap)
__PATINA.openModal('legal')            // Terms & Privacy
__PATINA.openModal('giftCard')         // Gift card editor (uses first cart item)
__PATINA.openModal('personalization')  // Personalization editor (uses first cart item)
```

### `closeModals()`
Close all open modals at once.

```js
__PATINA.closeModals()
```

---

## Panels & Overlays

### `openControlPanel()` / `closeControlPanel()`
Toggle the settings sidebar.

```js
__PATINA.openControlPanel()
__PATINA.closeControlPanel()
```

### `openCartBuilder()` / `closeCartBuilder()`
Toggle the cart builder overlay.

```js
__PATINA.openCartBuilder()
__PATINA.closeCartBuilder()
```

---

## Sharing

### `getShareUrl()`
Returns a shareable URL encoding all non-default state (brand, page, settings, scenario).

```js
__PATINA.getShareUrl()
// → "https://shiva-harris.github.io/patina/?brand=west-elm&page=checkout&..."
```

### `copyShareUrl()`
Copies the shareable URL to the clipboard and returns it.

```js
__PATINA.copyShareUrl()
```

---

## Special Modes

### `setSwatchCheckout(on)`
Toggle swatch checkout mode. When enabled, navigates to checkout in a minimal swatch-only view.

```js
__PATINA.setSwatchCheckout(true)
__PATINA.setSwatchCheckout(false)
```

### `replayIntro()`
Replay the cinematic intro sequence. Clears the localStorage gate so it plays again.

```js
__PATINA.replayIntro()
```

---

## Quick Recipes

```js
// Navigate to any screen by ID (simplest approach)
__PATINA.goToScreenId('CART-PATINA-DARK')
__PATINA.goToScreenId('FLYOUT-NLA')
__PATINA.goToScreenId('MODAL-ADDR-LIST')

// Full demo setup: switch brand, load scenario, trigger flyout
__PATINA.setBrand('west-elm')
__PATINA.loadScenario('worstCase')
__PATINA.triggerFlyout()

// Switch to patina presentation mode
__PATINA.setDemoMode(true)
__PATINA.setSetting('stylingMode', 'patina')

// Jump to confirmation without going through checkout
__PATINA.goToConfirmation()

// Discover all available Screen IDs
__PATINA.listScreenIds()

// Get a shareable link to your current state
__PATINA.copyShareUrl()
```
