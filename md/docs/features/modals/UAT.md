# UAT — Modals & Overlays

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs modals`
> Last generated: 2026-04-04

**Summary:** 27 test cases (P1: 6, P2: 15, P3: 6, P4: 0)

---

## Address Book Modal

### TC-MODAL-001 — Address Book modal opens showing saved addresses

**Priority:** P1
**Tags:** `smoke`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout page in Patina mode
- User is signed in (saved addresses available)

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-ADDR-LIST`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate directly to the Address Book modal | Address book modal opens with role="dialog" and shows the address list |
| 2 | Verify at least one address row is rendered | Address radio buttons visible — at least one address in the list |

**Notes:** Address book shows 100 generated addresses from src/data/addresses.js. The modal uses useFocusTrap for keyboard accessibility and closes on Escape.

---

### TC-MODAL-002 — Select address from Address Book updates checkout shipping address

**Priority:** P1
**Tags:** `smoke`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Address Book modal open
- At least two addresses visible

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-ADDR-LIST`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to address book modal | Address book open |
| 2 | Click a non-default address radio button | Selected address radio is checked |
| 3 | Click "Use This Address" or "Select" to confirm | Modal closes — selected address is applied to checkout |

---

### TC-MODAL-003 — Add new address inline from Address Book

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Address Book modal open

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-ADDR-LIST`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to address book | Address book modal open |
| 2 | Click "Add New Address" button | Inline address form appears within the modal with name field visible |

**Notes:** The inline address form (InlineAddressForm, lazy-loaded) renders inside the modal. Escape while in the form closes the form and returns to the address list, not the whole modal.

---

### TC-MODAL-004 — Address Book modal closes on Escape

**Priority:** P3
**Tags:** `regression`, `a11y`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Address Book modal open (not in add-new-address form state)

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-ADDR-LIST`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the address book modal | Address book open |
| 2 | Press Escape key | Address book modal closes on Escape — WCAG 2.1 §2.1.1 |

**Notes:** The Escape handler in AddressBookModal.jsx closes the form first (if open) then the modal on a second press. This test verifies the modal-level Escape when no inline form is active.

---

## Payment Method Modal

### TC-MODAL-005 — Payment modal opens showing saved cards

**Priority:** P1
**Tags:** `smoke`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout page in Patina mode
- User is signed in

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-PAY-DEFAULT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the payment method modal | Payment modal opens with role="dialog" — saved cards are visible |

**Notes:** PaymentMethodModal shows SAVED_CARDS from paymentCards.js (filtered to remove triggerError cards). Three saved cards are shown: Visa 6839 (Key Rewards), Mastercard 2847, Amex 5001.

---

### TC-MODAL-006 — Select credit card from Payment modal — checkout updates

**Priority:** P1
**Tags:** `smoke`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Payment modal open
- At least two saved cards visible

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-PAY-DEFAULT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to payment modal | Payment modal open |
| 2 | Select a different card radio button | Second card radio is selected |
| 3 | Click "Use This Card" to apply selection | Modal closes — selected card appears in checkout payment section |

---

### TC-MODAL-007 — Credit card art shows brand wordmark in payment modal

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Payment modal open
- Saved cards include at least one Visa (Key Rewards co-branded)

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-PAY-DEFAULT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open payment modal and inspect card art SVG | Credit card art SVG is rendered for saved cards in the payment modal |

**Notes:** CreditCardSVG (from productSvg.jsx) renders each card with network-specific color scheme. Visa Key Rewards uses the active brand color. Mastercard uses its signature red/yellow. Amex uses a green/blue palette. The wordmark is the brand logo for co-branded cards.

---

## Gift Options Modal

### TC-MODAL-008 — Gift Options modal opens

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout page in Patina mode
- Cart has gift-eligible items (not white glove, not gift cards)

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-GIFT-ITEMS`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the gift options modal | Gift options modal opens with role="dialog" |

**Notes:** GiftOptionsModal renders in "popup" renderMode by default. It contains a gift message textarea and gift wrap selection. White glove items and gift cards are not gift-eligible and are excluded from the list.

---

