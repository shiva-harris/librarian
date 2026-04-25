# UAT Script: End-to-End Test Cases for Patina Checkout Decision Environment


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Complete end-to-end coverage of all Patina checkout flows
**Test Harness:** `docs/tools/patina-matrix-tests.cjs`
**Run All:** `node docs/tools/patina-matrix-tests.cjs`
**Run Fast (smoke):** `node docs/tools/patina-matrix-tests.cjs --fast`

---

## Personas Reference

| ID | Name | Brand | Preset | Type | Flow |
|----|------|-------|--------|------|------|
| sarah | Sarah Mitchell | pottery-barn | Living Room | consumer | full-checkout |
| james | James Hartwell | williams-sonoma | Kitchen Essentials | consumer | full-checkout |
| elena | Elena Vasquez | west-elm | Primary Bedroom | consumer | furniture-checkout |
| david | David Thornton | pottery-barn | Home Office | consumer | full-checkout |
| priya | Priya Kapoor | pottery-barn-kids | Nursery | consumer | full-checkout |
| michael | Michael Brennan | rejuvenation | Dining Room | consumer | furniture-checkout |
| olivia | Olivia Chen | mark-and-graham | Gift Collection | consumer | full-checkout |
| marcus | Marcus Reid | west-elm | Studio Apartment | consumer | full-checkout |
| hannah | Hannah Torres | pottery-barn-teen | Dorm Room | consumer | full-checkout |
| ryan | Ryan Kimura | williams-sonoma | Outdoor Entertaining | consumer | full-checkout |
| alex | Alex Rivera | pottery-barn | Living Room | b2b | full-checkout |
| morgan | Morgan Chen | west-elm | Primary Bedroom | b2b | furniture-checkout |
| jordan | Jordan West | rejuvenation | Dining Room | b2b | furniture-checkout |
| sam | Sam Patel | williams-sonoma | Kitchen Essentials | b2b | full-checkout |
| jamie | Jamie Torres | pottery-barn | Living Room | associate | full-checkout |
| casey | Casey Liu | west-elm | Studio Apartment | associate | full-checkout |

## Patinas Reference

| ID | Name | Dark Mode | Always Dark |
|----|------|-----------|-------------|
| currentDesign | Today | No | No |
| patina | Patina | Yes | No |
| design mode | design mode | Yes | No |
| experimental design mode | experimental design mode | No | Yes |
| niceCity | boutique design mode | No | Yes |
| design mode | design mode | Yes | No |
| design mode | design mode | Yes | No |
| design mode | design mode | Yes | No |
| design mode | design mode | Yes | No |
| design mode | design mode | No | Yes |
| design mode | design mode | No | Yes |
| design mode | design mode | Yes | No |
| design mode | design mode | Yes | No |
| design mode | design mode | Yes | No |
| editorial design mode | editorial design mode | Yes | No |
| design mode | design mode | Yes | No |
| design mode | design mode | No | Yes |

---

## 1. Cart Page

### TC-E2E-001: Cart loads with items from preset
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Dev server running on localhost:5173
**Steps:**
1. Navigate to Patina (`localhost:5173/patina/`)
2. Set brand to `pottery-barn` via `window.__PATINA.setBrand('pottery-barn')`
3. Load preset via `window.__PATINA.loadPreset('Living Room')`
4. Navigate to cart via `window.__PATINA.goTo('cart')`
5. Verify cart items render with product images, names, prices, and quantity selectors
**Expected Result:** Cart page displays multiple items from the Living Room preset. Each item shows a product image, item name, price, and quantity selector. Order summary sidebar shows subtotal, estimated tax, and estimated total.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-002: Empty cart renders correctly
**Priority:** P0
**Persona:** Any
**Preconditions:** No items in cart (fresh page load without loading a preset)
**Steps:**
1. Navigate to Patina
2. Navigate to cart via `window.__PATINA.goTo('cart')`
3. Do not load any preset or scenario
4. Verify empty cart state renders
**Expected Result:** Empty cart landing page displays with three sections: Recently Viewed carousel, Shop by Category grid, and Recommendations carousel. A "Your cart is empty" message or equivalent heading is visible. No cart item rows render.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only` (modify to skip preset load)

---

### TC-E2E-003: Cart item quantity adjustment
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with Living Room preset
**Steps:**
1. Load Living Room preset
2. Navigate to cart
3. Locate any cart item row with a quantity selector
4. Increase quantity by clicking the "+" button
5. Verify quantity increments and line total updates
6. Decrease quantity by clicking the "-" button
7. Verify quantity decrements and line total updates
8. Verify order summary subtotal recalculates after each change
**Expected Result:** Quantity changes are reflected immediately in the item row and in the order summary sidebar. Line total = unit price x quantity. Subtotal, tax, and estimated total all recalculate.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-004: Remove item from cart
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with Living Room preset (multiple items)
**Steps:**
1. Load Living Room preset
2. Navigate to cart
3. Note the number of items and the subtotal
4. Click "Remove" on any cart item row
5. Verify item disappears from cart
6. Verify item count decreases by 1
7. Verify subtotal recalculates to exclude the removed item
**Expected Result:** Item is removed from the cart immediately. Order summary updates. If all items are removed, the empty cart state renders.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-005: Save for Later
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items
**Steps:**
1. Load Living Room preset
2. Navigate to cart
3. Click "Save for Later" on a cart item
4. Verify the item moves to the "Saved for Later" section below the cart
5. Verify the item no longer appears in the active cart
6. Verify order summary subtotal excludes the saved item
7. Click "Move to Cart" on the saved item
8. Verify the item returns to the active cart
**Expected Result:** Items move between cart and Saved for Later section. The Saved for Later section supports two display modes (rows and cards, controlled by `savedForLaterDisplay` setting). Subtotal only includes active cart items.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-006: Protection plan toggle on eligible items
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with Living Room preset (contains furniture items eligible for Allstate protection)
**Steps:**
1. Load Living Room preset
2. Navigate to cart
3. Locate a furniture item (sofa, dining table, accent chair, etc.)
4. Verify the Allstate protection plan option is displayed below the item
5. Click to add the protection plan
6. Verify protection plan price appears (~11% of item price, rounded to nearest dollar)
7. Verify subtotal increases by the plan amount
8. Click to remove the protection plan
9. Verify plan price is removed and subtotal decreases
**Expected Result:** Protection plan toggles on and off. Plan pricing is ~11% of item effective price. Each brand has its own protection plan headline copy. Non-eligible items (e.g., pillows, candles) do not show the protection plan option.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-007: Promo code apply and remove on cart
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items
**Steps:**
1. Load Living Room preset
2. Navigate to cart
3. Locate the promo code input in the order summary sidebar
4. Enter a valid promo code (see `src/data/promoCodes.js` for valid codes)
5. Click "Apply"
6. Verify discount amount appears in the order summary
7. Verify estimated total decreases by the discount amount
8. Click "Remove" on the applied promo
9. Verify discount is removed and total returns to original
**Expected Result:** Valid promo codes apply a discount (percent off, dollar off, or free shipping). Invalid codes show an error message. Applied promos display in the order summary with a remove option.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-008: Cart sort order toggle
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items that have different delivery types (Ship to Home, White Glove, etc.)
**Steps:**
1. Load Living Room preset (contains mixed delivery types)
2. Navigate to cart
3. Set `cartSortOrder` to `'added'` via control panel or `window.__PATINA.setSetting('cartSortOrder', 'added')`
4. Verify items display in the order they were added
5. Set `cartSortOrder` to `'delivery'` via `window.__PATINA.setSetting('cartSortOrder', 'delivery')`
6. Verify items are grouped by delivery type with delivery group headers
**Expected Result:** In "added" order, items appear in cart insertion order. In "delivery" order, items group under delivery type headers (Ship to Home, White Glove Delivery, Store Pickup, etc.) with appropriate delivery icons and labels.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-009: Gift checkbox toggle
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items
**Steps:**
1. Load Living Room preset
2. Navigate to cart
3. Locate the "This is a gift" checkbox on any cart item
4. Check the gift checkbox
5. Verify a gift indicator (icon or label) appears on the item
6. Uncheck the gift checkbox
7. Verify the gift indicator is removed
**Expected Result:** Gift checkbox toggles a visual indicator on the cart item row. This flag carries forward to checkout where gift messaging and wrap options become available.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-010: Cart renders for Pottery Barn
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set brand to `pottery-barn`
2. Load Living Room preset
3. Navigate to cart
4. Verify PB brand styling: near-black primary color (#111827), PB logo in masthead, PB-specific navigation categories, PB footer content
5. Verify product images are from PB catalog
6. Verify no console errors
**Expected Result:** Cart page renders fully with PB brand identity. All typography uses PB font family. Logo, nav, footer, and product images are PB-specific.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --brands pottery-barn --flow cart-only`

