# UAT — Checkout

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs checkout`
> Last generated: 2026-04-04

**Summary:** 33 test cases (P1: 13, P2: 17, P3: 3, P4: 0)

---

## Checkout Page — Loading

### TC-CHK-001 — Checkout page loads with shipping section visible

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate directly to checkout page | Shipping / address section heading is visible on checkout page |

**Notes:** The address section is the first section rendered in standard checkout. If it is absent, the page failed to load or App state was lost.

---

### TC-CHK-002 — Checkout page loads with payment section visible

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout page | Payment section heading is visible on checkout page |

**Notes:** Payment section renders below address in the standard checkout layout. Missing payment section indicates a rendering failure.

---

### TC-CHK-003 — Place Order button is visible and enabled when form is complete

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Signed-in user with saved address and saved payment card on file

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout — signed-in user has address and payment pre-selected | Place Order button is enabled — form is complete for signed-in user |

**Notes:** A signed-in user with saved address and card should reach checkout with the Place Order button immediately enabled. If the button is disabled, address or payment state was lost.

---

## Checkout Page — Guest Flow

### TC-CHK-004 — Guest checkout — enter address and place order

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Patina
- Not signed in (guest state)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Guest checkout form visible (InlineAddressForm rendered)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Fill in first name field | First name field shows "Jane" |
| 2 | Fill in last name field | Last name field shows "Doe" |
| 3 | Fill in street address | Address field shows "123 Main St" |
| 4 | Click Place Order button | Confirmation page or order confirmation message is shown after placing order |

**Notes:** Guest checkout auto-fills address form fields. In Patina, address verification (AVS) may intercept before order is placed — this test assumes AVS is off or address passes.

---

## Checkout Page — Signed-In Flow

### TC-CHK-005 — Signed-in checkout — select saved address and place order

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Verify saved address is pre-selected in the address section | A saved address city is shown — signed-in user has a pre-selected address |
| 2 | Click Place Order button | Confirmation page renders after order is placed successfully |

**Notes:** Signed-in users have a saved default address pre-selected. The Place Order button should be enabled immediately without further address entry.

---

## Checkout Page — Order Summary

### TC-CHK-006 — Order summary sidebar shows correct totals

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout and verify order summary sidebar is present | Order summary sidebar shows subtotal line |
| 2 | Verify estimated total is visible in the summary | Estimated Total line is visible in the checkout sidebar |

**Notes:** The order summary sidebar renders to the right of the main checkout content at 1440px. On mobile it collapses to top or bottom. This test runs at desktop width.

---

## Checkout Page — Address Section

### TC-CHK-007 — Address form shows all required fields

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Patina
- Not signed in (guest state)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Guest state — inline address form is rendered

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout in guest state | First Name field is visible in the inline address form |
| 2 | Verify Last Name field is present | Last Name field is visible |
| 3 | Verify Street Address field is present | Street address field is visible |
| 4 | Verify City, State, and ZIP fields are present | City field is visible in address form
    > *Note: State is typically a select/dropdown and ZIP is a textbox. All three must be present for a complete address.* |

**Notes:** Guest checkout renders InlineAddressForm with fields: First Name, Last Name, Address Line 1, Address Line 2 (optional), City, State, ZIP, Phone. All required fields must be present.

---

### TC-CHK-008 — Address book modal opens when clicking "Change address"

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Signed-in user — "Change address" or "Change" link is visible next to default address

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout as signed-in user | "Change address" button or link is visible next to selected address |
| 2 | Click "Change address" to open address book | Address book modal opens showing saved addresses |

**Notes:** Signed-in users see their default address pre-selected with a "Change" link. Clicking it opens AddressBookModal (100 synthetic addresses). See SCREEN-IDS.md: MODAL-ADDR-LIST.

---

### TC-CHK-009 — Select address from address book

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Address book modal is open (use TC-CHK-008 as prerequisite)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open address book by clicking "Change address" | Address book modal is open |
| 2 | Click the second address option (to select a different address) | Second address radio is selected |
| 3 | Click "Select" or "Use this address" to confirm | Address book modal closes after selection |

**Notes:** Address book contains 100 synthetic addresses generated by generateRandomAddresses(). Selecting one updates the shipping address in checkout state.

---

### TC-CHK-010 — Multi-ship — toggle multi-ship mode

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Multi-ship setting is ON in Control Panel
- Cart has at least two items

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`
- Settings: `multiShip: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout with multi-ship enabled | Multi-ship option or panel heading is visible in the address section |
| 2 | Click the multi-ship link or button to expand per-item address assignment | Multi-ship panel expands showing per-item address assignment UI |

**Notes:** Multi-ship (MultiShipPanel.jsx) lets users assign different shipping addresses to individual cart items. Enabled via Control Panel "Multi-ship" toggle.

---

### TC-CHK-011 — Add new address inline in checkout

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout as signed-in user | Address section is visible |
| 2 | Click "Add new address" or "+ New Address" | Inline address form appears with First Name field |

**Notes:** Signed-in users can add a new address directly in checkout without going to the address book. The InlineAddressForm component renders in place.

---

## Checkout Page — Address Verification

### TC-CHK-012 — Address verification — close-match modal appears on submit

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Patina
- Not signed in (guest state)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Address Verification setting is ON
- Guest user — inline address form is visible

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`
- Settings: `addressVerification: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Fill address form with an address that triggers AVS close-match (e.g., "123 Main St") | Address field shows the entered value |
| 2 | Submit the address by clicking Continue or Place Order | AVS close-match modal appears with a suggested address correction |

**Notes:** AVS (Address Verification System) simulation is in src/utils/addressVerification.js. "123 Main St" triggers a close-match response. The modal offers the corrected address to accept or keep original. See setting: addressVerification.

---

### TC-CHK-013 — Address verification — not-found modal appears on bad address

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Patina
- Not signed in (guest state)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Address Verification setting is ON
- Guest user — inline address form is visible

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`
- Settings: `addressVerification: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Fill address with a value that triggers AVS not-found (e.g., "999 Fake Rd") | Address field shows the entered value |
| 2 | Submit the address | AVS not-found modal appears indicating the address could not be verified |

**Notes:** AVS not-found fires when the entered address does not match any known address pattern. The modal prompts the user to re-enter or confirm override.

---

## Checkout Page — Payment Section

### TC-CHK-014 — Payment method modal opens

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Signed-in user with saved payment cards

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout as signed-in user | Payment section is visible |
| 2 | Click "Change payment" or payment method name to open modal | Payment method modal opens showing saved credit cards |

**Notes:** PaymentMethodModal.jsx opens when user clicks the payment change link. Signed-in users see their saved cards. See SCREEN-IDS.md: MODAL-PAY-DEFAULT.

---

### TC-CHK-015 — Select saved credit card from payment modal

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Payment method modal is open

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open payment modal | Payment modal is open |
| 2 | Select the second saved card | Second card radio is selected |
| 3 | Click "Use this card" or "Select" to confirm | Payment modal closes after card selection |

**Notes:** Selecting a card updates the displayed payment method in the checkout summary. The modal closes on confirmation.

---

### TC-CHK-016 — Split payment — add second card

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Split Payment feature is enabled in Control Panel

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`
- Settings: `splitPayment: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout with split payment enabled | "Split across 2 cards" link or option is visible in payment section |
| 2 | Click the split payment link | Split payment UI expands to show a second card selection |

**Notes:** Split payment lets users divide order total across 2 cards. CBCC/PLCC is always authorized last. If either card is a Key Rewards CBCC, the order earns at 5% Gold rate.

---

### TC-CHK-017 — Key Rewards enrollment widget visible for eligible users

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Patina
- User is not enrolled in Key Rewards (or is a guest)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout | Key Rewards enrollment prompt or badge is visible in the payment section |

**Notes:** KeyRewardsEnrollment.jsx renders in the payment section for users who are eligible but not enrolled. It prompts for a phone number to enroll during checkout.

---

### TC-CHK-018 — Financing option appears for orders over $750

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Primary Bedroom" preset (high-value furniture items)
- Order subtotal is over $750
- Financing Choice feature is enabled
- Signed in as sarah.mitchell@example.com

**Setup:**
- Mode: `patina`
- Cart preset: "Primary Bedroom"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`
- Settings: `financingChoice: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout with high-value furniture cart | Financing option card is visible — order qualifies at $750+ threshold |

**Notes:** Financing choice (isFinancingEligible) appears when order total >= $750 and the user has a Key Rewards card. Offers 0% APR for 12 months vs 5% rewards. See paymentCards.js: isFinancingEligible().

---

## Checkout Page — Express Checkout

### TC-CHK-019 — Express checkout — Apple Pay button visible

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout and look for express checkout options | Apple Pay or express checkout button is visible in order summary
    > *Note: Apple Pay logo and PayPal button appear in the order summary sidebar. These are visual-only in Patina — no actual payment processing.* |

**Notes:** Express checkout (Apple Pay + PayPal) appears in the order summary sidebar above the Place Order button. Patina renders the buttons as visual demos.

---

## Checkout Page — Order Options

### TC-CHK-020 — Gift options — open gift message modal

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout | Gift options section or button is visible in checkout |
| 2 | Click the Gift Options button | Gift options modal opens with gift message and/or wrap options |

**Notes:** GiftOptionsModal.jsx shows a gift message textarea and gift wrap options. The button label varies by brand. See SCREEN-IDS.md: MODAL-GIFT-ITEMS.

---

### TC-CHK-021 — Rush shipping — next-day option appears and adds surcharge

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Kitchen Essentials" preset (parcel-eligible items)
- Rush Shipping feature is enabled
- All cart items are next-day eligible (no White Glove, no backorder)
- Signed in as sarah.mitchell@example.com

**Setup:**
- Mode: `patina`
- Cart preset: "Kitchen Essentials"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`
- Settings: `rushShipping: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout with rush-eligible cart and setting enabled | Rush / next-day shipping option is visible in checkout |
| 2 | Click the rush shipping option | $27.50 next-day surcharge is added to the order summary |

**Notes:** Rush/next-day shipping adds a $27.50 surcharge (NEXT_DAY_SURCHARGE constant). Eligibility is checked via getNextDayEligibility() — White Glove items, backorders, and perishables block it.

---

### TC-CHK-022 — Promo code applied in checkout

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout and find the promo code input | Promo code input field is visible in checkout |
| 2 | Enter valid promo code "SAVE10" | Promo code field shows "SAVE10" |
| 3 | Click Apply | Discount is reflected in the order summary |

**Notes:** Promo codes in checkout work the same as cart. SAVE10 applies 10% off. Code dictionary is in src/data/promoCodes.js.

---

### TC-CHK-023 — SMS settings panel toggle

**Priority:** P2
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout and find SMS notification option | SMS notification option is visible in checkout |
| 2 | Click to expand or toggle SMS settings | SMS opt-in checkbox is checked |

**Notes:** SMSSettingsPanel.jsx renders a checkbox and phone entry for shipping update text notifications. The checkbox state persists through checkout.

---

## Checkout Page — Error States

### TC-CHK-024 — Place Order fails with server error — recovery screen shown

**Priority:** P3
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Server Error simulation is enabled in Control Panel

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`
- Settings: `serverError: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout with server error simulation enabled | Place Order button is visible |
| 2 | Click Place Order — server error simulation fires | Server error recovery screen or error message is shown |

**Notes:** Server error simulation (serverError setting) fires a 500-like error on Place Order click. The checkout should show a recovery message with a retry option instead of a blank/broken state.

---

### TC-CHK-025 — Card declined error appears

**Priority:** P3
**Tags:** `regression`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset (furniture + parcel items)
- Styling mode: Patina
- Signed in as sarah.mitchell@example.com (Key Rewards Gold)
- Navigated directly to checkout page via __PATINA.goTo("checkout")
- Payment error simulation set to "declined" in Control Panel
- Card ending in DECLINE_LAST4 is selected as payment method

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`
- Settings: `paymentError: "declined"`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout with card decline simulation active | Checkout is loaded and Place Order button is visible |
| 2 | Click Place Order — card decline error fires | Card declined error message appears inline or as a banner |

