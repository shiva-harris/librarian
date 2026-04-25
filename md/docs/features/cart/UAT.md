# UAT — Shopping Cart

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs cart`
> Last generated: 2026-04-04

**Summary:** 45 test cases (P1: 26, P2: 18, P3: 1, P4: 0)

---

## Quantity Stepper — Typed Input

### TC-CART-001 — Type a quantity — happy path

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)
- At least one item visible in cart

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity display field on the first cart item | Quantity input field receives focus |
| 2 | Type "5" into the field | Field displays "5" |
| 3 | Press Enter to commit the value | Quantity updates to 5 after Enter |

**Notes:** The qty field is a number input (type=number, role=spinbutton). Enter commits immediately; the field does not lose focus until the user clicks elsewhere.

---

### TC-CART-002 — Type quantity — blur to commit

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)
- At least two items visible in cart

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity field on the first item | Quantity field is focused |
| 2 | Type "3" | Field shows "3" |
| 3 | Click the item name to blur the field (simulate clicking away) | Quantity committed to 3 after focus leaves the field |

---

### TC-CART-003 — Escape key reverts typed value

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Note the current quantity on the first item (should be 1) | Quantity field is focused |
| 2 | Type "10" — a value different from the original | Field shows "10" (not yet committed) |
| 3 | Press Escape | Quantity reverts to original value (1), the typed "10" is discarded |

**Notes:** The field stores the pre-edit value on focus and restores it on Escape. This prevents accidental changes when users click into the field by mistake.

---

### TC-CART-004 — Invalid input (0) reverts on blur

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity field on the first item | Field is focused |
| 2 | Type "0" — an invalid quantity | Field shows "0" |
| 3 | Press Enter to attempt to commit "0" | Quantity reverts to 1 — zero is not a valid cart quantity |

**Notes:** Quantities below 1 are not allowed. The field clamps to 1 (or the original value if that was higher). Zero would silently empty the line item, which should use the remove flow instead.

---

### TC-CART-005 — Max 99 enforced by input field

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity field | Field is focused |
| 2 | Type "99" — exactly at max | Field accepts 99 |
| 3 | Press Enter to commit | Quantity commits to 99 — the maximum allowed |

**Notes:** The input has maxLength=2 and max=99. Values over 99 should be clamped to 99 on commit. The maxlength attr prevents typing more than 2 digits.

---

### TC-CART-006 — Focus selects existing value for easy overwrite

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity field (starting value is some integer) | Field is focused |
| 2 | Immediately type "7" — should replace the selected value | Field shows "7" — not "17" or "71". The click selected the existing text so typing replaces it.
    > *Note: Without select-on-focus, typing appends to the existing value (e.g., typing "7" with value "1" gives "17"). The onFocus handler calls e.target.select() to prevent this.* |
| 3 | Press Enter to commit | Quantity commits to 7 |

---

## Quantity Stepper — Keyboard Navigation

### TC-CART-007 — ArrowUp key increments quantity

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)
- First item starts at quantity 1

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity field to focus it | Field is focused |
| 2 | Press ArrowUp | Quantity increases from 1 to 2 |

**Notes:** Native browser behavior for type=number: ArrowUp increments by 1. We rely on this rather than adding a custom keydown handler.

---

### TC-CART-008 — ArrowDown key decrements quantity

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)
- First item is at quantity 2 or higher (increment it manually if needed)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity field on first item and set it to 2 via ArrowUp | Field is focused |
| 2 | Press ArrowUp once to bring quantity to 2 | Quantity is now 2 |
| 3 | Press ArrowDown | Quantity decreases from 2 to 1 |

---

### TC-CART-009 — ArrowDown at qty=1 triggers remove confirmation

**Priority:** P3
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)
- Target item is at quantity 1

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the quantity field on an item at qty=1 | Field is focused at quantity 1 |
| 2 | Press ArrowDown — should not go to 0, should trigger remove | Remove confirmation dialog appears |

**Notes:** At qty=1, pressing ArrowDown should invoke the same remove confirmation as clicking the trash/minus button — not silently set qty to 0.

---

## Quantity Stepper — Button Controls

### TC-CART-010 — Plus button increments quantity

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the + button on the first cart item | Quantity increases from 1 to 2 |

**Notes:** Verifies that the existing button-based increment still works after adding the typed input. The two entry methods must coexist.

---

### TC-CART-011 — Minus button decrements quantity (qty > 1)

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)
- First item is at qty > 1 (increment it if needed)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click + once to bring first item to qty=2 | Quantity is 2 |
| 2 | Click - button | Quantity decreases from 2 to 1 |

---

### TC-CART-012 — Minus/trash button at qty=1 shows remove confirmation

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)
- First item is at quantity 1 (default from Living Room preset)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the trash/minus icon on an item at qty=1 | Remove confirmation dialog appears with "Remove this item" text |

**Notes:** When qty=1, the minus icon transforms to a trash icon and clicking it shows a confirmation dialog instead of immediately removing. This prevents accidental deletion.

---

## Quantity Stepper — Accessibility

### TC-CART-013 — Qty field has accessible name "Quantity (max 99)"

**Priority:** P1
**Tags:** `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Verify quantity input field is present with correct accessible name | Qty input is findable by role=spinbutton and name="Quantity (max 99)" |

