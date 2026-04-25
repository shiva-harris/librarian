# Analytics Measurement Surface

> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.3.1

What Patina makes measurable. This document maps the checkout funnel as Patina
models it, the data points available at each step, the feature flags that could serve
as test variables, and the event coverage matrix. Your analytics team owns the
measurement strategy — this is the surface area they have to work with.

---

## Table of Contents

1. [Checkout Funnel Definition](#checkout-funnel-definition)
2. [Available Data Points per Step](#available-data-points-per-step)
3. [Feature Flag Surface Area](#feature-flag-surface-area)
4. [Data Quality Checklist](#data-quality-checklist)
5. [Event Coverage Matrix](#event-coverage-matrix)

---

## 1. Checkout Funnel Definition

### Standard Checkout Funnel

The primary checkout flow has five stages. Each stage represents a distinct page
or modal transition where drop-off is measurable.

```
Cart  ──>  Sign-in Gate  ──>  Checkout  ──>  Place Order  ──>  Confirmation
 (1)          (2)              (3)            (4)               (5)
```

| Stage | Page/Component | Entry Event | Exit Signals |
|-------|---------------|-------------|-------------|
| 1. Cart | `CartPage.jsx` | `PAGE_VIEW (cart)` | Proceed to Checkout button click |
| 2. Sign-in Gate | `CheckoutSignInGate.jsx` | Modal display | Guest selected, or sign-in completed |
| 3. Checkout | `CheckoutPage.jsx` | `CHECKOUT_STARTED` | Place Order button click |
| 4. Place Order | Inline (checkout page) | `ORDER_PLACED` | Order confirmation redirect |
| 5. Confirmation | `ConfirmationPage.jsx` | `PAGE_VIEW (confirmation)` | Session end or cross-sell click |

### Furniture Checkout Variant

The furniture checkout uses a confidence-first layout that eliminates the sign-in
gate and leads with delivery scheduling.

```
Cart  ──>  Furniture Checkout (confidence-first)  ──>  Place Order  ──>  Confirmation
 (1)                    (2)                              (3)               (4)
```

| Stage | Page/Component | Entry Event | Exit Signals |
|-------|---------------|-------------|-------------|
| 1. Cart | `CartPage.jsx` | `PAGE_VIEW (cart)` | Proceed to Checkout |
| 2. Furniture Checkout | `FurnitureCheckoutPage.jsx` | `CHECKOUT_STARTED (furniture)` | Place Order |
| 3. Place Order | Inline | `ORDER_PLACED` | Confirmation redirect |
| 4. Confirmation | `FurnitureConfirmationPage.jsx` | `PAGE_VIEW (furnitureConfirmation)` | Session end |

### Drop-off Points

Measure abandonment at each transition. The following are the highest-value
drop-off points ranked by typical revenue impact:

| Rank | Drop-off Point | Why It Matters |
|------|---------------|----------------|
| 1 | Cart to Sign-in Gate | Largest absolute drop-off. Users with intent are lost before entering checkout. |
| 2 | Sign-in Gate resolution | Friction of account creation or password retrieval causes abandonment. Guest checkout availability is the primary mitigation. |
| 3 | Checkout to Place Order | Form fatigue, unexpected shipping costs, or payment issues. |
| 4 | Cart item removal | Items removed without replacement signal price sensitivity or browsing behavior misclassified as purchase intent. |
| 5 | Delivery method downgrade | White Glove to Doorstep toggles indicate shipping cost sensitivity. |

---

## 2. Available Data Points per Step

### Metrics the Environment Can Surface

| Step | Primary KPI | Definition | Target | Secondary KPIs |
|------|------------|------------|--------|----------------|
| **Cart** | Cart-to-checkout rate | Sessions that proceed from cart to checkout / total cart sessions | Industry: 45-55% | Avg items per cart, avg cart value, save-for-later rate, promo usage rate, protection plan attach rate |
| **Sign-in Gate** | Gate pass-through rate | Users who complete sign-in or select guest / users who see gate | >85% | Guest vs signed-in split, social sign-in adoption rate (by provider), time-to-resolve |
| **Checkout** | Form completion rate | Users who fill all required fields / users who enter checkout | >70% | Address book usage rate, auto-fill rate, validation error rate, field-level drop-off |
| **Payment** | Payment success rate | Successful payment authorizations / total attempts | >95% | Declined rate, financing adoption (Affirm), split payment usage, Key Rewards card usage |
| **Confirmation** | Order completion rate | Orders placed / checkout entries | >60% | Cross-sell click rate, account creation rate (guest-to-registered), Key Rewards enrollment rate |

### Cart-Level Metrics

These metrics are measured across the cart page, independent of checkout progression:

| Metric | Definition | Calculation |
|--------|-----------|-------------|
| Avg items per cart | Mean unique line items across all active carts | `SUM(itemCount) / COUNT(sessions)` |
| Avg cart value | Mean cart subtotal | `SUM(cartTotal) / COUNT(sessions)` |
| Save-for-later rate | Items moved to Saved / total items in cart | `REMOVE_FROM_CART (moveToSaved) / total items` |
| Promo usage rate | Carts with active promo / total carts | `sessions with PROMO_APPLIED / total sessions` |
| Protection plan attach rate | Plans added / eligible items displayed | `PROTECTION_PLAN_ADDED / eligible items shown` |
| Delivery upgrade rate | Items on White Glove / items eligible for White Glove | `whiteGlove items / eligible items` |
| Gift wrap rate | Items with gift wrap / total items | `items with giftWrap=true / total items` |
| Personalization rate | Personalized items / personalizable items | `items with personalized=true / eligible items` |

### Revenue Attribution Metrics

| Metric | Definition |
|--------|-----------|
| Revenue per session | `ORDER_PLACED.orderTotal / total sessions` |
| Promo discount rate | `promoDiscount / subtotal` across promo-applied orders |
| Protection plan revenue | `SUM(protectionPlanPrice)` across all orders |
| Avg order value | `SUM(orderTotal) / COUNT(orders)` |
| Shipping revenue | `SUM(shipping)` across orders with non-zero shipping |

---

## 3. Feature Flag Surface Area

### Patina's Three Modes as Potential Test Variants

Patina ships with three styling modes that represent distinct design philosophies
for checkout. If your team wanted to test visual treatment impact, these are the
variants available out of the box.

| Mode | Description | Test Hypothesis |
|------|------------|----------------|
| **Today** | Flat, utilitarian layout matching existing production styles. No shadows, no rounded corners, minimal visual hierarchy. | Baseline (control). Represents current user experience. |
| **Patina** | Warm, polished, spacious. Flat edges with refined typography, generous whitespace, and elevated brand presence. | Hypothesis: elevated brand experience increases AOV and reduces checkout friction for high-value orders. |

### Metrics to Compare Across Variants

| Metric | Why It Matters for Mode Comparison |
|--------|-----------------------------------|
| **Conversion rate** | Primary success metric. Cart-to-order completion rate by mode. |
| **Time-to-complete** | Faster is generally better, but rushed completions may indicate fewer upsell interactions. Measure from `CHECKOUT_STARTED` to `ORDER_PLACED`. |
| **Error rate** | Form validation errors per session. Higher error rates suggest confusing form layouts. |
| **Cart abandonment rate** | Sessions with cart items that never reach checkout. |
| **AOV (average order value)** | Whether visual treatment influences item selection or upsell acceptance. |
| **Protection plan attach rate** | Whether design treatment affects add-on conversion. |
| **Promo code usage** | Whether design treatment affects perceived need for discounts. |

### Control Panel Settings as Potential Feature Flags

Patina's 35 Control Panel settings each isolate a specific UX variable. Any of
these could serve as feature flag proxies if the analytics team wanted to measure
their impact.

| Setting | Feature Being Tested | Metrics to Watch |
|---------|---------------------|-----------------|
| `holidayMode` | Urgency messaging and delivery cutoff banners | Conversion rate, time-to-complete, cart abandonment |
| `saleMode` | Promotional sale banners across cart and checkout | Promo usage rate, AOV, discount rate |
| `donationWidget` | Charity donation prompt at various placements | Donation opt-in rate, impact on conversion rate |
| `registryDisplay` | Gift registry badge/group/card treatment | Gift item identification rate, multi-ship usage |
| `cartSortOrder` | Item ordering (added vs delivery type) | Time-on-cart, item removal rate |
| `savedForLaterDisplay` | Saved items layout (rows vs cards) | Save-for-later rate, return-to-cart rate |
| `promoViz` | Inline promo eligibility messages per item | Promo application rate, perceived value |

### Example: What Holiday Mode Exposes

When `holidayMode` is toggled, the following data changes are observable in the
`digitalData` layer:

| What changes | Where in `digitalData` |
|-------------|----------------------|
| Urgency banners render on cart and checkout | `page.attributes.holidayMode: true` |
| Delivery cutoff messaging appears per item | `cart.items[].deliveryCutoff` populated |
| Delivery upgrade interactions change | `DELIVERY_METHOD_CHANGED` events fire with `detail.trigger: 'holiday_urgency'` |
| Checkout start timing shifts | `CHECKOUT_STARTED` timestamp relative to session start |

The analytics team decides how to use this data — segmentation, test design,
duration, and success criteria are their call.

---

## 4. Data Quality Checklist

These are the data layer integrity checks Patina applies to its simulated
`digitalData` object. They may be useful as a starting point for production
validation — your team would know best how to adapt them.

### Field-Level Validation

| # | Check | Expected State | Page(s) | Severity |
|---|-------|---------------|---------|----------|
| 1 | `page.pageName` is non-null and matches current page | `'cart'`, `'checkout'`, `'orderConfirmation'` | All | Critical |
| 2 | `page.pageCategory` is non-null | `'shopping'`, `'checkout'`, `'post-purchase'` | All | Critical |
| 3 | `x_cart.itemCount` matches visible cart items | Integer, matches UI count | Cart | Critical |
| 4 | `x_cart.items` array length equals `itemCount` | Array length === `itemCount` | Cart | Critical |
| 5 | `cart.items` (checkout) mirrors `x_cart.items` from cart page | Same items, same field structure | Checkout | Critical |
| 6 | `x_user.authenticationStatus` reflects sign-in state | `'anonymous'` before sign-in, `'authenticated'` or `'guest'` after | All | Critical |
| 7 | `x_promo` clears completely when promo removed | All fields set to `null`, not empty string | Cart, Checkout | High |
| 8 | `x_promo.discountAmount` is recalculated on cart change | Matches visible discount in Order Summary | Cart, Checkout | High |
| 9 | Item-level `protectionPlan` boolean matches checkbox state | `true` when checked, `false` when unchecked | Cart | High |
| 10 | Item-level `deliveryType` updates on toggle | Matches the displayed delivery method | Cart | High |
| 11 | `x_user.loyaltyTier` is populated for signed-in Key Rewards members | Correct tier from account data | Checkout | Medium |
| 12 | `x_user.paymentType` updates after `PAYMENT_SELECTED` | Matches selected payment method | Checkout | Medium |
| 13 | `x_state` fields are always populated | `market: 'US'`, `countryCode: 'US'`, `currencyCode: 'USD'` | All | Low |
| 14 | `page.attributes.mobile` reflects Device Preview state | `true` in mobile preview, `false` otherwise | All | Low |

### Page Name Convention

All `page.pageName` values must follow this convention. Tealium rules depend on
exact string matches.

| Page | `pageName` Value | `pageCategory` Value |
|------|-----------------|---------------------|
| Cart (empty) | `'cart'` | `'shopping'` |
| Cart (with items) | `'cart'` | `'shopping'` |
| Checkout | `'checkout'` | `'checkout'` |
| Order Confirmation | `'orderConfirmation'` | `'post-purchase'` |
| Furniture Checkout | `'furnitureCheckout'` | `'checkout'` |
| Furniture Confirmation | `'furnitureConfirmation'` | `'post-purchase'` |
| Master Card List | `'masterCardList'` | `'dev-tools'` |

### Cross-Page Consistency Rules

| Rule | Validation |
|------|-----------|
| Cart count consistency | `x_cart.itemCount` on cart page must equal `cart.itemCount` on checkout page if no items were added/removed between navigations |
| Authentication persistence | `x_user.authenticationStatus` must not revert to `'anonymous'` after sign-in unless the session is reset |
| Promo persistence | `x_promo.code` on checkout must match the code applied on cart, unless explicitly removed |
| Price consistency | `x_cart.items[n].effectivePrice` must match the displayed price for each item |

---

## 5. Event Coverage Matrix

### Events by Page

This matrix shows which events can legitimately fire on each page. Use it to
validate that events are scoped correctly and that no event fires where it should
not.

| Event | Cart | Sign-in Gate | Checkout | Confirmation |
|-------|:----:|:------------:|:--------:|:------------:|
| `PAGE_VIEW` | Yes | -- | Yes | Yes |
| `ADD_TO_CART` | Yes | -- | -- | -- |
| `REMOVE_FROM_CART` | Yes | -- | Yes | -- |
| `CHECKOUT_STARTED` | -- | -- | Yes | -- |
| `PAYMENT_SELECTED` | -- | -- | Yes | -- |
| `PROMO_APPLIED` | Yes | -- | Yes | -- |
| `PROMO_REMOVED` | Yes | -- | Yes | -- |
| `ORDER_PLACED` | -- | -- | Yes | -- |
| `LOYALTY_ENROLLED` | -- | -- | Yes | Yes |
| `PROTECTION_PLAN_ADDED` | Yes | -- | -- | -- |
| `PROTECTION_PLAN_REMOVED` | Yes | -- | -- | -- |
| `DELIVERY_METHOD_CHANGED` | Yes | -- | -- | -- |

Legend: **Yes** = event can fire on this page. **--** = event must not fire on this page.

### Expected Event Sequence: Complete Checkout Flow

This is the canonical event sequence for a full checkout with all optional
interactions. Use it as the baseline for sequence validation.

| Step | User Action | Event(s) Fired | digitalData Changes |
|------|------------|----------------|-------------------|
| 1 | Session starts on cart page | `PAGE_VIEW` | `page.pageName` set to `'cart'` |
| 2 | Load a scenario | `ADD_TO_CART` | `x_cart` populated with items |
| 3 | Add protection plan to item | `PROTECTION_PLAN_ADDED` | `x_cart.items[n].protectionPlan` set to `true` |
| 4 | Toggle delivery to Doorstep | `DELIVERY_METHOD_CHANGED` | `x_cart.items[n].deliveryType` updated |
| 5 | Apply promo code | `PROMO_APPLIED` | `x_promo` populated |
| 6 | Remove an item | `REMOVE_FROM_CART` | `x_cart.items` array shortened, `itemCount` decremented |
| 7 | Click Proceed to Checkout | `PAGE_VIEW` | `page.pageName` changes to `'checkout'` |
| 8 | Complete sign-in gate (guest) | `CHECKOUT_STARTED` | `x_user.authenticationStatus` set to `'guest'` |
| 9 | Select payment method | `PAYMENT_SELECTED` | `x_user.paymentType` updated |
| 10 | Click Place Order | `ORDER_PLACED` | Order data snapshot captured |
| 11 | Redirect to confirmation | `PAGE_VIEW` | `page.pageName` changes to `'orderConfirmation'` |
| 12 | Enroll in Key Rewards | `LOYALTY_ENROLLED` | `x_user.loyaltyTier` set |

### Negative Test Cases

These scenarios should NOT produce the listed events. Use them to verify that
events are properly scoped.

| Scenario | Event That Must NOT Fire | Why |
|----------|------------------------|-----|
| User views empty cart | `ADD_TO_CART` | No items were added |
| User enters invalid promo code | `PROMO_APPLIED` | Only valid codes trigger the event |
| User navigates to checkout then back to cart | `ORDER_PLACED` | Order was not placed |
| Item removed from cart (has protection plan) | `PROTECTION_PLAN_REMOVED` | Only `REMOVE_FROM_CART` fires; plan removal is implicit |
| User refreshes the checkout page | `CHECKOUT_STARTED` (duplicate) | Event should fire only on initial entry, not on refresh |
| User changes quantity (not removes) | `REMOVE_FROM_CART` | Quantity changes update `digitalData` directly without events |
| User on confirmation page | `ADD_TO_CART`, `PROMO_APPLIED`, `PAYMENT_SELECTED` | Post-purchase page should not fire pre-purchase events |

### Event Frequency Expectations

| Event | Expected Frequency per Session |
|-------|-------------------------------|
| `PAGE_VIEW` | 2-4 (cart, checkout, confirmation, plus any back-navigation) |
| `ADD_TO_CART` | 1-2 (initial load, possibly a second scenario) |
| `REMOVE_FROM_CART` | 0-3 (optional, depends on user behavior) |
| `CHECKOUT_STARTED` | 1 (once per checkout entry; 2 if user goes back and re-enters) |
| `PAYMENT_SELECTED` | 1-2 (initial selection, possibly a change) |
| `PROMO_APPLIED` | 0-1 (at most one active promo) |
| `PROMO_REMOVED` | 0-1 (only if a promo was applied then removed) |
| `ORDER_PLACED` | 0-1 (at most one per session) |
| `LOYALTY_ENROLLED` | 0-1 (at most one per session) |
| `PROTECTION_PLAN_ADDED` | 0-N (once per eligible item toggled on) |
| `PROTECTION_PLAN_REMOVED` | 0-N (once per eligible item toggled off) |
| `DELIVERY_METHOD_CHANGED` | 0-N (once per delivery toggle) |

---

## See Also

- [BUSINESS-RULES.md](../reference/BUSINESS-RULES.md) — Business logic, pricing rules, and eligibility criteria behind the data points and feature flags above