### TC-MODAL-009 — Enter gift message — message is saved

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Gift Options modal open

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-GIFT-ITEMS`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to gift options modal | Gift message textarea visible |
| 2 | Type a gift message into the textarea | Gift message entered in the textarea |
| 3 | Click "Save" or "Done" | Modal closes — gift message is saved to the cart state |

---

### TC-MODAL-010 — Select gift wrap — shown in order summary

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Gift Options modal open
- Cart has gift-wrap eligible items

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-GIFT-ITEMS`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to gift options modal | Gift wrap option is visible in the modal |
| 2 | Toggle gift wrap on | Gift wrap checkbox is checked |
| 3 | Save and close the modal | Gift wrap line item appears in the checkout order summary |

**Notes:** GIFT_WRAP_PRICE is defined in constants.js. The gift wrap surcharge appears as a line item in the order summary when selected.

---

## Personalization Modal

### TC-MODAL-011 — Personalization modal opens for eligible items

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has personalization-eligible item (monogram, embroidery, etc.)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Cart preset: "Personalized Gifts"
- Starting page: `cart`
- Screen ID: `MODAL-PERSONALIZATION`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate directly to the personalization modal | Personalization modal opens with role="dialog" |

**Notes:** PersonalizationModal is lazy-loaded. It opens when a user clicks "Personalize" or "Add Monogram" on an eligible item. Item types: monogrammedPillow, monogrammedFrame, embroideredTowel, etc.

---

### TC-MODAL-012 — Personalization step 1 — select design renders design options

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Personalization modal open at step 1 (Select Design)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-PERSONALIZATION`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open personalization modal and verify step 1 design grid | Step 1 "Select Design" heading or step indicator is visible |
| 2 | Verify at least one design option is rendered | Design option buttons are visible — user can pick a monogram style |

**Notes:** Step 1 shows design templates from personalizationDesigns.js. 8 live web font designs are available. Brand-specific ordering may vary.

---

### TC-MODAL-013 — Personalization step 2 — enter monogram text and select color

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Personalization modal open
- A design has been selected (step 1 complete)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-PERSONALIZATION`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open modal and proceed to step 2 by selecting a design | Personalization modal open |
| 2 | Click the first design option | Step 2 shows monogram text input field |
| 3 | Enter monogram initials | Monogram text field shows "ABC" |

---

### TC-MODAL-014 — Personalization step 3 — review and confirm shows summary

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Personalization modal — steps 1 and 2 complete

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-PERSONALIZATION`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open personalization modal | Personalization modal open |
| 2 | Navigate to step 3 (Review) — click Next through steps 1 and 2 | Step 3 review screen shows the personalization summary |

**Notes:** 3-step flow: Select Design → Enter Text + Color → Review. Step 3 shows the chosen design, text, and color in a preview before the user confirms. "Add to Cart" or "Confirm" on step 3 applies the personalization.

---

### TC-MODAL-015 — Personalization surcharge added to item line total

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with personalization-eligible items
- A personalization has been applied to at least one item

**Setup:**
- Mode: `patina`
- Cart preset: "Personalized Gifts"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the personalized gifts preset and verify surcharge appears | Personalization surcharge is visible in the item price breakdown |

**Notes:** Personalization adds a flat per-item surcharge (defined in pricing.js). The surcharge appears as a "+ $X.XX Personalization" line under the item price in CartItemRow.

---

## Gift Card Modal

### TC-MODAL-016 — Gift Card modal opens for gift card items

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has a gift card item (giftCard or physicalGiftCard itemTypeId)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-GIFT-CARD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the gift card modal | Gift card detail editor modal opens with role="dialog" |

**Notes:** GiftCardModal is lazy-loaded (GiftCardModal.jsx). It allows editing the denomination, recipient name, and message for both physical and eGift cards.

---

### TC-MODAL-017 — Physical vs eGift card toggle switches card type

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Gift card modal open

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-GIFT-CARD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open gift card modal | Gift card modal open |
| 2 | Toggle from physical to eGift card (or vice versa) | Toggling to eGift shows email delivery option; physical shows mailing address |

---

### TC-MODAL-018 — Date picker visible for eGift card delivery scheduling

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Gift card modal open
- eGift card option selected

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-GIFT-CARD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open gift card modal and switch to eGift | Gift card modal open |
| 2 | Select eGift card delivery option | Date picker (calendar or select) visible for scheduling eGift delivery |

**Notes:** eGift cards have an inline date picker for scheduling delivery. This uses the same InlineCalendar pattern as CYODD (Choose Your Own Delivery Date).

---

## Legal Modals

### TC-MODAL-019 — Terms & Conditions modal opens and is scrollable

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout page in Patina mode

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-LEGAL-TERMS`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the Terms & Conditions modal | Terms & Conditions modal opens with role="dialog" |
| 2 | Verify legal content is present and scrollable | Legal text is rendered inside the scrollable modal body |

