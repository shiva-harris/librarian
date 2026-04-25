# UAT Script: Promo Code System

> Created: 2026-03-29 | Feature key: PCS

**Feature:** Promo Code System
**Components:** `src/data/promoCodes.js`, `src/components/cart-page/CartOrderSummary.jsx`, `src/App.jsx` (handlers)
**Dev API:** N/A (interact via UI promo code input)

---

## Overview

The Promo Code System allows customers to enter discount codes on the cart and checkout pages. Six customer-facing codes are available: percentage off (SAVE10, SAVE20, WELCOME15), flat dollar off (TAKE25, VIP50), and free shipping (SHIP4FREE). Only one customer-entered promo code is allowed per order. The system also includes system-applied promos (invisible to customers) for Key Rewards free shipping, B2B trade discounts, registry completion, and associate pricing. Promo state is lifted to App.jsx so codes applied on cart carry through to checkout. Associates cannot stack promo codes with their employee discount.

---

## Test Cases

### Happy Path — Applying Codes

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-001 | Apply SAVE10 (10% off) | Cart has items | 1. Expand "Have a promo code?" section <br> 2. Type "SAVE10" <br> 3. Click Apply | "10% Off" label appears. Subtotal is reduced by 10%. Promo discount line shows in order summary |
| TC-PCS-002 | Apply SAVE20 (20% off) | Cart has items | 1. Type "SAVE20" <br> 2. Click Apply | "20% Off" applied. 20% discount on merchandise subtotal |
| TC-PCS-003 | Apply WELCOME15 (15% off) | Cart has items | 1. Type "WELCOME15" <br> 2. Click Apply | "15% Off -- Welcome!" label. 15% discount applied |
| TC-PCS-004 | Apply SHIP4FREE (free shipping) | Cart has items | 1. Type "SHIP4FREE" <br> 2. Click Apply | "Free Shipping" label applied. Shipping cost shows as $0 or "Free". No merchandise discount line (value = 0) |
| TC-PCS-005 | Apply TAKE25 ($25 off) | Cart has items, subtotal > $25 | 1. Type "TAKE25" <br> 2. Click Apply | "$25 Off" label. Flat $25 deducted from subtotal |
| TC-PCS-006 | Apply VIP50 ($50 off) | Cart has items, subtotal > $50 | 1. Type "VIP50" <br> 2. Click Apply | "$50 Off" label. Flat $50 deducted from subtotal |
| TC-PCS-007 | Codes are case-insensitive | Cart has items | 1. Type "save10" (lowercase) <br> 2. Click Apply | Code is accepted. Internally normalized to uppercase for lookup |
| TC-PCS-008 | Brief delay on apply | Cart has items | 1. Type a valid code <br> 2. Click Apply | ~400ms delay before the code is validated (simulates server round-trip) |

### Promo Discount Calculation

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-009 | Percentage discount math | SAVE20 applied, subtotal $500 | 1. Apply SAVE20 | Promo discount line shows -$100.00 (20% of $500). New subtotal after discount reflects this |
| TC-PCS-010 | Flat discount math | TAKE25 applied, subtotal $100 | 1. Apply TAKE25 | Promo discount line shows -$25.00 |
| TC-PCS-011 | Flat discount capped at subtotal | VIP50 applied, subtotal $30 | 1. Apply VIP50 | Discount is capped at $30 (cannot exceed subtotal). Uses `Math.min(appliedPromo.value, subtotal)` |
| TC-PCS-012 | Free shipping promo — no merchandise discount | SHIP4FREE applied | 1. Apply SHIP4FREE | No promo discount line in order summary (merchandise discount = $0). Shipping shows as free |
| TC-PCS-013 | Discount line styling | Percentage or flat promo applied | 1. Observe order summary | Promo discount line shown in sale-price styling (red text or equivalent DS token) with negative amount |

### Removing Promos

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-014 | Clear applied promo | Promo is applied | 1. Click X or "Remove" on the applied promo badge | Promo is cleared. Subtotal reverts to original. Input field is cleared. Error message is cleared |
| TC-PCS-015 | State resets after clear | Promo was applied then cleared | 1. Clear promo <br> 2. Observe | `appliedPromo = null`, `promoInput = ''`, `promoError = ''` |

