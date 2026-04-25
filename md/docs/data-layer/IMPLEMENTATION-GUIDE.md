# Analytics Implementation Guide

> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.3.1

How to use Patina's analytics simulation for Tealium tag validation, SPARC
DataLayerRecorder rule verification, and checkout analytics QA. This guide is
intended for analytics engineers, tag managers, and QA analysts.

---

## Table of Contents

1. [Enabling the Analytics Panel](#enabling-the-analytics-panel)
2. [The Data Object Tab](#the-data-object-tab)
3. [The Event Log Tab](#the-event-log-tab)
4. [Console Access](#console-access)
5. [Mapping to Production](#mapping-to-production)
6. [Validating Tag Implementations](#validating-tag-implementations)
7. [Limitations](#limitations)

---

## 1. Enabling the Analytics Panel

There are two ways to activate the analytics debug panel:

| Method | Steps |
|--------|-------|
| **Keyboard shortcut** | Press `Ctrl+Shift+A` (Windows/Linux) or `Cmd+Shift+A` (Mac) from any page |
| **Control Panel toggle** | Open the Control Panel (gear icon or `Ctrl+Shift+S`) and navigate to Debug Tools, then toggle "Analytics Panel" on |

Once enabled, the analytics panel appears as a fixed overlay at the bottom of the viewport.
It contains two tabs: **Data Object** and **Event Log**. The panel persists across page
navigations and can be minimized by clicking the collapse handle.

To disable, use the same shortcut or toggle.

---

## 2. The Data Object Tab

The Data Object tab displays a live JSON tree view of `window.digitalData` — the persistent
data layer that mirrors production's structure.

### Features

| Feature | Behavior |
|---------|----------|
| **Live updates** | The tree re-renders automatically whenever any `digitalData` field changes. No manual refresh needed. |
| **Change highlighting** | Fields that changed in the last 3 seconds flash with an amber highlight, making it easy to spot what a user action modified. |
| **Expandable nodes** | Nested objects (`page`, `x_cart`, `x_user`, `x_promo`) can be expanded or collapsed individually. All nodes start expanded. |
| **Copy to clipboard** | Click the copy icon next to any node to copy its JSON value to the clipboard. Useful for pasting into Tealium tag rule comparisons. |
| **Type annotations** | Each field shows its data type in a muted label: `string`, `number`, `boolean`, `array`, `null`. |

### What to Look For

When validating data layer population, confirm:

- `page.pageName` updates on every navigation
- `x_cart.itemCount` matches the visible number of cart items
- `x_cart.items` array length matches `itemCount`
- `x_user.authenticationStatus` changes from `'anonymous'` to `'authenticated'` or `'guest'` after sign-in
- `x_promo` fields clear to `null` when a promo is removed (not empty string)
- Item-level fields (`whiteGlove`, `personalized`, `giftWrap`, `protectionPlan`) reflect the current state of each item's toggles

---

## 3. The Event Log Tab

The Event Log tab shows a chronological record of every analytics event that has fired
during the current session.

### Display Format

Each event entry shows:

| Column | Description |
|--------|-------------|
| **Timestamp** | Time the event fired (HH:MM:SS.ms format) |
| **Event name** | The event identifier (e.g., `PAGE_VIEW`, `ADD_TO_CART`) |
| **Category badge** | Color-coded category label |
| **Payload** | Expandable JSON payload. Click to expand/collapse. |

### Category Color Coding

| Category | Color | Events |
|----------|-------|--------|
| `page` | Blue | `PAGE_VIEW`, `CHECKOUT_STARTED` |
| `cart` | Amber | `ADD_TO_CART`, `REMOVE_FROM_CART`, `PROTECTION_PLAN_ADDED`, `PROTECTION_PLAN_REMOVED`, `DELIVERY_METHOD_CHANGED` |
| `payment` | Purple | `PAYMENT_SELECTED` |
| `promo` | Teal | `PROMO_APPLIED`, `PROMO_REMOVED` |
| `success` | Olive | `ORDER_PLACED`, `LOYALTY_ENROLLED` |

### Behavior

- Events are listed newest-first (most recent at top).
- The log retains the last 100 events. Older events are discarded.
- Click "Clear Log" to reset the event history.
- Click "Export Log" to download the full event history as a JSON file, suitable for attaching to QA tickets or Tealium validation reports.

---

## 4. Console Access

When the analytics panel is enabled, the full `digitalData` object is accessible from
the browser DevTools console:

```js
// Read the full data layer
window.digitalData

// Inspect a specific section
window.digitalData.x_cart
window.digitalData.x_user.authenticationStatus

// Check current promo state
window.digitalData.x_promo

// Get cart item count
window.digitalData.x_cart?.itemCount
```

You can also access the event log programmatically:

```js
// Get all recorded events
window.__analyticsLog

// Filter to a specific event type
window.__analyticsLog.filter(e => e.name === 'PAGE_VIEW')

// Get the last fired event
window.__analyticsLog[0]
```

This is useful for automated validation scripts and for inspecting event payloads
without the panel overlay.

---

## 5. Mapping to Production

Patina's `digitalData` structure was modeled by capturing the real data layer from
production WSI cart and checkout pages using SPARC DataLayerRecorder. The goal is
field-level parity so that Tealium tag rules developed against Patina will work
identically in production.

### Field Mapping Table

| Patina Field | Production Field | Match Level |
|-------------|-----------------|-------------|
| `page.pageName` | `page.pageName` | Exact |
| `page.pageCategory` | `page.pageCategory` | Exact |
| `page.attributes.architecture` | `page.attributes.architecture` | Structural (value differs) |
| `x_cart.itemCount` | `x_cart.itemCount` | Exact |
| `x_cart.items[].sku` | `x_cart.items[].sku` | Exact format |
| `x_cart.items[].unitPrice` | `x_cart.items[].unitPrice` | Exact |
| `x_cart.items[].salePrice` | `x_cart.items[].salePrice` | Exact |
| `x_user.authenticationStatus` | `x_user.authenticationStatus` | Exact values |
| `x_user.loyaltyTier` | `x_user.loyaltyTier` | Exact values |
| `x_promo.code` | `x_promo.code` | Exact |
| `cart.items` (checkout page) | `cart.items` (checkout page) | Exact key change |

### Key Parity Notes

- **Cart vs Checkout key names:** On the cart page, cart data lives under `x_cart`. On
  the checkout page, it moves to `cart`. This matches a known production behavior where
  the two pages use different data layer keys. Tag rules must account for both.
- **SKU format:** Patina SKUs follow the production format: `{BRAND_PREFIX}-{NUMERIC_ID}`
  (e.g., `PB-1010004`, `WS-2030015`, `WE-3050008`).
- **Price format:** All prices are numbers (not strings), in USD, without currency symbols.
  This matches production.
- **Authentication states:** The three values (`anonymous`, `guest`, `authenticated`)
  match production exactly. There is no `logged_in` variant.

---

## 6. Validating Tag Implementations

Use the following workflow to verify that Tealium tag firing rules align with Patina's
event output. This is the primary use case for the analytics simulation.

### Step-by-Step Validation Workflow

1. **Enable the analytics panel** using `Ctrl+Shift+A`.

2. **Open the Event Log tab** and click "Clear Log" to start with a clean slate.

3. **Walk through the checkout flow you want to validate:**
   - Load a scenario or build a cart using Quick Start presets.
   - Interact with cart features (protection plans, delivery toggles, promo codes).
   - Proceed to checkout (guest or signed-in).
   - Select payment method.
   - Place the order.

4. **Compare the Event Log against your Tealium tag firing rules:**

   | Validation Check | How to Verify |
   |-----------------|---------------|
   | Tag fires on correct event | Event name in log matches the trigger in your Tealium rule |
   | Payload contains required fields | Expand event payload and confirm all fields your tag needs are present and non-null |
   | Field values are correct types | Check type annotations in the Data Object tab |
   | Events fire in expected order | Scroll through the log and confirm sequencing matches the expected flow |
   | No duplicate events | Search for repeated event names at the same timestamp |
   | No missing events | Compare log against the expected sequence in DATA-LAYER-REFERENCE.md |

5. **Export the log** for documentation. Attach to your tag validation ticket.

### Using Patina's Dev API for Targeted Validation

Instead of clicking through the full UI, use the `window.__PATINA` dev API to jump
directly to the state you need:

```js
// Test a specific scenario
window.__PATINA.loadScenario('nla')

// Switch brands to validate brand-specific behavior
window.__PATINA.setBrand('williams-sonoma')

// Jump to checkout without clicking through cart
window.__PATINA.goTo('checkout')

// Go directly to confirmation with mock order data
window.__PATINA.goToConfirmation()
```

This significantly speeds up validation cycles when testing specific tag rules.

### Batch Validation Checklist

Use this checklist when performing a full analytics QA pass:

| # | Test Case | Expected Events | Pass/Fail |
|---|-----------|----------------|-----------|
| 1 | Load NLA scenario | `ADD_TO_CART` with `source: 'scenario'` | |
| 2 | Add protection plan to sofa | `PROTECTION_PLAN_ADDED` with correct `planPrice` | |
| 3 | Remove protection plan | `PROTECTION_PLAN_REMOVED` with matching SKU | |
| 4 | Toggle White Glove to Doorstep | `DELIVERY_METHOD_CHANGED` with correct `from`/`to` | |
| 5 | Apply promo code SAVE20 | `PROMO_APPLIED` with `type: 'percent'`, `value: 20` | |
| 6 | Remove promo code | `PROMO_REMOVED` with `reason: 'user'` | |
| 7 | Remove an item from cart | `REMOVE_FROM_CART` with correct SKU and price | |
| 8 | Navigate to checkout as guest | `PAGE_VIEW` (checkout) + `CHECKOUT_STARTED` with `isGuest: true` | |
| 9 | Select Visa payment | `PAYMENT_SELECTED` with `type: 'visa'` | |
| 10 | Place order | `ORDER_PLACED` with all required fields populated | |
| 11 | Confirm navigation to confirmation | `PAGE_VIEW` (confirmation) | |
| 12 | Verify digitalData on confirmation | `page.pageName: 'orderConfirmation'`, cart cleared | |

---

## 7. Limitations

The analytics simulation is designed for structure and payload validation, not for
end-to-end tag firing in a production tag management system. Keep these limitations
in mind:

| Limitation | Detail |
|-----------|--------|
| **No Tealium/GTM integration** | Events are captured internally and displayed in the panel. No actual Tealium utag.js or Google Tag Manager container is loaded. Network tag requests do not fire. |
| **No network requests** | Events are recorded in-memory only. No data is sent to any analytics endpoint, data warehouse, or third-party collector. |
| **Synchronous event timing** | Events fire synchronously during React state updates. In production, Tealium dispatches events asynchronously, which can affect ordering when multiple events fire in rapid succession. |
| **Cart key discrepancy** | The cart page uses `x_cart` while checkout uses `cart` for the same data. This mirrors production but must be accounted for in tag rules that span both pages. |
| **No cross-domain tracking** | Production checkout may involve cross-domain navigation (e.g., payment processor redirects). Patina is a single-domain SPA and does not simulate cross-domain state. |
| **Simulated order numbers** | `ORDER_PLACED` generates client-side order numbers in the format `WSI-XXXXXXXX`. These do not correspond to real OMS records. |
| **No A/B test bucketing** | Production analytics include test bucket assignments (e.g., Optimizely experiment IDs). Patina does not simulate test bucketing, though its 3 styling modes and 92 settings can serve as manual feature flag proxies. |
| **100-event cap** | The Event Log retains only the most recent 100 events. For extended sessions, export periodically. |
| **No session/visitor IDs** | Production analytics include persistent visitor IDs and session tokens. Patina does not generate or track these identifiers. |

### What the Simulation IS Good For

Despite these limitations, the analytics simulation reliably validates:

- **Data layer structure** — Field names, nesting, and types match production
- **Event completeness** — All expected events fire for a given user flow
- **Payload correctness** — Event payloads contain the right data at the right time
- **Event sequencing** — Events fire in the expected order
- **State transitions** — `digitalData` updates correctly as the user interacts
- **Edge cases** — Guest vs signed-in, empty cart, promo stacking, multi-delivery-type orders

---

## See Also

- [DEV-GUIDE.md](../engineering/DEV-GUIDE.md) — Architecture, component registry, and conventions for the codebase that emits these events
- [DATA-LAYER-REFERENCE.md](DATA-LAYER-REFERENCE.md) — Full event catalog with payload schemas and sequencing rules