---

### TC-E2E-011: Cart renders for Williams-Sonoma
**Priority:** P0
**Persona:** James Hartwell
**Preconditions:** None
**Steps:**
1. Set brand to `williams-sonoma`
2. Load Kitchen Essentials preset
3. Navigate to cart
4. Verify WS brand styling: red primary color (#E81818), WS logo, WS navigation, WS footer
5. Verify product images are from WS catalog
6. Verify no console errors
**Expected Result:** Cart page renders fully with WS brand identity. Kitchen items (stand mixers, cookware, etc.) display with WS product photography.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas james --brands williams-sonoma --flow cart-only`

---

### TC-E2E-012: Cart renders for all 8 active brands
**Priority:** P0
**Persona:** Various (one per brand)
**Preconditions:** None
**Steps:**
1. For each brand (pottery-barn, williams-sonoma, west-elm, pottery-barn-kids, pottery-barn-teen, mark-and-graham, rejuvenation, green-row):
 a. Set the brand via `window.__PATINA.setBrand(brandId)`
 b. Load an appropriate preset for that brand
 c. Navigate to cart
 d. Verify brand-specific logo, colors, fonts, navigation, and footer render
 e. Verify product images load from the brand's catalog
 f. Verify no console errors
 g. Verify no horizontal overflow
**Expected Result:** All 8 active brands render their cart page with correct brand identity. No broken images, no console errors, no overflow.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-013: Cart Builder Quick Start presets
**Priority:** P1
**Persona:** Any
**Preconditions:** None
**Steps:**
1. For a selection of presets (Living Room, Kitchen Essentials, Primary Bedroom, Nursery, Gift Collection, Outdoor Entertaining):
 a. Load the preset via `window.__PATINA.loadPreset(presetName)`
 b. Navigate to cart
 c. Verify items appear in the cart matching the preset definition
 d. Verify each item has a product image, name, and price
 e. Verify order summary calculates correctly
**Expected Result:** Each preset generates a cart with brand-appropriate items. Items that the brand lacks are silently skipped. Order summary totals are mathematically correct (subtotal + ~8.75% tax = estimated total).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-014: BOPIS store picker flyout
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with BOPIS-eligible items (load "BOPIS Order" preset)
**Steps:**
1. Load the BOPIS Order preset via `window.__PATINA.loadPreset('BOPIS Order')`
2. Navigate to cart
3. Locate a BOPIS (Store Pickup) item in the cart
4. Click the "Change Store" or store name link on the BOPIS item
5. Verify the Store Picker flyout opens with a list of nearby stores
6. Verify each store shows name, address, distance, and pickup availability
7. Select a different store
8. Verify the item updates to show the newly selected store
9. Close the flyout
**Expected Result:** Store picker flyout renders with real WSI store locations (SF Bay Area). Store selection updates the pickup location on the cart item. Flyout is lazy-loaded.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-015: Share Cart modal
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items
**Steps:**
1. Load Living Room preset
2. Navigate to cart
3. Click the "Share Cart" button or link
4. Verify the Share Cart modal opens with two tabs: Link and Email
5. Verify the Link tab shows a shareable URL
6. Switch to the Email tab
7. Verify the Email tab shows an email form with To, Subject, and Message fields
8. Close the modal
**Expected Result:** Share Cart modal opens as a two-tab interface. Link tab provides a copyable URL. Email tab shows a pre-populated email form. Modal closes on close button or Escape key.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

## 2. Checkout Flow

### TC-E2E-016: Standard checkout page renders
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items, signed in
**Steps:**
1. Load Living Room preset
2. Sign in via `window.__PATINA.signIn('sarah.mitchell@example.com')`
3. Navigate to checkout via `window.__PATINA.goTo('checkout')`
4. Verify checkout page renders with sections: Shipping Address, Delivery Method, Payment, Order Review
5. Verify the signed-in user's default address is displayed
6. Verify a saved payment card is displayed
7. Verify order summary sidebar shows items, subtotal, shipping, tax, and total
**Expected Result:** Checkout page renders all sections in correct order. Signed-in user sees their saved address and payment card pre-selected. Order summary matches cart contents.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-017: Guest checkout flow
**Priority:** P0
**Persona:** Any (not signed in)
**Preconditions:** Cart loaded with items, NOT signed in
**Steps:**
1. Load Living Room preset
2. Do NOT sign in
3. Navigate to checkout via `window.__PATINA.goTo('checkout')`
4. Verify the Checkout Sign-In Gate modal appears with options: Sign In, Create Account, Guest Checkout
5. Select "Guest Checkout"
6. Verify the inline address form renders (InlineAddressForm)
7. Verify the inline payment form renders (InlinePaymentForm)
8. Verify guest checkout does not show address book or saved cards
**Expected Result:** Guest checkout displays inline forms for address and payment entry. No saved addresses or payment cards are available. The sign-in gate provides clear paths for sign-in, account creation, and guest checkout.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-018: Signed-in checkout with address book
**Priority:** P0
**Persona:** Sarah Mitchell (100 saved addresses)
**Preconditions:** Signed in as Sarah (Gold tier, Key Rewards Visa)
**Steps:**
1. Load Living Room preset
2. Sign in as Sarah
3. Navigate to checkout
4. Verify the default shipping address is displayed
5. Click "Change" or "Edit" on the address section
6. Verify the Address Book Modal opens showing saved addresses
7. Select a different address
8. Verify the checkout page updates with the new address
9. Close the modal
**Expected Result:** Address Book Modal displays up to 100 saved addresses with search/filter. Selecting an address updates the shipping section. Modal scrolls for large address lists.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-019: Checkout sign-in gate modal
**Priority:** P0
**Persona:** Any (not signed in)
**Preconditions:** Cart loaded with items
**Steps:**
1. Load a preset
2. Navigate to checkout without signing in
3. Verify the CheckoutSignInGate modal/flyout appears
4. Verify options: social sign-in buttons, email sign-in, guest checkout
5. Select guest checkout
6. Verify the gate dismisses and checkout renders in guest mode
**Expected Result:** Sign-in gate blocks checkout until the user chooses a path. Social sign-in, email sign-in, and guest checkout are all available. Selecting any option dismisses the gate and proceeds.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-020: Address Book Modal (100 addresses)
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Signed in as Sarah (who has 100 saved addresses)
**Steps:**
1. Sign in as Sarah, load preset, navigate to checkout
2. Open Address Book Modal
3. Verify modal renders with a scrollable list of addresses
4. Verify search/filter functionality works (type a city or name)
5. Verify each address card shows name, street, city, state, zip
6. Select an address
7. Verify the modal closes and the address updates on checkout
**Expected Result:** Modal handles 100 addresses without performance issues. Search narrows results. Selection updates the checkout shipping address.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-021: Payment Method Modal
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Signed in as Sarah (has Key Rewards Visa)
**Steps:**
1. Sign in, load preset, navigate to checkout
2. Click "Change" on the payment section
3. Verify the Payment Method Modal opens showing saved cards
4. Verify each card shows brand art, last 4 digits, expiration, and card type
5. Select a different card
6. Verify the checkout page updates with the new payment method
7. Close the modal
**Expected Result:** Payment Method Modal lists all saved cards with credit card art (brand wordmark + randomized color palette). Card selection updates the payment section. Key Rewards Visa shows the 5% earn rate badge.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-022: Gift Options Modal
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items, signed in, on checkout page
**Steps:**
1. Navigate to checkout
2. Click "Add Gift Message" or the gift options link
3. Verify the Gift Options Modal opens with gift message textarea and gift wrap options
4. Enter a gift message
5. Select gift wrap (if available)
6. Save and close the modal
7. Verify the gift message indicator appears on the checkout page
**Expected Result:** Gift Options Modal allows entering a personalized message and selecting gift wrap. Saved options persist and are visible on the checkout summary.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-023: Multi-Ship Panel
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with multiple items, signed in
**Steps:**
1. Load Living Room preset (multiple items)
2. Sign in, navigate to checkout
3. Enable multi-ship (click "Ship to multiple addresses" or equivalent)
4. Verify the Multi-Ship Panel renders showing each item with an address selector
5. Assign different addresses to different items
6. Verify each item shows its assigned address
7. Verify order summary updates (multiple shipping charges may apply)
**Expected Result:** Multi-Ship Panel allows per-item address assignment from the saved address book. Each item can go to a different address. Shipping costs recalculate for multi-destination orders.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-024: SMS Settings Panel
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** On checkout page
**Steps:**
1. Navigate to checkout
2. Locate the SMS Settings Panel or notification preferences section
3. Verify toggle switches for SMS notifications are displayed
4. Toggle SMS notifications on
5. Verify phone number input appears or is pre-filled
6. Toggle SMS notifications off
7. Verify the phone field hides or grays out
**Expected Result:** SMS Settings Panel allows opt-in/opt-out of text message delivery notifications. Phone number field appears when enabled. Toggles save state within the checkout session.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-025: Legal Modal (Terms and Privacy)
**Priority:** P1
**Persona:** Any
**Preconditions:** On checkout page
**Steps:**
1. Navigate to checkout
2. Click the "Terms & Conditions" link
3. Verify the Legal Modal opens with Terms & Conditions content
4. Close the modal
5. Click the "Privacy Policy" link
6. Verify the Legal Modal opens with Privacy Policy content
7. Close the modal via close button and verify it also closes with Escape key
**Expected Result:** Legal Modal renders two distinct content views (Terms and Privacy). Content is scrollable. Modal closes on X button, Escape key, or clicking outside.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-026: Split payment across two cards
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Signed in with multiple saved payment cards, `splitPayment` setting enabled
**Steps:**
1. Enable split payment via `window.__PATINA.setSetting('splitPayment', true)`
2. Sign in, load preset, navigate to checkout
3. Click "+ Split across 2 cards" link in the payment section
4. Verify secondary card selector appears
5. Select a second card
6. Enter an amount for the second card
7. Verify the first card amount auto-calculates to the remaining balance
8. Verify order summary shows both cards with their respective amounts
9. If either card is a Key Rewards CBCC, verify Gold tier promo banner appears
**Expected Result:** Split payment allows dividing the order total across two cards. Amounts must sum to the order total. CBCC recognition works: if either card is a Key Rewards Visa, the entire order earns at 5% Gold rate and qualifies for CBCC free shipping on WS.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-027: Rush shipping toggle
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Cart with rush-eligible items (Ship to Home, no oversized), `rushShipping` setting enabled
**Steps:**
1. Enable rush shipping via `window.__PATINA.setSetting('rushShipping', true)`
2. Load Kitchen Essentials preset (non-furniture, rush-eligible)
3. Sign in, navigate to checkout
4. Verify the rush shipping option appears (next-day delivery)
5. Select rush shipping
6. Verify $27.50 surcharge is added to the order summary
7. Verify delivery estimate updates to next-day
8. Deselect rush shipping
9. Verify surcharge is removed
**Expected Result:** Rush shipping adds a $27.50 surcharge. Delivery estimate changes to next-day. Option is hidden when the cart contains ineligible items (White Glove, oversized, BOPIS).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-028: Financing choice card ($750+ orders)
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Order total >= $750, `financingChoice` setting enabled, signed in with Key Rewards card
**Steps:**
1. Enable financing via `window.__PATINA.setSetting('financingChoice', true)`
2. Load a preset that results in a $750+ order (Living Room works for most brands)
3. Sign in, navigate to checkout
4. Verify the Financing Choice card appears in the payment section
5. Verify two options: "Earn 5% back" vs "0% APR for 12 months"
6. Select "0% APR for 12 months"
7. Verify the payment summary reflects the financing selection
8. Switch back to "Earn 5% back"
9. Verify the standard rewards earning displays
**Expected Result:** Financing choice card appears only for orders >= $750 with a Key Rewards card. Both options render with clear descriptions. Selection persists through checkout.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-029: Promo code on checkout page
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** On checkout page with items
**Steps:**
1. Load preset, sign in, navigate to checkout
2. Locate promo code input on the checkout page
3. Enter a valid promo code
4. Click Apply
5. Verify discount is reflected in the order summary
6. Verify the estimated total decreases
7. Remove the promo code
8. Verify the discount is removed
**Expected Result:** Promo codes work on checkout with the same behavior as the cart page. Discounts are reflected in the order summary breakdown.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-030: Place Order navigates to Confirmation page
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Checkout page fully filled out (address, payment)
**Steps:**
1. Load preset, sign in, navigate to checkout
2. Verify all required sections are complete (address, payment)
3. Click "Place Order" button
4. Verify the page transitions to the Confirmation page
5. Verify order number is displayed
6. Verify order summary shows the items, pricing, and payment method
**Expected Result:** Clicking Place Order transitions to the Confirmation page. No errors. Order data (items, totals, addresses, payment) carries forward to the confirmation view.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-031: Address Verification (AVS) close match
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** `addressVerification` setting enabled
**Steps:**
1. Enable AVS via `window.__PATINA.setSetting('addressVerification', true)`
2. Navigate to checkout (guest or signed-in)
3. Submit an address that triggers the AVS close-match simulation
4. Verify the Address Verification Modal opens showing the entered address and a suggested corrected address
5. Select the suggested address
6. Verify the checkout updates with the corrected address
7. Alternatively, select "Use address as entered"
8. Verify the original address is kept
**Expected Result:** AVS close-match modal presents two options: the system-suggested correction and the user's original entry. Either selection updates the shipping address and dismisses the modal.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-032: Address Verification (AVS) not found
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** `addressVerification` setting enabled
**Steps:**
1. Enable AVS
2. Navigate to checkout
3. Submit an address that triggers the AVS not-found simulation
4. Verify the Address Verification Modal opens with a "not found" message
5. Verify the user can edit the address and resubmit, or proceed with the unverified address
**Expected Result:** AVS not-found modal warns the user that the address could not be verified. Options to edit and retry or proceed anyway are available.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-033: 3rd-party payments (Apple Pay / PayPal)
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items
**Steps:**
1. Load preset, navigate to cart
2. Verify Apple Pay and PayPal buttons appear in the order summary sidebar
3. Click Apple Pay button
4. Verify appropriate interaction (simulated payment sheet or confirmation)
5. Click PayPal button
6. Verify appropriate interaction
**Expected Result:** 3rd-party payment provider buttons (Apple Pay, PayPal) render in the order summary. Buttons are visually styled with official brand marks (SVG logos in `public/images/`).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --flow cart-only`

---

### TC-E2E-034: Key Rewards phone enrollment widget
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** Signed in, on checkout page
**Steps:**
1. Sign in, load preset, navigate to checkout
2. Locate the Key Rewards enrollment widget in the payment section
3. Verify phone number input is displayed
4. Enter a phone number
5. Verify enrollment confirmation or status update
**Expected Result:** Key Rewards phone enrollment widget renders in the payment section for signed-in users. Phone number entry triggers an enrollment confirmation state.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-035: Server error simulation on Place Order
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** Server error simulation enabled
**Steps:**
1. Enable server error simulation via `window.__PATINA.setSetting('serverErrorSimulation', true)` (or equivalent setting)
2. Navigate to checkout, fill in all required fields
3. Click "Place Order"
4. Verify the 500 crash recovery screen renders
5. Verify a "Try Again" or recovery action is available
6. Click recovery action
7. Verify the user can retry or return to checkout
**Expected Result:** Server error simulation shows a branded error/crash recovery screen instead of the confirmation page. Recovery action allows the user to retry the order.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

## 3. Furniture Checkout

### TC-E2E-036: Auto-routes for Patina + White Glove items
**Priority:** P0
**Persona:** Elena Vasquez
**Preconditions:** Styling mode set to Patina, cart contains White Glove delivery items
**Steps:**
1. Set styling mode to Patina via `window.__PATINA.setSetting('stylingMode', 'patina')`
2. Set brand to `west-elm`
3. Load Primary Bedroom preset (contains furniture with White Glove delivery)
4. Sign in as Elena
5. Navigate to checkout via `window.__PATINA.goTo('checkout')`
6. Verify the Furniture Checkout page renders (FurnitureCheckoutPage.jsx) instead of the standard checkout
7. Verify the page shows delivery detail cards, inline protection plans, and order review section
**Expected Result:** In Patina mode with White Glove items in the cart, clicking checkout automatically routes to the Furniture Checkout funnel. The standard checkout does NOT render.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas polished`

---

### TC-E2E-037: Does NOT route for Today
**Priority:** P0
**Persona:** Elena Vasquez
**Preconditions:** Same cart as TC-E2E-036 but styling mode set to Today
**Steps:**
1. Set styling mode to `currentDesign`
2. Load Primary Bedroom preset (White Glove items)
3. Sign in, navigate to checkout
4. Verify the STANDARD checkout page renders (CheckoutPage.jsx), NOT the Furniture Checkout
**Expected Result:** Today always uses the standard checkout regardless of cart contents. Furniture Checkout is exclusive to Patina, design mode, experimental design mode, boutique design mode, and other design exploration patinas.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas currentDesign`

---

### TC-E2E-038: Delivery Detail Card renders with all data
**Priority:** P0
**Persona:** Elena Vasquez
**Preconditions:** Furniture checkout active (Patina + WG items)
**Steps:**
1. Set to Patina mode, load Primary Bedroom preset
2. Navigate to furniture checkout
3. Locate the Delivery Detail Card (DeliveryDetailCard.jsx)
4. Verify the card shows: delivery window (date range), delivery window bar visualization, checklist of what White Glove includes (room of choice, unpacking, assembly, debris removal), and radio buttons for delivery preferences
5. Verify the card is visually rich with warm copy tone
**Expected Result:** Delivery Detail Card is the centerpiece of the furniture checkout. It shows a complete delivery experience breakdown with visual elements (window bar, checklist, icons). Copy tone is warm and confidence-building.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas polished`

---

### TC-E2E-039: Protection plan inline cards on furniture checkout
**Priority:** P1
**Persona:** Elena Vasquez
**Preconditions:** Furniture checkout with eligible items
**Steps:**
1. Navigate to furniture checkout
2. Locate the inline Protection Plan cards (ProtectionPlanCard.jsx)
3. Verify each eligible furniture item has a protection plan card
4. Verify plan pricing displays (~11% of item price)
5. Toggle a plan on
6. Verify the order review section updates to include the plan
7. Toggle the plan off
8. Verify the plan is removed from the order review
**Expected Result:** Protection plans render inline (not as a modal) on the furniture checkout. Plans toggle on/off with immediate order total updates. "What's covered" content is accessible via inline expansion or modal (depending on setting).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas polished`

---

### TC-E2E-040: Order Review section on furniture checkout
**Priority:** P0
**Persona:** Elena Vasquez
**Preconditions:** Furniture checkout active
**Steps:**
1. Navigate to furniture checkout
2. Scroll to the Order Review section (OrderReviewSection.jsx)
3. Verify all cart items are listed with images, names, quantities, and prices
4. Verify delivery method and estimated window are shown per item
5. Verify subtotal, shipping, tax, and total are displayed
6. Verify protection plans (if added) appear in the breakdown
7. Verify payment method is shown
**Expected Result:** Order Review Section provides a complete summary of the order before placing it. All line items, pricing, delivery info, and payment details are visible in one scrollable section.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas polished`

---

### TC-E2E-041: Furniture checkout renders across all applicable patinas
**Priority:** P0
**Persona:** Elena Vasquez
**Preconditions:** White Glove items in cart
**Steps:**
1. For each applicable patina (polished, design mode, experimental design mode, niceCity, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, editorial design mode, design mode, design mode):
 a. Set the patina via `window.__PATINA.setSetting('stylingMode', patinaId)`
 b. Load Primary Bedroom preset
 c. Navigate to checkout
 d. Verify the furniture checkout renders without errors
 e. Verify patina-specific styling is applied (fonts, colors, design mode components)
 f. Check for console errors
 g. Check for horizontal overflow
**Expected Result:** All 16 non-Today patinas render the furniture checkout without errors. Each patina applies its own visual identity while maintaining the same functional layout.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --flow furniture-checkout`

---

### TC-E2E-042: Furniture checkout in dark mode
**Priority:** P1
**Persona:** Elena Vasquez
**Preconditions:** Patina with dark mode support (Patina or design mode), White Glove items in cart
**Steps:**
1. Set patina to Patina
2. Enable dark mode via `window.__PATINA.setSetting('darkMode', true)` or Ctrl+Shift+M
3. Load Primary Bedroom preset, navigate to furniture checkout
4. Verify dark mode palette applies: page canvas #1a1714, card surfaces #242120, text #f5f0eb
5. Verify delivery detail card is legible in dark mode
6. Verify protection plan cards have adequate contrast
7. Verify all text passes WCAG 2.1 AA contrast requirements (4.5:1 minimum for body text)
8. Verify brand colors are adapted via `getDarkBrandColor()` (near-black brands like PB/WE get warm complementary colors)
**Expected Result:** Dark mode renders all furniture checkout components with the Patina dark palette. No text is invisible against dark backgrounds. Brand-adapted colors ensure buttons and headers are visible.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas polished`

---

### TC-E2E-043: Furniture checkout with B2B account
**Priority:** P1
**Persona:** Morgan Chen (B2B)
**Preconditions:** Signed in as B2B user, White Glove items in cart
**Steps:**
1. Set patina to Patina, brand to west-elm
2. Sign in as B2B user via `window.__PATINA.signIn('morgan@b2b.com')`
3. Load Primary Bedroom preset, navigate to checkout
4. Verify furniture checkout renders for B2B users
5. Verify B2B-specific UI elements appear (trade pricing, business name, PO number field if applicable)
6. Verify B2B account badge or indicator is visible
**Expected Result:** Furniture checkout supports B2B accounts with trade-specific pricing display and business account indicators.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas morgan --patinas polished`

---

### TC-E2E-044: Furniture checkout with associate account
**Priority:** P2
**Persona:** Jamie Torres (Associate)
**Preconditions:** Signed in as WSI associate, patina that routes to furniture checkout
**Steps:**
1. Set patina to Patina, brand to pottery-barn
2. Sign in as associate via `window.__PATINA.signIn('jamie@wsi.com')`
3. Load Living Room preset (contains WG furniture), navigate to checkout
4. Verify furniture checkout renders for associate accounts
5. Verify associate discount is reflected in pricing
6. Verify associate badge or indicator is visible
**Expected Result:** Furniture checkout supports associate accounts with employee discount pricing and associate account indicators.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas jamie --patinas polished`

---

### TC-E2E-045: Support banner on furniture checkout
**Priority:** P2
**Persona:** Elena Vasquez
**Preconditions:** Furniture checkout active
**Steps:**
1. Navigate to furniture checkout
2. Locate the Support Banner (SupportBanner.jsx)
3. Verify support contact information is displayed (phone number, hours, or live chat link)
4. Verify the banner is positioned appropriately (not obscuring checkout content)
**Expected Result:** Support Banner renders on the furniture checkout page with contact information. Positioned to reassure the customer without interrupting the checkout flow.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas polished`

---

## 4. Confirmation Page

### TC-E2E-046: Order confirmation page renders
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Completed checkout (or use `goToConfirmation()`)
**Steps:**
1. Navigate directly to confirmation via `window.__PATINA.goToConfirmation()`
2. Verify the Confirmation page renders (ConfirmationPage.jsx)
3. Verify the page shows: order confirmation heading, order number, delivery-grouped items, payment summary, shipping address
4. Verify no console errors
**Expected Result:** Confirmation page renders with all order data populated from mock order state. Items are grouped by delivery type. Page is visually complete with no missing data.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-047: Order number is displayed
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** On confirmation page
**Steps:**
1. Navigate to confirmation via `window.__PATINA.goToConfirmation()`
2. Locate the order number on the page
3. Verify it is prominently displayed near the top of the page
4. Verify it follows a realistic format (e.g., WSI-XXXXXXXX or similar)
**Expected Result:** Order number is clearly visible and formatted consistently. It appears near the order confirmation heading so the customer can reference it immediately.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-048: Email receipt link
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** On confirmation page
**Steps:**
1. Navigate to confirmation page
2. Locate the "Email Receipt" or "View Email Confirmation" link
3. Click the link
4. Verify the Email Preview Modal opens (EmailPreviewModal.jsx)
5. Verify the email preview shows a branded confirmation email with order details
6. Close the modal
**Expected Result:** Email receipt link opens the Email Preview Modal with a branded email template showing order number, items, pricing, delivery estimates, and brand-specific styling.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-049: Email Preview Modal content
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** On confirmation page
**Steps:**
1. Navigate to confirmation, click email receipt link
2. Verify the Email Preview Modal renders with:
 a. Brand logo at the top
 b. "Thank you for your order" heading
 c. Order number
 d. Item list with images, names, quantities, prices
 e. Delivery estimates per item
 f. Payment summary
 g. Shipping address
3. Verify brand-specific colors and fonts are applied to the email template
4. Close the modal
**Expected Result:** Email preview is a fully branded confirmation email that matches the active brand's identity. All order data is present and correctly formatted.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-050: Print button on confirmation page
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** On confirmation page
**Steps:**
1. Navigate to confirmation page
2. Locate the "Print" button or link
3. Click it
4. Verify the print dialog is triggered (or equivalent action in the simulator)
**Expected Result:** Print button triggers the browser's print dialog with a print-friendly view of the confirmation page.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-051: Confirmation page for furniture checkout
**Priority:** P1
**Persona:** Elena Vasquez
**Preconditions:** Completed furniture checkout flow
**Steps:**
1. Set patina to Patina, load Primary Bedroom preset
2. Navigate to furniture checkout, then to confirmation via `window.__PATINA.goToConfirmation()`
3. Verify the Furniture Confirmation Page renders (FurnitureConfirmationPage.jsx)
4. Verify White Glove delivery details are shown (delivery window, included services)
5. Verify the confirmation page style matches the furniture checkout aesthetic
**Expected Result:** Furniture checkout has its own confirmation page variant with enhanced delivery detail display for White Glove items. The warm, confidence-building tone carries through to confirmation.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas elena --patinas polished`

---

### TC-E2E-052: You May Also Like carousel on confirmation
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** On confirmation page
**Steps:**
1. Navigate to confirmation page
2. Scroll to the "You May Also Like" section
3. Verify a horizontal product carousel renders with product cards
4. Verify each card shows: product image, product name, price
5. Verify prices align on a horizontal scanline (no misalignment from varying name lengths)
6. Verify the carousel scrolls horizontally
**Expected Result:** Product recommendations carousel renders with real product images from the active brand's catalog. Price scanline alignment is maintained across all cards regardless of name length or sale label presence.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

### TC-E2E-053: Confirmation page across all 8 brands
**Priority:** P1
**Persona:** Various
**Preconditions:** None
**Steps:**
1. For each of the 8 active brands:
 a. Set the brand
 b. Navigate to confirmation via `window.__PATINA.goToConfirmation()`
 c. Verify brand-specific logo, colors, and fonts render on the confirmation page
 d. Verify order data is populated
 e. Check for console errors
**Expected Result:** Confirmation page renders correctly for all 8 brands with appropriate brand identity.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow full-checkout`

---

### TC-E2E-054: Confirmation page in dark mode
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Patina mode with dark mode enabled
**Steps:**
1. Set patina to Patina, enable dark mode
2. Navigate to confirmation
3. Verify dark palette applies to the confirmation page
4. Verify all text is legible (contrast >= 4.5:1)
5. Verify product images display correctly on dark background
6. Verify order number, pricing, and delivery info are all readable
**Expected Result:** Dark mode confirmation page uses the Patina dark palette. All content is legible. No invisible text or low-contrast elements.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas polished`

---

### TC-E2E-055: Confirmation page in mobile viewport
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Mobile device preview enabled
**Steps:**
1. Enable mobile preview via `window.__PATINA.setSetting('devicePreview', 'mobile')`
2. Navigate to confirmation
3. Verify the page stacks to single-column layout at 375px width
4. Verify no horizontal overflow
5. Verify all content is readable and tappable (touch targets >= 44px)
6. Verify the You May Also Like carousel adapts to narrow viewport
**Expected Result:** Confirmation page degrades gracefully to a single-column mobile layout. No content is cut off or requires horizontal scrolling. Touch targets are appropriately sized.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --mobile --flow full-checkout`

---

## 5. Patina Matrix

### TC-E2E-056: Today renders cart without errors
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`currentDesign`
2. Load Living Room preset, navigate to cart
3. Verify cart renders with flat styling, no rounded corners, no design mode
4. Verify no console errors
5. Verify no horizontal overflow
**Expected Result:** Today cart renders with flat, sharp-edged styling. No visual defects.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas currentDesign --personas sarah --flow cart-only`

---

### TC-E2E-058: Patina renders cart without errors
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to `patina`
2. Load Living Room preset, navigate to cart
3. Verify cart renders with warm, polished styling, no rounded corners
4. Verify no console errors
5. Verify no horizontal overflow
**Expected Result:** Patina cart renders with warm, spacious styling and sharp edges. Premium feel with attention to typography and spacing.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas polished --personas sarah --flow cart-only`

---

### TC-E2E-059: design mode renders cart without errors
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`design mode`
2. Load Living Room preset, navigate to cart
3. Verify cart renders with ultra-minimal editorial styling: Inter typeface, vast whitespace, hairline borders, uppercase micro-labels
4. Verify no console errors
5. Verify no horizontal overflow
**Expected Result:** design mode cart renders with cool, precise luxury editorial aesthetic. design mode components components load via lazy import.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode --personas sarah --flow cart-only`

---

### TC-E2E-060: experimental design mode renders cart without errors
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`experimental design mode`
2. Load Living Room preset, navigate to cart
3. Verify cart renders with cyberpunk terminal aesthetic: monospace font, experimental design mode green accents, dark background (always dark)
4. Verify scanline overlay effects render
5. Verify no console errors
6. Verify no horizontal overflow
**Expected Result:** experimental design mode cart renders with always-dark cyberpunk styling. design mode components components load. Text is legible against dark background.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas experimental design mode --personas sarah --flow cart-only`

---

### TC-E2E-061: boutique design mode renders cart without errors
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`niceCity`
2. Load Living Room preset, navigate to cart
3. Verify cart renders with Miami Vice / vaporwave aesthetic: Pacifico + Roboto Mono, hot pink and teal accents, sunset gradients (always dark)
4. Verify no console errors
5. Verify no horizontal overflow
**Expected Result:** boutique design mode cart renders with always-dark vaporwave styling. design mode components components load. All text is legible.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas niceCity --personas sarah --flow cart-only`

---

### TC-E2E-062: design mode renders cart without errors
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`design mode`
2. Load preset, navigate to cart
3. Verify design mode patina renders with its defined styling
4. Verify no console errors, no horizontal overflow
**Expected Result:** design mode patina renders cart page without visual or functional errors.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode --personas sarah --flow cart-only`

---

### TC-E2E-063: design mode renders cart without errors
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`design mode`
2. Load preset, navigate to cart
3. Verify design mode patina renders with its defined styling
4. Verify no console errors, no horizontal overflow
**Expected Result:** design mode patina renders cart page without visual or functional errors.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode --personas sarah --flow cart-only`

---

### TC-E2E-064: All 18 patinas render checkout without errors
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Cart loaded with items
**Steps:**
1. For each of the 17 patinas (currentDesign, polished, design mode, experimental design mode, niceCity, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, editorial design mode, design mode, design mode):
 a. Set the patina
 b. Load Living Room preset, sign in
 c. Navigate to checkout (standard or furniture, depending on patina + cart content)
 d. Verify checkout renders without console errors
 e. Verify no horizontal overflow
 f. Verify page is not blank (body text > 50 characters)
**Expected Result:** Every patina renders its checkout page without errors. Today show standard checkout. All other patinas show furniture checkout if WG items are present.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --flow full-checkout --fast`

---

### TC-E2E-065: All 18 patinas render confirmation without errors
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. For each of the 18 patinas:
 a. Set the patina
 b. Navigate to confirmation via `window.__PATINA.goToConfirmation()`
 c. Verify confirmation page renders without console errors
 d. Verify no horizontal overflow
 e. Verify order number and items display
**Expected Result:** Every patina renders the confirmation page without errors. All order data is visible.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --flow full-checkout --fast`

---

### TC-E2E-066: Dark mode variants render for eligible patinas
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. For each patina with `hasDark: true` (polished, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, editorial design mode, design mode):
 a. Set the patina
 b. Enable dark mode via `window.__PATINA.setSetting('darkMode', true)`
 c. Navigate to cart
 d. Verify dark palette applies (dark background, light text)
 e. Verify all text is legible
 f. Verify no console errors
2. For always-dark patinas (experimental design mode, niceCity, design mode, design mode, design mode):
 a. Verify dark mode toggle has no effect (already dark)
 b. Verify dark palette is always active
**Expected Result:** Dark mode applies correctly to all patinas that support it. Always-dark patinas are permanently dark. Light-mode-only patinas (Today) are unaffected by the dark mode toggle.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast`

---

### TC-E2E-067: Patina-specific copy displays correctly (copy system)
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. For each patina, navigate to cart
2. Verify patina-specific copy renders where applicable (e.g., experimental design mode terminal headlines, boutique design mode boutique copy, design mode editorial labels)
3. Verify copy does not fall back to default when a patina has custom copy defined
4. Verify no "undefined" or missing text appears
**Expected Result:** Each patina's custom copy (defined in copy system.js or design mode components components) renders in place of default copy. No placeholder or undefined text.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-068: Patina image filter toggle
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. For patinas that apply CSS image filters (e.g., experimental design mode with neon glow, boutique design mode with vaporwave tints):
 a. Set the patina
 b. Navigate to cart with items
 c. Verify product images have the patina-specific filter applied
 d. Toggle the image filter setting off (if available)
 e. Verify images display without the filter
**Expected Result:** Patinas with image filters apply them consistently to product images. Toggle (if available) removes the filter and shows original images.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-069: design mode components components load (lazy imports)
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. For patinas that use design mode components (design mode, experimental design mode, niceCity):
 a. Set the patina
 b. Navigate to cart
 c. Verify design mode components components from `src/layouts/{patina}/` are loaded and rendered
 d. Verify the design mode components replaces the default component (e.g., GalleriaCartItems replaces default CartItemRow layout)
 e. Check console for any lazy-load errors or chunk failures
**Expected Result:** design mode components components are lazy-loaded successfully. No chunk load errors. Patina-specific layouts replace default rendering paths.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode,experimental design mode,niceCity --fast --flow cart-only`

---

### TC-E2E-070: Patina CSS classes applied to wrapper
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. For each patina:
 a. Set the patina
 b. Inspect the DOM wrapper element
 c. Verify the patina-specific CSS class is applied (e.g., `.patina-dark`, `.design mode-dark`, `.experimental design mode`, `.nice-city`, etc.)
 d. Verify the class controls the patina's visual identity (colors, fonts, spacing)
**Expected Result:** Each patina applies its identifying CSS class to the wrapper element. This class drives the patina's visual styling via injected CSS rules.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-071: Font families load per patina
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** Google Fonts loaded in index.html
**Steps:**
1. For each patina:
 a. Set the patina
 b. Navigate to cart
 c. Inspect the computed font-family of body text
 d. Verify it matches the expected font for the patina (e.g., Inter for design mode, monospace for experimental design mode, Pacifico + Roboto Mono for boutique design mode)
 e. Verify no font fallback to system fonts (indicating a failed load)
**Expected Result:** Each patina uses its designated font family. Fonts are pre-loaded via Google Fonts in index.html (7 font families for 9 brands). No fallback to system-ui.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-072: design mode renders full flow without errors
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`design mode`
2. Load preset, navigate through cart -> checkout -> confirmation
3. Verify all three pages render without errors
4. Verify no horizontal overflow on any page
**Expected Result:** design mode patina renders the complete flow without errors.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode --personas sarah`

---

### TC-E2E-073: design mode renders full flow without errors
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`design mode`
2. Load preset, navigate through cart -> checkout -> confirmation
3. Verify all three pages render without errors
4. Verify no horizontal overflow on any page
**Expected Result:** design mode patina renders the complete flow without errors.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode --personas sarah`

---

### TC-E2E-074: design mode renders full flow without errors
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`design mode` (always dark)
2. Load preset, navigate through cart -> checkout -> confirmation
3. Verify all pages render with dark palette
4. Verify no console errors, no horizontal overflow
**Expected Result:** design mode patina renders the complete flow in always-dark mode without errors.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode --personas sarah`

---

### TC-E2E-075: design mode renders full flow without errors
**Priority:** P1
**Persona:** Sarah Mitchell
**Preconditions:** None
**Steps:**
1. Set patina to`design mode` (always dark)
2. Load preset, navigate through cart -> checkout -> confirmation
3. Verify all pages render with the design mode aesthetic
4. Verify no console errors, no horizontal overflow
**Expected Result:** design mode patina renders the complete flow in always-dark mode without errors.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas design mode --personas sarah`

---

## 6. Cross-Cutting

### TC-E2E-076: No horizontal overflow on any page
**Priority:** P0
**Persona:** Any
**Preconditions:** None
**Steps:**
1. For each page (cart, checkout, confirmation):
 a. Navigate to the page
 b. Check `document.documentElement.scrollWidth > document.documentElement.clientWidth`
 c. Verify the result is `false`
2. Repeat at mobile viewport (375px width)
3. Repeat at tablet viewport (768px width)
**Expected Result:** No page has horizontal overflow at any viewport width (375px, 768px, 1440px). All content fits within the viewport.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast` (regression check: `no-overflow`)

---

### TC-E2E-077: No console errors
**Priority:** P0
**Persona:** Any
**Preconditions:** None
**Steps:**
1. Inject a console.error collector before page load
2. Navigate through cart -> checkout -> confirmation
3. Check the error collector
4. Verify zero errors were logged
**Expected Result:** No console.error calls during normal flow navigation. Warnings are acceptable; errors are not.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast` (regression check: `no-console-errors`)

---

### TC-E2E-078: All product images load
**Priority:** P0
**Persona:** Any
**Preconditions:** Cart loaded with items
**Steps:**
1. Navigate to cart with items
2. Wait for all images to load
3. Check all `<img>` elements: `img.naturalWidth === 0 && img.complete` indicates a broken image
4. Verify zero broken images
**Expected Result:** All product images load successfully. No broken image icons. Image paths in `productImages.js` resolve to actual files on disk.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast` (regression check: `images-loaded`)

---

### TC-E2E-079: Brand switching works for all 8 brands
**Priority:** P0
**Persona:** Any
**Preconditions:** On any page
**Steps:**
1. Start on Pottery Barn
2. For each brand (williams-sonoma, west-elm, pottery-barn-kids, pottery-barn-teen, mark-and-graham, rejuvenation, green-row):
 a. Switch brand via `window.__PATINA.setBrand(brandId)`
 b. Verify the page re-renders with the new brand's identity
 c. Verify logo changes in the masthead
 d. Verify primary color updates
 e. Verify font family changes
 f. Verify no console errors after the switch
3. Switch back to pottery-barn
4. Verify PB identity is restored
**Expected Result:** Brand switching is seamless. Each brand switch updates logo, colors, fonts, navigation, and footer immediately. No stale brand artifacts remain after switching.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-080: Control Panel opens and closes
**Priority:** P1
**Persona:** Any
**Preconditions:** None
**Steps:**
1. Click the Control Panel FAB (floating action button) to open the panel
2. Verify the Control Panel sidebar slides in from the right
3. Verify the panel shows brand selector, styling mode, and settings accordions
4. Change a setting (e.g., toggle `saleMode`)
5. Verify the setting takes effect on the page immediately
6. Close the Control Panel
7. Verify the panel slides out and the FAB is visible again
**Expected Result:** Control Panel opens and closes smoothly. Settings changes are applied in real time. The panel contains all 71 settings organized in accordions.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-081: Screen IDs visible in dev mode
**Priority:** P2
**Persona:** Any
**Preconditions:** `showScreenIds` setting enabled
**Steps:**
1. Enable Screen IDs via `window.__PATINA.setSetting('showScreenIds', true)`
2. Navigate to cart
3. Verify Screen ID badges are visible on the page (small labels showing the screen's ID)
4. Navigate to checkout
5. Verify checkout Screen ID badges appear
6. Open a modal (e.g., Address Book)
7. Verify the modal has its own Screen ID badge
**Expected Result:** Every page, modal, and flyout displays its registered Screen ID when the setting is enabled. IDs match those in `src/data/screenIds.js`.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-082: Dark mode toggle via Ctrl+Shift+M
**Priority:** P1
**Persona:** Any
**Preconditions:** Patina with dark mode support (Patina or design mode)
**Steps:**
1. Set patina to Patina
2. Verify page is in light mode
3. Press Ctrl+Shift+M
4. Verify the page switches to dark mode (dark canvas, light text)
5. Press Ctrl+Shift+M again
6. Verify the page switches back to light mode
7. Set patina toToday
8. Press Ctrl+Shift+M
9. Verify nothing changes (CD does not support dark mode)
**Expected Result:** Ctrl+Shift+M toggles dark mode on patinas that support it. No effect on patinas without dark mode support. Toggle is instant with no flash of wrong colors.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --patinas polished --fast`

---

### TC-E2E-083: Device preview - mobile (375x812)
**Priority:** P1
**Persona:** Any
**Preconditions:** None
**Steps:**
1. Set device preview to mobile via `window.__PATINA.setSetting('devicePreview', 'mobile')`
2. Navigate to cart
3. Verify the page renders in a mobile device frame (375x812)
4. Verify single-column layout is applied
5. Verify no horizontal overflow within the mobile frame
6. Verify navigation collapses to mobile format (hamburger menu or simplified nav)
7. Navigate to checkout
8. Verify checkout stacks to single column
9. Navigate to confirmation
10. Verify confirmation renders in mobile layout
**Expected Result:** Mobile preview renders all pages in a 375x812 device frame. Layouts stack vertically. No content overflow. Navigation adapts to narrow viewport.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --mobile --fast`

---

### TC-E2E-084: Device preview - tablet (768x1024)
**Priority:** P1
**Persona:** Any
**Preconditions:** None
**Steps:**
1. Set device preview to tablet via `window.__PATINA.setSetting('devicePreview', 'tablet')`
2. Navigate through cart -> checkout -> confirmation
3. Verify each page renders in a tablet device frame (768x1024)
4. Verify layout adapts appropriately (may be 1-column or narrow 2-column)
5. Verify no horizontal overflow
**Expected Result:** Tablet preview renders all pages in a 768x1024 frame. Layout adapts to the intermediate viewport width. No content overflow.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --mobile --fast`

---

### TC-E2E-085: Keyboard navigation with Tab and Shift+Tab
**Priority:** P0
**Persona:** Any
**Preconditions:** On any page
**Steps:**
1. Navigate to cart with items
2. Press Tab repeatedly
3. Verify focus moves through interactive elements in logical order: links, buttons, inputs, selectors
4. Verify focus is visually indicated (focus ring or outline)
5. Press Shift+Tab
6. Verify focus moves backwards through the same elements
7. Verify no element is skipped and no focus trap occurs (outside of modals)
**Expected Result:** Tab order follows a logical reading order. Every interactive element is reachable via keyboard. Focus indicators are visible (WCAG 2.4.7).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-086: Focus trap in modals
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** Signed in, on checkout page
**Steps:**
1. Navigate to checkout
2. Open the Address Book Modal
3. Press Tab repeatedly
4. Verify focus cycles within the modal (Tab wraps from last focusable element to first)
5. Press Shift+Tab
6. Verify focus cycles backwards within the modal
7. Verify focus does NOT escape to elements behind the modal
8. Close the modal
9. Verify focus returns to the element that opened the modal
**Expected Result:** Modal focus trap (useFocusTrap hook) keeps Tab/Shift+Tab cycling within the modal. Focus never escapes to background content. On close, focus returns to the trigger element (WCAG 2.4.3).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast`

---

### TC-E2E-087: Escape key closes modals
**Priority:** P0
**Persona:** Sarah Mitchell
**Preconditions:** On checkout page with a modal open
**Steps:**
1. Navigate to checkout
2. Open any modal (Address Book, Payment, Gift Options, Legal)
3. Press Escape
4. Verify the modal closes
5. Verify focus returns to the trigger element
6. Open the modal again and close it via the X button
7. Verify the same behavior (focus return)
**Expected Result:** Escape key closes any open modal. X button closes the modal. Both methods return focus to the trigger element. This applies to all modals in the application.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast`

---

### TC-E2E-088: Skip to main content link
**Priority:** P1
**Persona:** Any
**Preconditions:** None
**Steps:**
1. Load any page
2. Press Tab once (the first Tab press on page load)
3. Verify a "Skip to main content" link becomes visible
4. Press Enter on the skip link
5. Verify focus jumps to the main content area, bypassing the navigation
**Expected Result:** Skip link is the first focusable element on every page. Activating it moves focus past the site chrome (UtilityBar, Masthead, PrimaryNav, CategoryNav) directly to the page content (WCAG 2.4.1).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-089: prefers-reduced-motion respected
**Priority:** P1
**Persona:** Any
**Preconditions:** `prefers-reduced-motion: reduce` media query active
**Steps:**
1. Set the browser to emulate `prefers-reduced-motion: reduce`
2. Navigate through cart -> checkout -> confirmation
3. Verify no CSS transitions or animations play (no flyout slide, no toast slide, no carousel scroll animation)
4. Verify all interactive elements still function (buttons click, modals open/close)
5. Verify no JavaScript animations fire (no Pineapple Explosion animation, no Reticulating Splines)
**Expected Result:** All CSS and JS animations are suppressed when `prefers-reduced-motion: reduce` is active. Functional behavior is unchanged. Only decorative motion is removed (WCAG 2.3.3).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast`

---

### TC-E2E-090: Sale Mode promotional banners
**Priority:** P1
**Persona:** Any
**Preconditions:** `saleMode` setting enabled
**Steps:**
1. Enable sale mode via `window.__PATINA.setSetting('saleMode', true)`
2. Navigate to cart
3. Verify promotional sale banner renders at the top of the page
4. Verify cart items with sale pricing show original price (strikethrough) and sale price
5. Verify the sale badge appears on eligible items
6. Disable sale mode
7. Verify the sale banner disappears and prices return to regular
**Expected Result:** Sale mode activates promotional banners and sale pricing on eligible items. Prices show both original and sale amounts. Disabling the mode removes all sale indicators.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-091: Holiday Mode delivery cutoffs
**Priority:** P1
**Persona:** Any
**Preconditions:** `holidayMode` setting enabled
**Steps:**
1. Enable holiday mode via `window.__PATINA.setSetting('holidayMode', true)`
2. Navigate to cart
3. Verify holiday urgency messaging appears (delivery cutoff dates, "Order by X for holiday delivery")
4. Navigate to checkout
5. Verify delivery estimates reflect holiday timing
6. Disable holiday mode
7. Verify holiday messaging disappears
**Expected Result:** Holiday mode adds urgency messaging about delivery cutoffs. Copy reflects real shipping timelines for holiday delivery.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-092: Donation widget
**Priority:** P2
**Persona:** Any
**Preconditions:** `donationWidget` setting enabled
**Steps:**
1. Enable donation widget via `window.__PATINA.setSetting('donationWidget', true)`
2. Navigate to cart
3. Verify the donation banner renders with brand-specific charity information
4. Verify the donation can be added to the order
5. Test all three placements: center, sidebar, checkout (via `donationPlacement` setting)
**Expected Result:** Donation widget renders with brand-specific charity data from `charities.jsx`. Widget placement varies by setting (center of cart, sidebar, or checkout page).
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast --flow cart-only`

---

### TC-E2E-093: Chat widget per-page toggles
**Priority:** P2
**Persona:** Any
**Preconditions:** Chat settings configured
**Steps:**
1. Enable `chatCart` via `window.__PATINA.setSetting('chatCart', true)`
2. Navigate to cart
3. Verify the Chat FAB (floating action button) appears
4. Click the FAB, verify the chat panel opens
5. Close the chat panel
6. Disable `chatCart`, verify FAB disappears from cart
7. Enable `chatCheckout`, navigate to checkout
8. Verify Chat FAB appears on checkout
9. Enable `chatFurnitureCheckout`, verify FAB on furniture checkout
10. Enable `chatConfirmation`, verify FAB on confirmation page
**Expected Result:** Chat widget FAB visibility is independently controlled per page via four settings. The chat panel opens with the Design Specialist chat interface and FAQ knowledge base.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast`

---

### TC-E2E-094: B2B account checkout
**Priority:** P1
**Persona:** Alex Rivera (B2B)
**Preconditions:** Signed in as B2B user
**Steps:**
1. Sign in as B2B via `window.__PATINA.signIn('alex@b2b.com')`
2. Load Living Room preset, navigate to cart
3. Verify B2B account indicator or badge is visible
4. Navigate to checkout
5. Verify B2B-specific checkout elements render (trade pricing, business address, PO number)
6. Verify B2B selective checkout checkbox appears when `b2bSelectiveCheckout` is enabled
**Expected Result:** B2B accounts see trade-specific pricing and business checkout features. B2B selective checkout allows per-item checkout selection.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas alex --patinas currentDesign`

---

### TC-E2E-095: Associate account checkout
**Priority:** P1
**Persona:** Jamie Torres (Associate)
**Preconditions:** Signed in as WSI associate
**Steps:**
1. Sign in as associate via `window.__PATINA.signIn('jamie@wsi.com')`
2. Load Living Room preset, navigate to cart
3. Verify associate discount is applied to item prices
4. Verify associate badge or tier indicator is visible
5. Navigate to checkout
6. Verify associate pricing carries through to checkout and order summary
**Expected Result:** Associate accounts see employee discount pricing. Discount applies to eligible items and is reflected in subtotals and order totals throughout the flow.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas jamie --patinas currentDesign`

---

### TC-E2E-096: fontScale brands render without overflow
**Priority:** P1
**Persona:** Olivia Chen (Mark and Graham)
**Preconditions:** Mark and Graham brand (fontScale: 1.22)
**Steps:**
1. Set brand to mark-and-graham
2. Load Gift Collection preset
3. Navigate to cart
4. Verify all text is proportionally larger (1.22x root font-size scaling)
5. Verify no text overflow or clipping in buttons, labels, or cards
6. Verify no horizontal overflow
7. Navigate to checkout
8. Verify checkout fields and labels accommodate the larger text
9. Navigate to confirmation
10. Verify confirmation page renders without layout breaks
**Expected Result:** Mark and Graham's 1.22x fontScale applies to all rem-based text. No text overflows containers. Buttons and input fields accommodate the larger text. Layout remains intact.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas olivia --brands mark-and-graham --flow full-checkout`

---

### TC-E2E-097: Personalization / monogramming flow
**Priority:** P1
**Persona:** Priya Kapoor (PBK) or Hannah Torres (PBT)
**Preconditions:** Cart loaded with personalizable items (load preset with personalization items)
**Steps:**
1. Set brand to pottery-barn-kids
2. Load Nursery preset (contains personalizable items)
3. Navigate to cart
4. Click "Personalize" on a personalizable item
5. Verify the Personalization Modal opens with 3 steps: Select Design, Edit Text + Color, Summary
6. Select a design from the available templates
7. Enter personalization text (e.g., initials or name)
8. Select a color from the brand-aware palette
9. Review the summary
10. Save the personalization
11. Verify the cart item updates to show the personalization details
**Expected Result:** Personalization Modal walks through 3 steps with 8 live web font designs. Brand-aware color palettes ensure the options match the brand identity. Saved personalization appears on the cart item.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas priya --flow cart-only`

---

### TC-E2E-098: Gift Card Modal
**Priority:** P1
**Persona:** Olivia Chen (Mark and Graham)
**Preconditions:** Cart loaded with gift card items (load "Gift Cards" preset)
**Steps:**
1. Load Gift Cards preset via `window.__PATINA.loadPreset('Gift Cards')`
2. Navigate to cart
3. Click on a gift card item to open the Gift Card Modal
4. Verify the modal supports two types: physical and eGift card
5. For eGift: verify recipient email, sender name, message fields, and delivery date calendar
6. For physical: verify mailing address fields
7. Edit the gift card details
8. Save and close the modal
9. Verify the cart item reflects the updated details
**Expected Result:** Gift Card Modal (lazy-loaded) supports both physical and eGift card editing. eGift cards include an inline calendar date picker for scheduled delivery. All fields save correctly.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas olivia --flow cart-only`

---

### TC-E2E-099: Analytics panel (digitalData)
**Priority:** P2
**Persona:** Any
**Preconditions:** Analytics panel enabled
**Steps:**
1. Open the Analytics Panel (AnalyticsPanel.jsx)
2. Verify the simulated Adobe `digitalData` object is displayed
3. Navigate through cart -> checkout -> confirmation
4. Verify analytics events are logged in the event log panel
5. Verify each page transition generates appropriate analytics events
**Expected Result:** Analytics panel displays the simulated `digitalData` layer and event log. Events fire on page transitions, button clicks, and cart modifications. Useful for analytics team demos.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --fast`

---

### TC-E2E-100: Payment error simulations
**Priority:** P2
**Persona:** Sarah Mitchell
**Preconditions:** Payment error simulation enabled
**Steps:**
1. Navigate to checkout with items
2. Trigger a "card declined" simulation
3. Verify an error message appears indicating the card was declined
4. Trigger a "CVV mismatch" simulation
5. Verify the appropriate CVV error message appears
6. Trigger an "insufficient funds" simulation
7. Verify the insufficient funds error message appears
8. Trigger a "session timeout" simulation
9. Verify the timeout recovery screen appears
**Expected Result:** Each payment error type renders a distinct, descriptive error message. The user can retry with a different card or correct the error. Session timeout shows a recovery screen.
**Automation:** `node docs/tools/patina-matrix-tests.cjs --personas sarah --patinas currentDesign`

---

## Summary

| Section | Range | Count |
|---------|-------|-------|
| Cart Page | TC-E2E-001 to TC-E2E-015 | 15 |
| Checkout Flow | TC-E2E-016 to TC-E2E-035 | 20 |
| Furniture Checkout | TC-E2E-036 to TC-E2E-045 | 10 |
| Confirmation Page | TC-E2E-046 to TC-E2E-055 | 10 |
| Patina Matrix | TC-E2E-056 to TC-E2E-075 | 20 |
| Cross-Cutting | TC-E2E-076 to TC-E2E-100 | 25 |
| **Total** | | **100** |

### Priority Distribution

| Priority | Count | Description |
|----------|-------|-------------|
| P0 | 28 | Critical path: if these fail, checkout is broken |
| P1 | 48 | Important features: significant UX impact if broken |
| P2 | 24 | Nice-to-have: polish, edge cases, dev tools |

### Running the Test Harness

```bash
# Full matrix: all 18 patinas x 16 personas
node docs/tools/patina-matrix-tests.cjs

# Smoke test: 1 persona per patina
node docs/tools/patina-matrix-tests.cjs --fast

# Single patina
node docs/tools/patina-matrix-tests.cjs --patinas polished

# Mobile viewport
node docs/tools/patina-matrix-tests.cjs --mobile --fast

# Furniture checkout flow only
node docs/tools/patina-matrix-tests.cjs --flow furniture-checkout

# Specific personas
node docs/tools/patina-matrix-tests.cjs --personas sarah,elena,alex

# Specific brands
node docs/tools/patina-matrix-tests.cjs --brands pottery-barn,west-elm
```

Output: `docs/screenshots/test-results/report.html` (browsable HTML report with screenshots)