**Notes:** WCAG 2.1 SC 1.3.1 and 4.1.2: form inputs must have accessible names. Screen readers announce "Quantity (max 99), spin button" which gives enough context.

---

### TC-CART-014 — Qty field has aria-valuemax=99

**Priority:** P2
**Tags:** `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Verify the qty spinbutton element has aria-valuemax attribute set to 99 | Spinbutton exists. Automated: check element.getAttribute("aria-valuemax") === "99" or max="99"
    > *Note: In the generated spec, assert getAttribute("aria-valuemax") === "99" or max="99" via page.evaluate.* |

**Notes:** aria-valuemax on spinbutton inputs tells screen readers the upper bound. Without it, "99" in the label is the only hint of the limit.

---

## Quantity Stepper — Visual

### TC-CART-015 — Quantity display is bold (font-weight ≥ 700)

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset loaded (contains multiple items at various quantities)
- Styling mode: Patina (default)
- Desktop viewport (1440px)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Verify the quantity input field renders with bold font weight | Qty field is visible. Automated: computed font-weight is "700" or "bold"
    > *Note: In generated spec: evaluate getComputedStyle(input).fontWeight >= 700.* |

**Notes:** Bold quantity prevents the field from reading as a disabled/muted label. The number should stand out — the user needs to know it's interactive.

---

## Cart Page — Loading

### TC-CART-016 — Cart loads with items from preset

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page with Living Room preset loaded | Cart page heading is visible |
| 2 | Verify at least one cart item is rendered | At least one item is present (qty stepper visible) |

---

### TC-CART-017 — Empty cart shows empty state message

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- No items in cart (fresh state, no preset loaded)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart with no items loaded | Empty cart message is displayed |

**Notes:** The empty cart state shows a "Your bag is empty" message along with product carousels. This test just verifies the copy appears.

---

## Cart Page — Item Management

### TC-CART-018 — Remove item — confirms and item disappears

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)
- At least one item at quantity 1 (so trash icon is visible)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the trash/remove icon on the first item (at qty=1) | Remove confirmation dialog appears |
| 2 | Click "Yes, remove" to confirm removal | Confirmation dialog closes after removal |

**Notes:** After removal the item row disappears and cart totals update. We verify the dialog closes as a proxy for successful removal.

---

### TC-CART-019 — Remove item — cancel keeps item in cart

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)
- At least one item at quantity 1

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the trash/remove icon on an item | Confirmation dialog appears |
| 2 | Click "Keep" or "Cancel" to dismiss without removing | Dialog closes |
| 3 | Verify the item is still in the cart | Item still has a remove button — it was not deleted |

---

### TC-CART-020 — Save for Later moves item to saved section

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click "Save for Later" on the first cart item | "Saved for Later" section appears below the cart |

**Notes:** Saved items move out of the active cart into a "Saved for Later" section. They are not deleted — they can be moved back.

---

### TC-CART-021 — Move to Cart returns saved item to cart

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)
- At least one item saved for later (use TC-CART-005 as prerequisite or save one manually)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Save an item for later first (prerequisite) | Saved items section appears |
| 2 | Click "Move to Cart" in the Saved for Later section | Item appears back in the active cart with qty controls |

---

## Cart Page — Promo Codes

### TC-CART-022 — Valid promo code applies discount

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)
- Order subtotal > $0
- Know a valid promo code (e.g., "SAVE10" for 10% off)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Enter a valid promo code in the promo code field | Promo code field shows the entered code |
| 2 | Click Apply | Promo discount is reflected in the order summary |

**Notes:** Valid codes are defined in src/data/promoCodes.js. SAVE10 applies 10% off. FREESHIP applies free shipping.

---

### TC-CART-023 — Invalid promo code shows error message

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Enter an invalid promo code | Invalid code entered in field |
| 2 | Click Apply | Error message appears indicating the code is invalid |

---

### TC-CART-024 — Remove applied promo code clears discount

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)
- A valid promo code has been applied (SAVE10)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Apply promo code SAVE10 first | Code entered |
| 2 | Click Apply | Discount applied |
| 3 | Click "Remove" next to the applied promo code | SAVE10 discount is removed from the order summary |

---

## Cart Page — Order Summary

### TC-CART-025 — Order summary displays subtotal

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Verify the order summary sidebar shows a subtotal line | Subtotal line is visible in the order summary |

**Notes:** This is a smoke test — we verify the subtotal label renders. Computing and asserting the exact dollar amount requires knowing the preset items and prices, which is brittle. The pricing unit test in pricing.js covers the math.

---

## Cart Page — Checkout Navigation

### TC-CART-026 — Proceed to Checkout button navigates to checkout

**Priority:** P1
**Tags:** `smoke`, `cart`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the Proceed to Checkout button in the order summary | Checkout page heading is visible after clicking the button |

**Notes:** The Proceed to Checkout button is in the sticky order summary sidebar. Clicking it navigates to the checkout page (or furniture checkout, if the cart contains white glove items and mode is not currentDesign).

---

## Cart Page — Persistence

### TC-CART-027 — Cart persists after page refresh

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Verify cart has items before refresh | Cart items are visible before refresh |
| 2 | Reload the page | Cart items are still present after page reload
    > *Note: Cart state is persisted in localStorage. If items disappear after reload, localStorage serialization is broken.* |

**Notes:** Patina persists cart state to localStorage. This test catches regressions where serialization breaks (e.g., after changing the cart data shape).

---

## Cart Page — BOPIS

### TC-CART-028 — Switch to In-Store Pickup opens store picker

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)
- At least one ship-to-home item with BOPIS eligible

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click "Switch to In-Store Pickup" or "Pick Up in Store" link on an item | Store picker flyout or dialog opens |

**Notes:** BOPIS availability depends on the item type and brand. Living Room preset includes BOPIS-eligible items for PB/WE/WS.

---

## Cart Page — Gift Options

### TC-CART-029 — Gift checkbox activates gift indicator

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (multiple items across delivery types)
- Styling mode: Patina
- Not signed in (guest state)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Find and check the "Send as a gift" checkbox on the first item | Gift checkbox is checked |

**Notes:** Checking "Send as a gift" marks the item as a gift. The item row shows a gift indicator icon. Gift wrapping and message options appear at checkout.

---

## Cart Page — Protection Plans

### TC-CART-030 — Add Allstate protection plan updates total

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart contains at least one furniture item (sofa, chair, etc.)
- Styling mode: Patina
- Protection plan offer is visible on a furniture item

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Find the Allstate protection plan checkbox or button on a furniture item and click it | Protection plan checkbox is checked |

**Notes:** Protection plans are ~11% of item price, rounded to the nearest dollar. Eligible item types: furniture, lighting, rugs, WS electrics. See BUSINESS-RULES.md §16.

---

## Cart Page — Responsive Layout

### TC-CART-031 — Mobile layout — no horizontal overflow at 375px

**Priority:** P1
**Tags:** `smoke`, `cart`, `mobile`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with items
- Viewport: 375px wide (mobile)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | *(Mobile only)* Load cart on 375px mobile viewport and check for horizontal overflow | No console errors on mobile cart render
    > *Note: Automated: assert document.documentElement.scrollWidth <= window.innerWidth* |

**Notes:** On 375px, the cart switches to a single-column layout. Items, order summary, and actions must stack vertically with no overflow. This test runs on the mobile Playwright project only.

---

## Screen ID Smoke Tests

### TC-CART-032 — CART-EMPTY renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- App loaded, no items in cart

**Setup:**
- Screen ID: `CART-EMPTY`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-EMPTY via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-033 — CART-FILLED renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- App loaded, cart pre-populated with Living Room preset

**Setup:**
- Screen ID: `CART-FILLED`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-FILLED via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-034 — CART-GIFT-CARD-WIDGET renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart with gift card item loaded

**Setup:**
- Screen ID: `CART-GIFT-CARD-WIDGET`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-GIFT-CARD-WIDGET via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-035 — CART-PATINA renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Patina mode active, cart populated

**Setup:**
- Screen ID: `CART-PATINA`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-PATINA via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-036 — CART-PATINA-DARK renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`, `dark`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Patina mode + dark mode active, cart populated

