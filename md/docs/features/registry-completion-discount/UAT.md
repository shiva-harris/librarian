# Registry Completion Discount — UAT Test Plan

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.7

Post-event 15% discount on unfulfilled registry items. Registrant signs in, event has
passed, and remaining items get a system-applied promo (`_REGCOMP15`). Eligibility gated
by brand, event window, minimum gift-giver spend ($100), and registry age (30 days).

**Components:** `CartPage.jsx` (banner), `CartOrderSummary.jsx` (discount line), `CartItemRow.jsx` (per-item badge)
**Data:** `roomPresets.js` (REGISTRY_PERSONAS, isCompletionEligible), `pricing.js` (calculateItemPrice)
**Settings:** `registryCompletion` (`off` / `eligible` / `expired`)

---

## Prerequisites

All tests assume:
- Signed-in persona with a registry (use any REGISTRY_PERSONA from roomPresets.js)
- Cart loaded with registry items (use Quick Start → "Wedding Registry" or "Baby Shower" preset)
- Brand: Pottery Barn (unless noted)
- Styling mode: Patina (unless noted)

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('registryCompletion', 'eligible')
window.__PATINA.setSetting('registryDisplay', 'badge')
window.__PATINA.goTo('cart')
```

---

## 1. Discount Activation

### TC-1.1: Eligible state shows discount banner (Patina mode)
1. Set `registryCompletion` to `eligible`
2. Load a registry preset (Wedding Registry)
3. Navigate to cart page

**Expected:** Warm banner at top of cart: "Your 15% completion discount is applied to N remaining items" with expiration date. Each eligible item shows discount badge.

### TC-1.2: Eligible state in Today mode — no cart banner
1. Set `stylingMode` to `currentDesign`
2. Set `registryCompletion` to `eligible`
3. Navigate to cart page

**Expected:** No completion discount banner on the cart page (production parity). Discount only visible in Order Summary.

### TC-1.3: Off state shows no discount
1. Set `registryCompletion` to `off`
2. Load a registry preset
3. Navigate to cart page

**Expected:** No completion discount banner. No per-item discount badges. Order Summary shows full prices.

### TC-1.4: Expired state shows expiration notice
1. Set `registryCompletion` to `expired`
2. Load a registry preset
3. Navigate to cart page

**Expected:** Banner indicates discount window has expired. No discounts applied to items.

---

## 2. Pricing

### TC-2.1: 15% discount applied to eligible items
1. Set `registryCompletion` to `eligible`
2. Load registry preset with known prices
3. Check per-item prices and Order Summary

**Expected:** Each unfulfilled registry item shows original price struck through and 15% discounted price. Order Summary "Registry Completion Discount" line shows total savings.

### TC-2.2: Discount does not stack with sale pricing
1. Set `registryCompletion` to `eligible`
2. Set `saleMode` to `true`
3. Load registry preset containing items that are on sale

**Expected:** Items already at sale/clearance price keep sale price (lowest precedence rule). Completion discount only applies to full-price registry items.

### TC-2.3: Discount reflects in checkout Order Summary
1. Set `registryCompletion` to `eligible`
2. Load registry preset, proceed to checkout

**Expected:** Checkout Order Summary shows "Registry Completion Discount" line with the aggregate discount amount. Estimated total reflects the reduced prices.

---

## 3. Eligibility Rules

### TC-3.1: Non-registry brands excluded
1. Set `registryCompletion` to `eligible`
2. Switch brand to Mark and Graham (MG)

**Expected:** No completion discount applied. MG is not a registry brand.

### TC-3.2: Registry brands eligible
1. Set `registryCompletion` to `eligible`
2. Test with PB, PBK, PBT, WS, WE in sequence

**Expected:** Completion discount banner and per-item discounts appear for all 5 registry brands.

### TC-3.3: Guest checkout — no discount
1. Set `registryCompletion` to `eligible`
2. Ensure user is in guest checkout mode (not signed in)

**Expected:** No completion discount applied. Registrant must be signed in.

---

## 4. Guardrails (Anti-Fraud)

### TC-4.1: Minimum gift-giver spend enforced
1. Set `registryCompletion` to `eligible`
2. Load a persona with `giftsPurchased` < $100

**Expected:** Discount not activated. Banner explains minimum spend requirement not met.

### TC-4.2: Minimum registry age enforced
1. Set `registryCompletion` to `eligible`
2. Load a persona with `registryCreatedDate` less than 30 days ago

**Expected:** Discount not activated. Registry must be at least 30 days old.

---

## 5. Eligibility Window

### TC-5.1: PBK early access — 60 days before event
1. Switch brand to PBK
2. Set `registryCompletion` to `eligible`
3. Load a persona whose event is 45 days in the future

**Expected:** Discount is active (PBK allows 60-day pre-event window).

### TC-5.2: Non-PBK brands — no pre-event discount
1. Switch brand to PB
2. Set `registryCompletion` to `eligible`
3. Load a persona whose event is 45 days in the future

**Expected:** Discount not active. Non-PBK brands only qualify after the event date.

### TC-5.3: Post-event within 180-day window
1. Set `registryCompletion` to `eligible`
2. Load a persona whose event was 90 days ago

**Expected:** Discount is active. Within the 180-day post-event window.

---

## 6. Cross-Feature Interaction

### TC-6.1: Works with registry display modes
1. Set `registryCompletion` to `eligible`
2. Cycle `registryDisplay` through `badge`, `grouped`, `card`

**Expected:** Completion discount banner and per-item discounts render correctly in all three registry display modes.

### TC-6.2: Works with promo codes
1. Set `registryCompletion` to `eligible`
2. Apply a valid promo code (e.g., `SAVE20`)

**Expected:** Both discounts apply — promo code discount stacks with completion discount (promo applies to the already-discounted price).

### TC-6.3: Analytics attribution
1. Set `registryCompletion` to `eligible`
2. Open Analytics Panel

**Expected:** `digitalData.cart.promos` includes `_REGCOMP15` system-applied promo. Discount amount tracked in `completionDiscount` field.

---

## 7. Dark Mode

### TC-7.1: Banner renders in dark mode
1. Set `registryCompletion` to `eligible`
2. Toggle dark mode (Ctrl+Shift+M)

**Expected:** Completion discount banner uses dark palette — warm background on `#242120`, light text `#f5f0eb`. Per-item discount badges adapt to dark surfaces.

---

## 8. Mobile

### TC-8.1: Banner renders on 375px viewport
1. Set `registryCompletion` to `eligible`
2. Enable Device Preview → Mobile

**Expected:** Banner stacks vertically, full-width. Expiration date wraps cleanly. No horizontal overflow.

---

*Generated from REQUIREMENTS.md. 22 test cases covering activation, pricing, eligibility, guardrails, windows, cross-feature, dark mode, and mobile.*
