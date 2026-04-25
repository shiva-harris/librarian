# Analytics Event Catalog

> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.3.1

Comprehensive reference of every trackable analytics event in the Patina checkout
simulator. Use this catalog to validate Tealium tag configurations, build SPARC
DataLayerRecorder rules, and verify event payloads against production expectations.

---

## Table of Contents

1. [Event Summary](#event-summary)
2. [Event Definitions](#event-definitions)
3. [digitalData Object Schema](#digitaldata-object-schema)
4. [Event Sequencing](#event-sequencing)

---

## Event Summary

| # | Event Name | Category | Page(s) | Trigger |
|---|-----------|----------|---------|---------|
| 1 | `PAGE_VIEW` | page | All | Navigation between pages |
| 2 | `ADD_TO_CART` | cart | Cart | Scenario loaded or item added |
| 3 | `REMOVE_FROM_CART` | cart | Cart, Checkout | Item removed |
| 4 | `CHECKOUT_STARTED` | page | Checkout | User enters checkout |
| 5 | `PAYMENT_SELECTED` | payment | Checkout | Payment method chosen |
| 6 | `PROMO_APPLIED` | promo | Cart, Checkout | Valid promo code applied |
| 7 | `PROMO_REMOVED` | promo | Cart, Checkout | Promo code cleared |
| 8 | `ORDER_PLACED` | success | Checkout | Place Order clicked |
| 9 | `LOYALTY_ENROLLED` | success | Checkout, Confirmation | Key Rewards enrollment |
| 10 | `PROTECTION_PLAN_ADDED` | cart | Cart | Allstate plan checked |
| 11 | `PROTECTION_PLAN_REMOVED` | cart | Cart | Allstate plan unchecked |
| 12 | `DELIVERY_METHOD_CHANGED` | cart | Cart | White Glove / Doorstep toggle |

---

## Event Definitions

### 1. PAGE_VIEW

| Field | Detail |
|-------|--------|
| **Event name** | `PAGE_VIEW` |
| **Category** | `page` |
| **Fires when** | The user navigates between cart, checkout, and confirmation pages. Fires once per page transition. Does not fire on initial load (that is handled by the initial `digitalData` population). |
| **Page(s)** | Cart, Checkout, Confirmation |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `page` | `string` | Yes | Target page identifier: `'cart'`, `'checkout'`, or `'confirmation'` |
| `from` | `string` | Yes | Source page identifier. `'direct'` if no prior page in session |
| `timestamp` | `number` | Yes | Unix timestamp (ms) at fire time |

**Example payload:**
```json
{
  "page": "checkout",
  "from": "cart",
  "timestamp": 1711612800000
}
```

**Notes:**
- The furniture checkout variant fires `PAGE_VIEW` with `page: 'furnitureCheckout'` and `page: 'furnitureConfirmation'` for its dedicated pages.
- Navigation via the browser back button fires the event identically to in-app navigation.

---

### 2. ADD_TO_CART

| Field | Detail |
|-------|--------|
| **Event name** | `ADD_TO_CART` |
| **Category** | `cart` |
| **Fires when** | A scenario is loaded from the Control Panel, or individual items are added through the Cart Builder (Quick Start presets or Custom mode). Fires once per add operation, not once per item. |
| **Page(s)** | Cart |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `source` | `string` | Yes | `'scenario'`, `'preset'`, or `'custom'` |
| `scenarioId` | `string` | Conditional | Present when `source` is `'scenario'`. One of: `'nla'`, `'backorder'`, `'partial'`, `'worstCase'` |
| `presetId` | `string` | Conditional | Present when `source` is `'preset'`. The Quick Start preset key (e.g., `'modernLivingRoom'`) |
| `itemCount` | `number` | Yes | Number of items added in this operation |
| `brandId` | `string` | Yes | Active brand at time of add (e.g., `'pottery-barn'`) |

**Example payload (scenario):**
```json
{
  "source": "scenario",
  "scenarioId": "nla",
  "itemCount": 8,
  "brandId": "pottery-barn"
}
```

**Example payload (preset):**
```json
{
  "source": "preset",
  "presetId": "modernLivingRoom",
  "itemCount": 6,
  "brandId": "west-elm"
}
```

**Notes:**
- When a scenario replaces an existing cart, a single `ADD_TO_CART` fires for the new items. No `REMOVE_FROM_CART` events fire for the replaced items.
- The `itemCount` reflects the number of unique line items, not the sum of quantities.

---

### 3. REMOVE_FROM_CART

| Field | Detail |
|-------|--------|
| **Event name** | `REMOVE_FROM_CART` |
| **Category** | `cart` |
| **Fires when** | A single item is removed from the cart via the Remove link. Also fires when the NLA/XBO flyout resolves an item as "removed." |
| **Page(s)** | Cart, Checkout |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `sku` | `string` | Yes | Product SKU (e.g., `'PB-1010004'`) |
| `name` | `string` | Yes | Product display name |
| `price` | `number` | Yes | Unit price at time of removal |
| `quantity` | `number` | Yes | Quantity removed |
| `removalSource` | `string` | Yes | `'user'` (manual), `'flyout'` (NLA/XBO resolution), or `'moveToSaved'` (Save for Later) |

**Example payload:**
```json
{
  "sku": "PB-1010004",
  "name": "Big Sur Sofa",
  "price": 2499.00,
  "quantity": 1,
  "removalSource": "user"
}
```

**Notes:**
- Moving an item to Save for Later fires `REMOVE_FROM_CART` with `removalSource: 'moveToSaved'`. This matches production behavior where saved items are not counted in active cart metrics.
- Quantity edits that reduce quantity do not fire this event; they update the `digitalData.x_cart` object directly.

---

### 4. CHECKOUT_STARTED

| Field | Detail |
|-------|--------|
| **Event name** | `CHECKOUT_STARTED` |
| **Category** | `page` |
| **Fires when** | The user enters the checkout page, either through the sign-in gate (signed-in or guest) or by direct navigation. Fires once per checkout entry; re-entering after navigating back to cart fires again. |
| **Page(s)** | Checkout |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `checkoutType` | `string` | Yes | `'regular'` or `'furniture'` |
| `isGuest` | `boolean` | Yes | `true` if guest checkout, `false` if signed in |
| `authMethod` | `string` | Conditional | Present when `isGuest` is `false`. One of: `'email'`, `'google'`, `'apple'`, `'facebook'` |
| `itemCount` | `number` | Yes | Number of items in cart at checkout entry |
| `cartTotal` | `number` | Yes | Cart subtotal in dollars |
| `hasPromo` | `boolean` | Yes | Whether a promo code is active |

**Example payload:**
```json
{
  "checkoutType": "regular",
  "isGuest": true,
  "itemCount": 5,
  "cartTotal": 4892.00,
  "hasPromo": false
}
```

**Notes:**
- The sign-in gate modal itself does not fire this event. The event fires after the gate is resolved (sign-in completed or guest selected).
- For the furniture checkout variant, `checkoutType` is `'furniture'`.

---

### 5. PAYMENT_SELECTED

| Field | Detail |
|-------|--------|
| **Event name** | `PAYMENT_SELECTED` |
| **Category** | `payment` |
| **Fires when** | The user selects or changes a payment method in the Payment Method modal or inline payment form. |
| **Page(s)** | Checkout |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `type` | `string` | Yes | Card network or method: `'visa'`, `'mastercard'`, `'amex'`, `'discover'`, `'applePay'`, `'paypal'`, `'affirm'`, `'giftCard'` |
| `lastFour` | `string` | Conditional | Last 4 digits when `type` is a card network |
| `isDefault` | `boolean` | Yes | Whether this was the default/pre-selected method |
| `isKeyRewards` | `boolean` | Yes | Whether this card is linked to Key Rewards |

**Example payload:**
```json
{
  "type": "visa",
  "lastFour": "4521",
  "isDefault": true,
  "isKeyRewards": true
}
```

**Notes:**
- Guest checkout fires this event when the user completes the inline payment form fields. The `lastFour` is derived from the entered card number.
- Gift card payments fire with `type: 'giftCard'` and no `lastFour`.

---

### 6. PROMO_APPLIED

| Field | Detail |
|-------|--------|
| **Event name** | `PROMO_APPLIED` |
| **Category** | `promo` |
| **Fires when** | A valid promo code is submitted and accepted. Does not fire for invalid or expired codes. |
| **Page(s)** | Cart, Checkout |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `code` | `string` | Yes | The promo code entered (uppercase) |
| `type` | `string` | Yes | Discount type: `'percent'`, `'dollar'`, or `'freeShipping'` |
| `value` | `number` | Yes | Discount value (20 for 20%, 50 for $50, 0 for free shipping) |
| `cartTotalBefore` | `number` | Yes | Cart subtotal before promo applied |
| `discountAmount` | `number` | Yes | Calculated discount in dollars |

**Example payload:**
```json
{
  "code": "SAVE20",
  "type": "percent",
  "value": 20,
  "cartTotalBefore": 4892.00,
  "discountAmount": 978.40
}
```

**Notes:**
- Only one promo code can be active at a time. Applying a new code while one is active fires `PROMO_REMOVED` for the old code, then `PROMO_APPLIED` for the new one.
- The promo code dictionary is defined in `src/data/promoCodes.js`.

---

### 7. PROMO_REMOVED

| Field | Detail |
|-------|--------|
| **Event name** | `PROMO_REMOVED` |
| **Category** | `promo` |
| **Fires when** | An active promo code is cleared by the user or replaced by a new code. |
| **Page(s)** | Cart, Checkout |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `code` | `string` | Yes | The promo code that was removed |
| `reason` | `string` | Yes | `'user'` (manual removal) or `'replaced'` (new code applied) |

**Example payload:**
```json
{
  "code": "SAVE20",
  "reason": "user"
}
```

**Notes:**
- This event always fires before a replacement `PROMO_APPLIED` when codes are swapped.

---

### 8. ORDER_PLACED

| Field | Detail |
|-------|--------|
| **Event name** | `ORDER_PLACED` |
| **Category** | `success` |
| **Fires when** | The Place Order button is clicked and the simulated order is successfully created. This is the primary conversion event. |
| **Page(s)** | Checkout |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `orderNumber` | `string` | Yes | Generated order number (format: `'WSI-XXXXXXXX'`) |
| `itemCount` | `number` | Yes | Total unique line items |
| `totalQuantity` | `number` | Yes | Sum of all item quantities |
| `subtotal` | `number` | Yes | Cart subtotal before tax/shipping |
| `shipping` | `number` | Yes | Shipping cost |
| `tax` | `number` | Yes | Calculated tax |
| `orderTotal` | `number` | Yes | Final order total |
| `promoCode` | `string \| null` | Yes | Active promo code or `null` |
| `promoDiscount` | `number` | Yes | Promo discount amount (0 if none) |
| `paymentType` | `string` | Yes | Primary payment method used |
| `isGuest` | `boolean` | Yes | Whether this was a guest checkout |
| `hasGiftItems` | `boolean` | Yes | Whether any items have gift wrap/message |
| `hasPersonalization` | `boolean` | Yes | Whether any items are personalized |
| `hasProtectionPlan` | `boolean` | Yes | Whether any protection plans are included |
| `deliveryTypes` | `string[]` | Yes | Distinct delivery types in the order |
| `brandId` | `string` | Yes | Active brand at time of order |

**Example payload:**
```json
{
  "orderNumber": "WSI-48291037",
  "itemCount": 5,
  "totalQuantity": 7,
  "subtotal": 4892.00,
  "shipping": 0.00,
  "tax": 439.73,
  "orderTotal": 5331.73,
  "promoCode": "SAVE20",
  "promoDiscount": 978.40,
  "paymentType": "visa",
  "isGuest": false,
  "hasGiftItems": true,
  "hasPersonalization": false,
  "hasProtectionPlan": true,
  "deliveryTypes": ["whiteGlove", "standard"],
  "brandId": "pottery-barn"
}
```

**Notes:**
- This is the single most important event for conversion measurement. Every field should be validated during QA.
- The order number is generated client-side for simulation purposes. Production order numbers come from the OMS.
- `deliveryTypes` can include: `'standard'`, `'whiteGlove'`, `'doorstep'`, `'bopis'`, `'perishable'`, `'giftCard'`.

---

### 9. LOYALTY_ENROLLED

| Field | Detail |
|-------|--------|
| **Event name** | `LOYALTY_ENROLLED` |
| **Category** | `success` |
| **Fires when** | The user enrolls in Key Rewards during the checkout flow or on the confirmation page. |
| **Page(s)** | Checkout, Confirmation |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `tier` | `string` | Yes | Enrollment tier: `'silver'`, `'gold'`, or `'platinum'` |
| `enrollmentSource` | `string` | Yes | `'checkout'` or `'confirmation'` |

**Example payload:**
```json
{
  "tier": "silver",
  "enrollmentSource": "checkout"
}
```

**Notes:**
- This event does not fire for users who are already Key Rewards members. It only fires on new enrollments.
- The tier is determined by the user's account type and cumulative spend, as defined in `src/data/rewardsAccounts.js`.

---

### 10. PROTECTION_PLAN_ADDED

| Field | Detail |
|-------|--------|
| **Event name** | `PROTECTION_PLAN_ADDED` |
| **Category** | `cart` |
| **Fires when** | The user checks the Allstate Protection Plan checkbox on an eligible cart item. |
| **Page(s)** | Cart |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `sku` | `string` | Yes | SKU of the item the plan is attached to |
| `itemName` | `string` | Yes | Display name of the covered item |
| `planPrice` | `number` | Yes | Protection plan price in dollars |
| `itemPrice` | `number` | Yes | Effective unit price of the covered item |
| `itemCategory` | `string` | Yes | Item type category (e.g., `'sofa'`, `'lamp'`, `'standMixer'`) |

**Example payload:**
```json
{
  "sku": "PB-1010004",
  "itemName": "Big Sur Sofa",
  "planPrice": 132,
  "itemPrice": 1199.00,
  "itemCategory": "sofa"
}
```

**Notes:**
- Plan price is approximately 11% of the item's effective unit price, rounded to the nearest dollar. See `BUSINESS-RULES.md` for the full pricing formula.
- Eligible categories: furniture (sofa, dining table, bed frame, dresser, accent chair, bookcase), lighting (lamp, chandelier), rugs, and WS electrics (stand mixer, blender, espresso machine, food processor).

---

### 11. PROTECTION_PLAN_REMOVED

| Field | Detail |
|-------|--------|
| **Event name** | `PROTECTION_PLAN_REMOVED` |
| **Category** | `cart` |
| **Fires when** | The user unchecks the Allstate Protection Plan checkbox on a cart item. |
| **Page(s)** | Cart |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `sku` | `string` | Yes | SKU of the item whose plan was removed |
| `planPrice` | `number` | Yes | Price of the removed plan |

**Example payload:**
```json
{
  "sku": "PB-1010004",
  "planPrice": 132
}
```

**Notes:**
- If the item itself is removed from the cart, only `REMOVE_FROM_CART` fires. A separate `PROTECTION_PLAN_REMOVED` does not fire in that case.

---

### 12. DELIVERY_METHOD_CHANGED

| Field | Detail |
|-------|--------|
| **Event name** | `DELIVERY_METHOD_CHANGED` |
| **Category** | `cart` |
| **Fires when** | The user toggles between White Glove and Doorstep delivery for a furniture item. |
| **Page(s)** | Cart |

**Payload schema:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `sku` | `string` | Yes | Product SKU |
| `itemName` | `string` | Yes | Product display name |
| `from` | `string` | Yes | Previous delivery method: `'whiteGlove'` or `'doorstep'` |
| `to` | `string` | Yes | New delivery method: `'whiteGlove'` or `'doorstep'` |
| `priceDelta` | `number` | Yes | Shipping cost difference in dollars (positive = more expensive) |

**Example payload:**
```json
{
  "sku": "PB-1010004",
  "itemName": "Big Sur Sofa",
  "from": "whiteGlove",
  "to": "doorstep",
  "priceDelta": -149.00
}
```

**Notes:**
- Only fires for items eligible for both White Glove and Doorstep delivery. Standard shipping items do not trigger this event.
- The `priceDelta` is calculated from the shipping rate tables in `src/data/shippingRates.js`.

---

## digitalData Object Schema

The `window.digitalData` object is the persistent data layer, modeled after the structure
captured from production WSI cart and checkout pages via SPARC DataLayerRecorder. Field
names, nesting, and data types match production.

### Top-Level Structure

```
window.digitalData
|-- page                    Page-level metadata
|-- x_cart / cart           Cart contents (key varies by page)
|-- x_state                 Market and locale
|-- x_user                  Authentication and loyalty
+-- x_promo                 Active promotion
```

### page

| Field | Type | Description |
|-------|------|-------------|
| `page.pageName` | `string` | Current page identifier: `'cart'`, `'checkout'`, `'orderConfirmation'` |
| `page.pageCategory` | `string` | Page category: `'shopping'`, `'checkout'`, `'post-purchase'` |
| `page.attributes.architecture` | `string` | Always `'react-spa'` |
| `page.attributes.technology` | `string` | Always `'vite'` |
| `page.attributes.checkoutType` | `string` | `'regular'` or `'furniture'` |
| `page.attributes.mobile` | `boolean` | `true` when Device Preview is active at mobile viewport |
| `page.attributes.pwa` | `boolean` | Always `false` (environment is not a PWA) |

### x_cart / cart

On the cart page, cart data is under `x_cart`. On the checkout page, it moves to `cart`.
This matches a production quirk where cart and checkout use different data layer keys.

| Field | Type | Description |
|-------|------|-------------|
| `itemCount` | `number` | Number of unique line items |
| `cartTotal` | `number` | Subtotal before tax and shipping |
| `items` | `array` | Array of item objects (schema below) |

**Item object within `items`:**

| Field | Type | Description |
|-------|------|-------------|
| `sku` | `string` | Product SKU |
| `name` | `string` | Display name |
| `quantity` | `number` | Item quantity |
| `unitPrice` | `number` | Regular unit price |
| `salePrice` | `number \| null` | Sale price if on sale, otherwise `null` |
| `effectivePrice` | `number` | Price used for calculations (sale or regular) |
| `whiteGlove` | `boolean` | Whether item uses White Glove delivery |
| `personalized` | `boolean` | Whether item has personalization |
| `giftWrap` | `boolean` | Whether gift wrap is applied |
| `protectionPlan` | `boolean` | Whether Allstate plan is attached |
| `protectionPlanPrice` | `number \| null` | Plan price if attached, otherwise `null` |
| `deliveryType` | `string` | Delivery type key |
| `brandId` | `string` | Brand the item belongs to |
| `itemTypeId` | `string` | Category identifier (e.g., `'sofa'`, `'lamp'`) |

### x_state

| Field | Type | Description |
|-------|------|-------------|
| `x_state.market` | `string` | Always `'US'` |
| `x_state.countryCode` | `string` | Always `'US'` |
| `x_state.currencyCode` | `string` | Always `'USD'` |

### x_user

| Field | Type | Description |
|-------|------|-------------|
| `x_user.authenticationStatus` | `string` | `'anonymous'`, `'guest'`, or `'authenticated'` |
| `x_user.loyaltyTier` | `string \| null` | Key Rewards tier: `'silver'`, `'gold'`, `'platinum'`, or `null` |
| `x_user.designTradeMemberTier` | `string \| null` | Design Trade tier or `null` |
| `x_user.paymentType` | `string \| null` | Selected payment method type or `null` |
| `x_user.isAssociate` | `boolean` | Whether user is a WSI associate (employee) |
| `x_user.isB2B` | `boolean` | Whether user is a B2B account |

### x_promo

| Field | Type | Description |
|-------|------|-------------|
| `x_promo.code` | `string \| null` | Active promo code or `null` |
| `x_promo.type` | `string \| null` | `'percent'`, `'dollar'`, `'freeShipping'`, or `null` |
| `x_promo.value` | `number \| null` | Discount value or `null` |
| `x_promo.discountAmount` | `number \| null` | Calculated discount in dollars or `null` |

---

## Event Sequencing

### Complete Checkout Flow (Expected Order)

The following sequence represents a standard checkout with all optional interactions:

```
1. PAGE_VIEW                    (page: 'cart')
2. ADD_TO_CART                  (scenario or preset loaded)
3. PROTECTION_PLAN_ADDED        (optional, per eligible item)
4. DELIVERY_METHOD_CHANGED      (optional, per furniture item)
5. PROMO_APPLIED                (optional)
6. REMOVE_FROM_CART             (optional, per removed item)
7. PAGE_VIEW                    (page: 'checkout')
8. CHECKOUT_STARTED             (once per checkout entry)
9. PAYMENT_SELECTED             (once, or again on change)
10. ORDER_PLACED                (conversion event)
11. PAGE_VIEW                   (page: 'confirmation')
12. LOYALTY_ENROLLED            (optional, on confirmation page)
```

### Events That Must NOT Fire on Certain Pages

| Event | Must NOT fire on |
|-------|-----------------|
| `ORDER_PLACED` | Cart, Confirmation |
| `CHECKOUT_STARTED` | Cart, Confirmation |
| `PAYMENT_SELECTED` | Cart, Confirmation |
| `PROTECTION_PLAN_ADDED` | Checkout, Confirmation |
| `DELIVERY_METHOD_CHANGED` | Checkout, Confirmation |
| `ADD_TO_CART` | Checkout, Confirmation |

---

## See Also

- [GLOSSARY.md](../reference/GLOSSARY.md) — Term definitions for checkout, analytics, and business concepts referenced above
- [BUSINESS-RULES.md](../reference/BUSINESS-RULES.md) — Pricing formulas, eligibility rules, and policy details behind the event payloads