### Error Handling

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-016 | Invalid code error | Cart has items | 1. Type "BADCODE" <br> 2. Click Apply | Error message: "Hmm, that code didn't work. Try SAVE10, SAVE20, or WELCOME15." Any previously applied promo is also cleared |
| TC-PCS-017 | Empty input ignored | Cart has items | 1. Leave input empty <br> 2. Click Apply | Nothing happens (early return on empty input) |
| TC-PCS-018 | Associate lockout | Signed in as associate | 1. Try to apply any promo code | Error message: "Promo codes cannot be combined with your associate discount." Code is not applied |

### Promo Code Persistence

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-019 | Promo persists cart to checkout | Promo applied on cart page | 1. Apply SAVE10 on cart <br> 2. Click "Proceed to Checkout" | Promo is still applied on checkout page. Same discount shown in checkout order summary |
| TC-PCS-020 | Promo input section auto-expands | Promo previously applied | 1. Navigate to cart with an existing appliedPromo | Promo input section is auto-expanded (not collapsed) since a promo is active |

### Exclusions Popover

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-021 | Exclusions link visible | Promo is applied | 1. Observe below applied promo | "*Exclusions apply. Learn more." link is visible |
| TC-PCS-022 | Exclusions popover opens | Promo is applied | 1. Click "Learn more" on exclusions | Popover opens listing excluded product categories |

### System-Applied Promos (Invisible)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-023 | CBCC free shipping auto-applied | Key Rewards Visa selected, Williams Sonoma brand | 1. `__PATINA.setBrand('williams-sonoma')` <br> 2. Select Key Rewards Visa as payment | Free standard shipping applied automatically. Not shown as a "promo code" in the UI |
| TC-PCS-024 | B2B trade discount auto-applied | Signed in as B2B account | 1. Sign in with B2B email | Trade discount (5-20% based on tier) applied automatically to eligible items |
| TC-PCS-025 | Associate discount auto-applied | Signed in as associate | 1. Sign in with associate email | 40% off most items, 20% off electronics, 20% off sale items — applied automatically |
| TC-PCS-026 | System promos not user-visible | System promo active | 1. Observe promo input section | System-applied promos (those starting with underscore) never appear in the promo code input or as removable badges |

### Styling Modes

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-027 | Current Design promo input | Current Design mode | 1. Expand promo section on cart | Flat input field, no rounded corners, standard border styling |
| TC-PCS-028 | Patina promo input | Patina mode | 1. Expand promo section | Warm styling, DS tokens applied to input and button. No rounded corners |
| TC-PCS-029 | Trendy promo input | Trendy mode | 1. Expand promo section | Rounded corners on input and apply button |
| TC-PCS-030 | Atelier skin promo label | Atelier skin with patinaCopy override | 1. Check promo section heading | Uses skin-specific label from `cart.promoCode` patinaCopy key if available |

### Dark Mode

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-031 | Dark mode promo input | Dark mode enabled | 1. Expand promo section in dark mode | Input field has dark background, light text, dark border. Apply button uses dark CTA color |
| TC-PCS-032 | Dark mode error message | Dark mode, invalid code entered | 1. Enter invalid code | Error message is readable against dark background |
| TC-PCS-033 | Dark mode discount line | Dark mode, promo applied | 1. Observe order summary | Promo discount line uses DS sale price token (readable in dark mode) |

### Mobile Layout

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-034 | Mobile promo input | Mobile viewport (375px) | 1. Expand promo section on mobile | Input field and Apply button fit within narrow viewport. No horizontal overflow |

### Edge Cases

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-035 | Apply code with extra whitespace | Cart has items | 1. Type " SAVE10 " (with spaces) <br> 2. Click Apply | Code is trimmed and accepted |
| TC-PCS-036 | Replace existing promo with new one | SAVE10 already applied | 1. Type "SAVE20" <br> 2. Click Apply | Previous promo is replaced. New discount takes effect |
| TC-PCS-037 | Promo on empty cart | Cart is empty | 1. Navigate to empty cart | Promo input section is not visible (order summary not rendered for empty carts) |
| TC-PCS-038 | Promo with donation-only cart | Cart has only a donation item | 1. Apply SAVE10 | Promo applies to merchandise subtotal (donation is excluded from subtotal). If merchandise = $0, discount = $0 |
| TC-PCS-039 | Analytics event on apply | `showAnalytics = true` | 1. Apply a valid code | PROMO_APPLIED analytics event fires with code, type, and value |
| TC-PCS-040 | Analytics event on remove | `showAnalytics = true` | 1. Remove applied promo | PROMO_REMOVED analytics event fires |

