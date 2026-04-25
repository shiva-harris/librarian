# digitalData Analytics Simulation — Requirements


> Created: 2026-03-20 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Simulated `digitalData` object mirroring production analytics payloads
**Status:** Implemented
**Date:** Mar 20, 2026

---

## Overview

Production checkout exposes a `window.digitalData` object on every page — a
structured analytics payload consumed by Tealium, SPARC DataLayerRecorder, and
WSI's internal tracking systems. This object captures everything: what page the
customer is on, what's in their cart, how they're paying, their loyalty tier,
and every component lifecycle event.

Patina should simulate a realistic `digitalData` object that updates as the
customer moves through the checkout flow. This serves two audiences:

1. **Analytics teams** can see exactly what data points checkout surfaces and
   verify that the app's flows would produce the right tracking events
2. **Stakeholders** can see the depth of data captured at each step, reinforcing
   that Patina isn't just a pretty face — it thinks about measurement too

## Production `digitalData` Structure

Based on real captures from production Cart and Checkout pages:

### Cart Page (`pageName: "SHOPPING CART"`)
```js
window.digitalData = {
  events: [...],           // addComponent, updateLayer, elementInteraction, etc.
  history: [...],          // SPARC DataLayerRecorder component lifecycle entries
  page: {
    pageName: "SHOPPING CART",
    pageCategory: { primaryCategory: "shoppingcart" },
    attributes: {
      architecture: "dp",
      cmCategoryId: "CHECKOUT",
      cmPageId: "SHOPPING CART",
      designChat: "salesforce",
      expressCheckout: false,
      expressEligible: false,
      pwa: false,
      shoppingCartPage: true,
      technology: "dp",
    },
    hitDepth: 5,
  },
  x_cart: {
    attributes: { itemCount: N },
    orders: [{ orderType: "normal", items: [...] }],
    price: undefined,
  },
  x_state: { market: "USA", countryCode: "USA", currencyCode: "USD" },
  x_user: {
    profile: {
      authenticationStatus: "Anonymous" | "Authenticated",
      loyaltyTier: "non-member" | "silver" | "gold",
      designTradeMemberTier: "non-member" | "trade",
    },
  },
  type: "mixin",
  version: "0.1",
};
```

### Checkout Page (`pageName: "CHECKOUT: SINGLE_PAGE"`)
```js
window.digitalData = {
  // Same structure but different values:
  page: {
    pageName: "CHECKOUT: SINGLE_PAGE",
    pageCategory: { primaryCategory: "checkout", categories: ["checkout"] },
    attributes: {
      architecture: "mfe",
      checkoutType: "regular",
      expressActive: false,
      mobile: false,
      pwa: false,
      technology: "vue",
    },
  },
  cart: {
    attributes: {
      hasConveyableConsolidation: false,
      hasInHomeConsolidation: false,
      autoConsolidationEligibility: "Ineligible",
      upsAccessPointEligibility: "Ineligible",
    },
    items: [{ sku: "1298455", porchInstallationService: false, primaryGroupId: "dream-recliner" }],
    subOrders: [{ address: {}, deliveryGroups: [...], eligibleServiceLevels: [...] }],
  },
  // events, history, x_state, x_user same pattern as cart
};
```

### Order Confirmation Page
```js
// Includes full order details: what was purchased, payment method used,
// shipping address, delivery selections, applied promos, loyalty enrollment
```

## Requirements

### R1: Simulated `digitalData` Object

**R1.1** Expose `window.digitalData` on every Patina page (cart, checkout,
furniture checkout, confirmation) when dev mode is active

**R1.2** The object structure should mirror production as closely as possible,
using the schemas captured above

**R1.3** Values should be REAL — pulled from Patina's actual state:
- `x_cart.items` → populated from the actual cart items
- `x_cart.attributes.itemCount` → actual item count
- `x_user.profile.authenticationStatus` → "Anonymous" (guest) or "Authenticated" (signed in)
- `x_user.profile.loyaltyTier` → based on selected payment card / rewards tier
- `page.pageName` → based on current page
- `page.attributes.checkoutType` → "regular" or "furniture"
- `cart.attributes.hasInHomeConsolidation` → based on shipment consolidation state

**R1.4** The object should update in real-time as state changes (brand switch,
cart modification, payment selection, etc.)

### R2: Dev Panel UI

**R2.1** Add a collapsible "Analytics" panel in dev mode (accessible from the
Control Panel or a separate keyboard shortcut)

**R2.2** The panel shows the current `digitalData` object in a formatted,
syntax-highlighted JSON tree (collapsible nodes)

**R2.3** Changed values should briefly highlight (flash amber) when they update,
so the viewer can see what's changing as they interact with checkout

**R2.4** The panel should be a slide-out from the left or bottom edge, not a
modal — so the checkout page remains visible while inspecting analytics

### R3: Event Log

**R3.1** Track simulated analytics events as the customer moves through the flow:
- `PAGE_VIEW` — on every page navigation
- `ADD_TO_CART` / `REMOVE_FROM_CART` — cart modifications
- `CHECKOUT_STARTED` — entering checkout
- `PAYMENT_SELECTED` — choosing a payment method
- `PROMO_APPLIED` / `PROMO_REMOVED` — promo code actions
- `ORDER_PLACED` — Place Order success
- `LOYALTY_ENROLLED` — Key Rewards enrollment
- `PROTECTION_PLAN_ADDED` / `PROTECTION_PLAN_REMOVED`
- `DELIVERY_METHOD_CHANGED` — White Glove ↔ Doorstep switch

**R3.2** Each event entry shows: timestamp, event name, and key data payload

**R3.3** Events appear in a scrollable list within the Analytics panel,
newest at the top

### R4: Control Panel Toggle

| Key | Type | Default | Section |
|-----|------|---------|---------|
| `showAnalytics` | boolean | false | Debug Tools |

**R4.1** When enabled, `window.digitalData` is populated and the Analytics
panel is accessible

**R4.2** When disabled, `window.digitalData` is not set (clean window)

### R5: Keyboard Shortcut

**R5.1** `Ctrl+Shift+A` toggles the Analytics panel open/closed

**R5.2** Only works when `showAnalytics` is enabled

## Out of Scope

- Real Tealium integration or tag firing
- SPARC DataLayerRecorder component lifecycle simulation (too internal)
- Network request simulation (no actual beacons sent)
- The `history` array from production (internal component tracking, not useful for demos)