**Setup:**
- Screen ID: `CART-PATINA-DARK`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-PATINA-DARK via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-037 — CART-TRENDY renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Trendy Atelier mode active, cart populated

**Setup:**
- Screen ID: `CART-TRENDY`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-TRENDY via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-038 — CART-CURRENT-DESIGN renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Today mode active, cart populated

**Setup:**
- Screen ID: `CART-CURRENT-DESIGN`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-CURRENT-DESIGN via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-039 — CART-SALE-MODE renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sale mode setting enabled, cart populated

**Setup:**
- Screen ID: `CART-SALE-MODE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-SALE-MODE via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-040 — CART-HOLIDAY-MODE renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Holiday mode setting enabled, cart populated

**Setup:**
- Screen ID: `CART-HOLIDAY-MODE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-HOLIDAY-MODE via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-041 — CART-NLA renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded

**Setup:**
- Screen ID: `CART-NLA`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-NLA via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-042 — CART-BACKORDER renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Backorder scenario loaded

**Setup:**
- Screen ID: `CART-BACKORDER`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-BACKORDER via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-043 — CART-PARTIAL renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Partial scenario loaded

**Setup:**
- Screen ID: `CART-PARTIAL`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-PARTIAL via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-044 — CART-WORST-CASE renders without errors

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Worst Case scenario loaded

**Setup:**
- Screen ID: `CART-WORST-CASE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CART-WORST-CASE via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CART-045 — FLYOUT-STORE-PICKER renders without errors

**Priority:** P1
**Tags:** `smoke`, `flyout`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- BOPIS-eligible item in cart, store picker flyout open

**Setup:**
- Screen ID: `FLYOUT-STORE-PICKER`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to FLYOUT-STORE-PICKER via goToScreenId and confirm the page renders | Page renders without console errors |

---