**Notes:** Payment error simulations fire based on the paymentError control panel setting. "declined" triggers a card decline error. DECLINE_LAST4 is a specific test card number that always declines.

---

## Checkout Page — Sign-In Gate

### TC-CHK-026 — Checkout sign-in gate shows for guest users

**Priority:** P3
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Current Design (Today)
- Not signed in — guest user triggers sign-in gate

**Setup:**
- Mode: `currentDesign`
- Cart preset: "Living Room"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout as guest in Current Design mode | Sign-in gate is shown — user can sign in or continue as guest |

**Notes:** CheckoutSignInGate.jsx renders a modal or flyout when an unauthenticated user navigates to checkout. It offers sign-in, create account, and guest checkout options. Screen ID: MODAL-CHECKOUT-GATE.

---

## Screen ID Smoke Tests

### TC-CHK-027 — CHECKOUT-DEFAULT renders without errors

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart with standard items, Patina mode active

**Setup:**
- Screen ID: `CHECKOUT-DEFAULT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CHECKOUT-DEFAULT via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CHK-028 — CHECKOUT-PATINA renders without errors

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Patina mode active, checkout page

**Setup:**
- Screen ID: `CHECKOUT-PATINA`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CHECKOUT-PATINA via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CHK-029 — CHECKOUT-PATINA-DARK renders without errors

**Priority:** P1
**Tags:** `smoke`, `checkout`, `dark`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Patina mode + dark mode active, checkout page

**Setup:**
- Screen ID: `CHECKOUT-PATINA-DARK`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CHECKOUT-PATINA-DARK via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CHK-030 — CHECKOUT-TRENDY renders without errors

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Trendy Atelier mode active, checkout page

**Setup:**
- Screen ID: `CHECKOUT-TRENDY`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CHECKOUT-TRENDY via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CHK-031 — CHECKOUT-CURRENT-DESIGN renders without errors

**Priority:** P1
**Tags:** `smoke`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Today mode active, checkout page

**Setup:**
- Screen ID: `CHECKOUT-CURRENT-DESIGN`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CHECKOUT-CURRENT-DESIGN via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CHK-032 — FLYOUT-MULTISHIP renders without errors

**Priority:** P1
**Tags:** `smoke`, `flyout`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Multi-ship panel open in checkout

**Setup:**
- Screen ID: `FLYOUT-MULTISHIP`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to FLYOUT-MULTISHIP via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CHK-033 — FLYOUT-SMS-DEFAULT renders without errors

**Priority:** P1
**Tags:** `smoke`, `flyout`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- SMS notification settings panel open in checkout

**Setup:**
- Screen ID: `FLYOUT-SMS-DEFAULT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to FLYOUT-SMS-DEFAULT via goToScreenId and confirm the page renders | Page renders without console errors |

---