---

## Additional Test Cases -- Credit Card Promo Tile (REQ-PCS-008)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-041 | Promo tile renders below totals | Cart with items, order summary visible | 1. Observe order summary sidebar below totals. | Key Rewards Visa promo tile visible with credit card SVG art. |
| TC-PCS-042 | Card art uses brand color | PB brand | 1. Observe credit card SVG in promo tile. | Card art shows Key Rewards Visa in PB's brand color. |
| TC-PCS-043 | Dynamic earn rate display | Subtotal = $500 | 1. Observe promo tile earn rate. | Shows calculated earn amount (e.g., "Earn $X.XX in rewards") based on subtotal and tier. |
| TC-PCS-044 | Apply Now link | Promo tile visible | 1. Click "Apply Now" link. | ExternalLinkModal opens with card application destination. |
| TC-PCS-045 | Tile tier-aware messaging | Signed-in with rewards tier | 1. Sign in with a rewards-tier account. 2. Observe promo tile. | Personalized earn rate messaging reflects the user's rewards tier (Silver 2%, Gold/Visa 5%). |
| TC-PCS-046 | Card art for different brands | Switch to WS, then WE | 1. Observe card art for each brand. | Card SVG updates to show brand-specific color for each brand. |

---

## Additional Test Cases -- Inline Per-Item Promo Messaging (REQ-PCS-009)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-047 | promoViz enabled shows item discounts | `promoViz = true`, SAVE20 applied | 1. `__PATINA.setSetting('promoViz', true)`. 2. Apply SAVE20. 3. Observe cart items. | Eligible items show inline promo message with their calculated discount (e.g., "You save $40 with SAVE20"). |
| TC-PCS-048 | promoViz disabled hides messages | `promoViz = false` | 1. `__PATINA.setSetting('promoViz', false)`. 2. Observe cart items with promo applied. | No inline promo messaging on cart items. |
| TC-PCS-049 | Non-eligible items no promo message | `promoViz = true`, excluded category item | 1. Observe an excluded-category item with promoViz on. | No promo message on non-eligible items. |

---

## Additional Test Cases -- One Code Replaces Another (REQ-PCS-002)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-050 | Replace SAVE10 with SAVE20 | SAVE10 currently applied | 1. Type "SAVE20". 2. Click Apply. | SAVE10 is replaced by SAVE20. Only SAVE20 appears in order summary. Discount recalculates to 20%. |
| TC-PCS-051 | Replace percentage with flat | SAVE20 applied | 1. Type "TAKE25". 2. Click Apply. | SAVE20 replaced by TAKE25. Discount changes from percentage to flat $25. |
| TC-PCS-052 | Replace merchandise with free shipping | SAVE10 applied | 1. Type "SHIP4FREE". 2. Click Apply. | SAVE10 replaced. Merchandise discount removed. Shipping becomes free. |

---

## Additional Test Cases -- Promo State Management (REQ-PCS-007)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-PCS-053 | appliedPromo structure | Valid code applied | 1. Apply SAVE10. 2. Inspect state. | `appliedPromo` is `{ code: 'SAVE10', type: 'percent', value: 10, label: '10% Off' }`. |
| TC-PCS-054 | promoError on invalid code | Cart has items | 1. Type "BADCODE". 2. Click Apply. | `promoError` is set to error message. `appliedPromo` remains null (or previous code cleared). |
| TC-PCS-055 | promoInput is controlled | Typing in input | 1. Type characters in promo input. | `promoInput` state updates with each keystroke via `onPromoInputChange`. |

---

## Code Reference

| Code | Type | Value | Label |
|------|------|-------|-------|
| SAVE10 | percent | 10 | 10% Off |
| SAVE20 | percent | 20 | 20% Off |
| WELCOME15 | percent | 15 | 15% Off -- Welcome! |
| SHIP4FREE | freeShipping | 0 | Free Shipping |
| TAKE25 | flat | 25 | $25 Off |
| VIP50 | flat | 50 | $50 Off |