**Notes:** LegalModal.jsx shows Terms & Conditions when modal="legal" and Privacy Policy when modal="legalPrivacy". Both are scrollable. The modal does not require acceptance — it is purely informational.

---

### TC-MODAL-020 — Privacy Policy modal opens

**Priority:** P2
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout page in Patina mode

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-LEGAL-PRIVACY`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the Privacy Policy modal | Privacy Policy modal opens with role="dialog" |

---

## Email Preview Modal

### TC-MODAL-021 — Email preview modal shows branded confirmation email

**Priority:** P3
**Tags:** `regression`, `confirmation`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Order confirmation page in Patina mode
- Order data present (use goToConfirmation API)

**Setup:**
- Mode: `patina`
- Starting page: `confirmation`
- Screen ID: `MODAL-EMAIL-PREVIEW`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the email preview modal from the confirmation page | Branded confirmation email preview modal opens |
| 2 | Verify order details are rendered in the email preview | Email preview contains order confirmation content with brand styling |

**Notes:** EmailPreviewModal is lazy-loaded. It shows a styled HTML email mockup with the active brand's colors and logo. Visible from the confirmation page via a "View Confirmation Email" link.

---

## Allstate Modal

### TC-MODAL-022 — Allstate protection plan two-panel detail modal opens

**Priority:** P3
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has furniture or Allstate-eligible item
- Allstate protection plan is available for at least one item

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-ALLSTATE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the Allstate modal | Allstate two-panel detail modal opens with role="dialog" |
| 2 | Verify both panels render (coverage overview + plan options) | Allstate branding and coverage summary visible in the two-panel layout |

**Notes:** AllstateModal.jsx (cart-page/) has a two-panel layout: left panel shows what is covered, right panel shows plan options and pricing. Eligible item categories: furniture, lighting, rugs, WS electrics.

---

## Protection Plan Modal

### TC-MODAL-023 — "What's Covered" protection plan coverage popup opens

**Priority:** P3
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has Allstate-eligible furniture or rug item
- Protection plan is offered on at least one item

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-PROTECTION-PLAN`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the protection plan "What's Covered" popup | "What's Covered" protection plan popup opens with coverage details |

**Notes:** ProtectionPlanModal.jsx (cart-page/) is the lightweight "What's Covered" popup triggered by the "What's covered?" link on a CartItemRow. Different from AllstateModal which is the full two-panel modal. Coverage data from protectionPlanData.js.

---

## Share Cart Modal

### TC-MODAL-024 — Share cart modal shows shareable link

**Priority:** P3
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has items
- Share cart feature available in Patina mode

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`
- Screen ID: `MODAL-SHARE-CART`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the share cart modal | Share cart modal opens with role="dialog" |
| 2 | Verify shareable link tab is visible | Shareable link is visible in the modal (link tab or link input) |

**Notes:** ShareCartModal has two tabs: "Share Link" (copyable URL with cart state encoded as query params) and "Share via Email" (email form). The URL is built by urlParams.js.

---

## Store Picker Flyout

### TC-MODAL-025 — Store picker flyout opens for BOPIS items

**Priority:** P3
**Tags:** `regression`, `cart`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has BOPIS (Buy Online, Pick Up In Store) eligible item
- "BOPIS" preset loaded
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Cart preset: "BOPIS"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load BOPIS preset and navigate to cart | BOPIS item visible in cart with store pickup option |
| 2 | Click "Pick Up in Store" or "Find a Store" link on the BOPIS item | Store picker flyout opens — shows nearby stores with availability |

**Notes:** StorePickerFlyout.jsx is lazy-loaded. It shows WSI brand stores in the SF Bay Area (stores.js). The flyout is a slide-in panel rather than a centered modal, but it has the same accessibility requirements: focus trap, Escape to close, role="dialog".

---

## Screen ID Smoke Tests

### TC-MODAL-026 — MODAL-SHARE-CART renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart populated, Share Cart modal open

**Setup:**
- Screen ID: `MODAL-SHARE-CART`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-SHARE-CART via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-MODAL-027 — MODAL-ONBOARDING renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Onboarding walkthrough modal open

**Setup:**
- Screen ID: `MODAL-ONBOARDING`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-ONBOARDING via goToScreenId and confirm the page renders | Page renders without console errors |

---
