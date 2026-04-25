# UAT — Order Confirmation

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs confirmation`
> Last generated: 2026-04-04

**Summary:** 17 test cases (P1: 9, P2: 4, P3: 4, P4: 0)

---

## Order Confirmation — Core

### TC-CONF-001 — Confirmation page renders with order number

**Priority:** P1
**Tags:** `smoke`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation page with mock order data | Order number is displayed on the confirmation page |

**Notes:** The order number is a critical trust signal — if absent, the customer has no reference for support. Mock order data from goToConfirmation() generates a realistic-looking order ID.

---

### TC-CONF-002 — Confirmation shows delivery-grouped items

**Priority:** P1
**Tags:** `smoke`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation page | Delivery group heading is visible — items are grouped by delivery type |
| 2 | Verify at least one item is listed under a delivery group | Product image is visible in at least one delivery group — items are rendered |

**Notes:** groupByDelivery() organizes confirmation items into DELIVERY_GROUP_ORDER (same logic as CartPage). Each group has its own heading and delivery window. White Glove items appear first.

---

### TC-CONF-003 — Confirmation shows payment summary

**Priority:** P1
**Tags:** `smoke`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation page | Order totals section with subtotal is visible on confirmation page |
| 2 | Verify payment card information is shown | Payment method (card type and last 4) is shown in the order summary |

**Notes:** The confirmation page shows a frozen payment snapshot — card type and last 4 digits from the SAVED_CARDS registry. PAYMENT_DETAILS lookup in ConfirmationPage.jsx.

---

### TC-CONF-004 — "You May Also Like" recommendations visible

**Priority:** P1
**Tags:** `smoke`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation page and look for product recommendations | "You May Also Like" product recommendation section is visible |

**Notes:** Confirmation page renders a product carousel in the sidebar using getRandomProduct() from the active brand's catalog. This is a cross-sell opportunity — absence means the sidebar failed to render.

---

## Order Confirmation — Content

### TC-CONF-005 — Furniture confirmation shows White Glove delivery details

**Priority:** P2
**Tags:** `regression`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Primary Bedroom" preset loaded (contains White Glove furniture items)
- Styling mode: Patina
- Navigated to confirmation via __PATINA.goToConfirmation()

**Setup:**
- Mode: `patina`
- Cart preset: "Primary Bedroom"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation with furniture order (White Glove items) | White Glove delivery details or label is visible on the confirmation page |

**Notes:** Furniture items in the cart show "White Glove Delivery" label in the grouped delivery section. This confirms the delivery type was preserved through the order snapshot.

---

### TC-CONF-006 — Confirmation shows estimated delivery dates

**Priority:** P2
**Tags:** `regression`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation page | Estimated delivery dates or date range is shown for at least one delivery group |

**Notes:** Delivery windows on confirmation come from the frozen order snapshot. generateDeliveryWindow() in ConfirmationPage.jsx produces these for cart-builder items. Scenario items carry their own delivery strings.

---

### TC-CONF-007 — Email confirmation preview modal opens

**Priority:** P2
**Tags:** `regression`, `checkout`, `confirmation`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation page | "Preview email" or "View confirmation email" link is visible |
| 2 | Click the email preview link | Email preview modal opens with a branded confirmation email rendering |

**Notes:** EmailPreviewModal.jsx renders a pixel-close replica of the transactional confirmation email. Brand colors, logo, and order details are included. See SCREEN-IDS.md: MODAL-EMAIL-PREVIEW.

---

### TC-CONF-008 — Key Rewards points earned summary shown

**Priority:** P2
**Tags:** `regression`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information
- Signed in as sarah.mitchell@example.com (Key Rewards Gold member)
- Order includes Key Rewards-eligible items

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation as Key Rewards member | Key Rewards points earned or loyalty summary is visible on confirmation page |

**Notes:** Key Rewards Gold members earn 5% back on purchases. getEarnRate() computes the rate based on card type. The confirmation page shows the estimated points/rewards earned from this order.

---

## Order Confirmation — Edge Cases

### TC-CONF-009 — Dark mode confirmation readable

**Priority:** P3
**Tags:** `regression`, `checkout`, `confirmation`, `dark`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information
- Dark mode is enabled

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`
- Dark mode: enabled

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation page in dark mode | No console errors on dark mode confirmation page render |
| 2 | Verify order number is visible in dark mode | Confirmation heading is readable in dark mode — no invisible-text regressions
    > *Note: Primary text on dark canvas (#1a1714) must use #f5f0eb (13.2:1). Confirm no hardcoded text-gray-900 is surviving without .patina-dark CSS override from darkModeCss.js.* |

**Notes:** Confirmation dark mode is at SCREEN-IDS.md: CONFIRMATION-PATINA-DARK. Verify WCAG 5:1 contrast ratio for all text. Payment card details, order number, and item names all need light text on dark canvas.

---

### TC-CONF-010 — Mobile confirmation layout — no overflow at 375px

**Priority:** P3
**Tags:** `regression`, `checkout`, `confirmation`, `mobile`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to confirmation page via __PATINA.goToConfirmation() with mock order data
- Styling mode: Patina
- Order data snapshot includes items, address, and payment information
- Viewport: 375px wide (mobile)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | *(Mobile only)* Load confirmation page on 375px mobile viewport | No console errors on mobile confirmation render |
| 2 | *(Mobile only)* Verify order number is still visible on mobile | Order confirmation heading is visible on mobile — no content is clipped or overflowing
    > *Note: Automated: assert document.documentElement.scrollWidth <= window.innerWidth. The two-column layout (main + sidebar) should stack vertically at 375px.* |

**Notes:** On mobile, the sidebar (recommendations, payment summary) stacks below the main content. Delivery group cards must not overflow horizontally at 375px.

---

### TC-CONF-011 — BOPIS confirmation shows store pickup details

**Priority:** P3
**Tags:** `regression`, `checkout`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "BOPIS Order" preset loaded (contains In-Store Pickup items)
- Styling mode: Patina
- Navigated to confirmation via __PATINA.goToConfirmation()

**Setup:**
- Mode: `patina`
- Cart preset: "BOPIS Order"
- Starting page: `confirmation`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation with BOPIS order items | BOPIS delivery group heading is shown on confirmation page |

**Notes:** BOPIS items appear in the "In-Store Pickup" delivery group on confirmation. The group shows the store name from the itemStoreMap (resolved during checkout when user selected a store). See StorePickerFlyout.

---

### TC-CONF-012 — Registry completion confirmation context

**Priority:** P3
**Tags:** `regression`, `checkout`, `confirmation`, `registry`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Gift Registry" preset loaded (items marked as registry gifts)
- Styling mode: Patina
- Registry Display setting: "card"
- Navigated to confirmation via __PATINA.goToConfirmation()

**Setup:**
- Mode: `patina`
- Cart preset: "Gift Registry"
- Starting page: `confirmation`
- Settings: `registryDisplay: "card"`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to confirmation with registry order | Registry context is visible on confirmation — registry items or registrant name shown |

**Notes:** Registry items carry registryName and registryOccasion from the Gift Registry preset. The confirmation page should display registry context (registrant name, occasion) for these items. RegistryCompletionBanner may also appear.

---

## Screen ID Smoke Tests

### TC-CONF-013 — CONFIRMATION-DEFAULT renders without errors

**Priority:** P1
**Tags:** `smoke`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Order placed, Patina mode active

**Setup:**
- Screen ID: `CONFIRMATION-DEFAULT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CONFIRMATION-DEFAULT via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CONF-014 — CONFIRMATION-PATINA renders without errors

**Priority:** P1
**Tags:** `smoke`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Order placed, Patina mode active

**Setup:**
- Screen ID: `CONFIRMATION-PATINA`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CONFIRMATION-PATINA via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CONF-015 — CONFIRMATION-PATINA-DARK renders without errors

**Priority:** P1
**Tags:** `smoke`, `confirmation`, `dark`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Order placed, Patina dark mode active

**Setup:**
- Screen ID: `CONFIRMATION-PATINA-DARK`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CONFIRMATION-PATINA-DARK via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CONF-016 — CONFIRMATION-TRENDY renders without errors

**Priority:** P1
**Tags:** `smoke`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Order placed, Trendy Atelier mode active

**Setup:**
- Screen ID: `CONFIRMATION-TRENDY`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CONFIRMATION-TRENDY via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-CONF-017 — CONFIRMATION-CURRENT-DESIGN renders without errors

**Priority:** P1
**Tags:** `smoke`, `confirmation`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Order placed, Today mode active

**Setup:**
- Screen ID: `CONFIRMATION-CURRENT-DESIGN`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to CONFIRMATION-CURRENT-DESIGN via goToScreenId and confirm the page renders | Page renders without console errors |

---
