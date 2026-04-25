# UAT — Accessibility

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs accessibility`
> Last generated: 2026-04-04

**Summary:** 23 test cases (P1: 5, P2: 16, P3: 2, P4: 0)

---

## Keyboard Navigation

### TC-A11Y-001 — Cart page Tab order follows logical reading order

**Priority:** P1
**Tags:** `smoke`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise
- Page fully loaded with at least one cart item

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | Cart page heading is visible |
| 2 | Press Tab to move focus to the first interactive element | A visible element receives focus after first Tab press |
| 3 | Press Tab several more times to advance through focusable elements | Focus advances to a different element — Tab moves through the page
    > *Note: Automated: assert that document.activeElement changes with each Tab press and that tabIndex order matches visual DOM order (top-to-bottom, left-to-right).* |

---

### TC-A11Y-002 — Checkout page Tab order: address form → payment section → submit

**Priority:** P1
**Tags:** `smoke`, `a11y`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Navigated to checkout page (guest state)
- Styling mode: Patina

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout page | Checkout page is loaded |
| 2 | Tab into the address section — first field should be First Name | First focusable element in checkout receives focus
    > *Note: Address fields come before payment fields in the DOM. Tab should reach address inputs before payment inputs.* |
| 3 | Verify Place Order button is reachable via Tab (without using mouse) | Place Order button is present and will be reachable via sequential Tab
    > *Note: Full automated check: Tab through the entire form and assert that role=button[name=Place Order] eventually receives focus.* |

---

### TC-A11Y-003 — Shift+Tab moves focus backwards through the page

**Priority:** P1
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart and Tab twice to move focus forward | Cart page loaded |
| 2 | Tab forward two steps to establish a non-first focused element | Focus moved forward |
| 3 | Press Shift+Tab to move focus backwards | A different element is focused — Shift+Tab reversed the direction
    > *Note: Automated: record activeElement before and after Shift+Tab; assert they differ and the new element is earlier in DOM order.* |

---

### TC-A11Y-004 — Enter key activates a focused button

**Priority:** P1
**Tags:** `smoke`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | Cart loaded with qty stepper buttons visible |
| 2 | Tab to the "Increase quantity" button | A button receives focus |
| 3 | Press Enter to activate the focused button | No console errors — Enter key activation triggers the button's action without errors
    > *Note: Enter must activate buttons per WCAG 2.1 SC 2.1.1. Test verifies no errors thrown and an observable side effect occurs (qty increments).* |

---

### TC-A11Y-005 — Space key toggles a focused checkbox

**Priority:** P1
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise
- At least one item with a "Send as a gift" or protection plan checkbox

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | A checkbox is visible on the cart page |
| 2 | Focus the gift or protection plan checkbox via Tab navigation | An element has focus |
| 3 | Press Space to toggle the checkbox | No errors — Space key toggles the focused checkbox
    > *Note: Automated: assert checkbox checked state changes after Space press. WCAG 2.1 SC 2.1.1.* |

---

## Color Contrast

### TC-A11Y-006 — Cart page: primary text contrast ≥ 4.5:1 in light mode

**Priority:** P2
**Tags:** `smoke`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Patina (light mode — dark mode NOT enabled)
- Brand: Pottery Barn

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page in Patina light mode | Cart page loaded in light mode |
| 2 | Verify primary text color achieves at least 4.5:1 contrast ratio against the page background | No WCAG contrast failures: primary text (#1a1714 or equivalent dark color) on white/warm canvas achieves ≥ 4.5:1 (typically > 12:1)
    > *Note: Automated: use page.evaluate to compute getComputedStyle().color on the first cart item name element and calculate contrast ratio against its background. Assert ratio ≥ 4.5. WCAG SC 1.4.3.* |

---

### TC-A11Y-007 — Cart page: primary text contrast ≥ 4.5:1 in Patina dark mode

**Priority:** P2
**Tags:** `smoke`, `a11y`, `cart`, `dark`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Styling mode: Patina WITH dark mode enabled (Ctrl+Shift+M)
- Brand: Pottery Barn

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`
- Dark mode: enabled

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page in Patina dark mode | Cart page loaded in dark mode |
| 2 | Verify primary text (#f5f0eb) contrast against dark canvas (#1a1714) is ≥ 4.5:1 | No contrast failures: #f5f0eb on #1a1714 achieves 13.2:1 — well above WCAG AA minimum
    > *Note: Automated: compute contrast ratio of primary text color vs page background in dark mode. WCAG 1.4.3 threshold is 4.5:1. Patina dark palette targets 13.2:1 for primary text.* |

---

### TC-A11Y-008 — CTA button: white text readable on Pottery Barn near-black (#111827) background

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Brand: Pottery Barn (primaryColor #111827)
- Styling mode: Patina
- Cart has items (CTA button visible in order summary)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page with Pottery Barn brand active | CTA button is visible in the order summary |
| 2 | Verify CTA button text color achieves ≥ 4.5:1 contrast on the brand color background | White (#ffffff) text on PB near-black (#111827) achieves 18.1:1 — passes WCAG AA and AAA
    > *Note: Automated: getComputedStyle on the CTA button — check color vs backgroundColor. PB #111827 background with white text = 18.1:1 ratio. WCAG SC 1.4.3.* |

---

### TC-A11Y-009 — Sale price: red text readable against white cart background

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with items
- Sale Mode enabled (settings → Sale Mode = on)
- At least one item showing a sale/markdown price in red

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`
- Settings: `saleMode: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Enable Sale Mode and navigate to cart | Sale indicators visible on cart items |
| 2 | Verify sale price red text achieves ≥ 4.5:1 contrast on white/warm background | Sale price text meets 4.5:1 minimum — discount reds used in Patina (#b91c1c or equivalent) pass on white backgrounds
    > *Note: Automated: find elements with red-ish computed color and assert contrast vs background. Avoid text-red-600 (#dc2626) in dark mode — ratio is only 3.2:1. WCAG SC 1.4.3.* |

---

### TC-A11Y-010 — Muted text (delivery info, SKU) meets 4.5:1 in light mode

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | Muted/secondary text is visible (delivery lines, SKUs) |
| 2 | Verify muted text elements (gray-500 range) achieve ≥ 4.5:1 on their backgrounds | Secondary text color meets WCAG AA 4.5:1 minimum — Tailwind gray-600 (#4b5563) on white achieves 7.1:1
    > *Note: Automated: query all elements with muted text classes and assert each achieves 4.5:1. gray-500 (#6b7280) on white = 4.6:1 — just passes. gray-400 (#9ca3af) = 2.9:1 — fails. Only use gray-400 for decorative elements. WCAG SC 1.4.3.* |

---

## ARIA Live Regions

### TC-A11Y-011 — Qty change announced via aria-live="polite"

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart with items | Qty stepper is visible |
| 2 | Click the "Increase quantity" button on the first item | An aria-live region exists on the page to announce qty changes to screen readers
    > *Note: Automated: assert presence of [aria-live="polite"] element and that its text content updates after qty change. Screen readers read aria-live content automatically. WCAG SC 4.1.3.* |

---

### TC-A11Y-012 — Cart total updates announced when quantity changes

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | Order summary with totals is visible |
| 2 | Change quantity on the first item by clicking "Increase quantity" | Updated total is visible after qty change
    > *Note: Automated: verify that the order summary total element has aria-live="polite" or is contained within one, so screen readers announce the recalculated total. WCAG SC 4.1.3.* |

---

### TC-A11Y-013 — Error messages delivered via aria-live="assertive"

**Priority:** P2
**Tags:** `regression`, `a11y`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to checkout page
- Payment section visible

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout | Checkout page loaded |
| 2 | Trigger a payment error via the error simulation setting | Error is surfaced via aria-live="assertive" or role="alert" so screen readers announce it immediately
    > *Note: Errors must use aria-live="assertive" (not "polite") so they interrupt the screen reader immediately. WCAG SC 4.1.3.* |

---

### TC-A11Y-014 — Form validation errors announced on submit attempt

**Priority:** P2
**Tags:** `regression`, `a11y`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Navigated to checkout in guest mode (no address entered)
- Styling mode: Current Design (guest inline form visible)

**Setup:**
- Brand: `pottery-barn`
- Mode: `currentDesign`
- Cart preset: "Living Room"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout page as guest with empty address form | Guest address form is visible with empty fields |
| 2 | Click Place Order without filling in required fields | Validation errors appear in ARIA live regions or alert roles so screen readers announce them
    > *Note: WCAG SC 3.3.1 (Error Identification): all input errors identified to user. SC 4.1.3: status messages delivered programmatically. Errors must be associated with their fields via aria-describedby.* |

---

## Focus Management

### TC-A11Y-015 — Modal open: focus moves into the modal

**Priority:** P2
**Tags:** `smoke`, `a11y`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Signed in as Sarah Mitchell
- Cart with Living Room preset
- Checkout page loaded

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout page (signed in) | Checkout loaded |
| 2 | Open the Address Book modal by clicking "Change Address" or "Choose from Address Book" | Address Book modal is open |
| 3 | Verify focus moved into the modal (not behind it) | Active focus is inside the modal dialog — not on the page behind it
    > *Note: WCAG SC 2.4.3 (Focus Order): focus must move into the modal when it opens. Not doing so forces screen reader users to Tab through the entire page to find the modal. Automated: assert document.querySelector("[role=dialog]").contains(document.activeElement).* |

---

### TC-A11Y-016 — Modal close: focus returns to the trigger element

**Priority:** P2
**Tags:** `smoke`, `a11y`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Signed in as Sarah Mitchell
- Checkout page loaded with address book accessible

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Signed in as: `sarah.mitchell@example.com`
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout page | Trigger button for address book is visible |
| 2 | Open the Address Book modal | Modal is open |
| 3 | Close the modal with Escape | Modal is closed |
| 4 | Verify focus has returned to the button that opened the modal | Focus is back on the trigger button — not lost on the body
    > *Note: WCAG SC 2.4.3. Returning focus to the trigger is mandatory. Users who opened the modal via keyboard should be able to continue from where they were. Automated: record document.activeElement id before modal opens, then assert same element is focused after close.* |

---

### TC-A11Y-017 — NLA flyout open: focus moves into the flyout panel

**Priority:** P2
**Tags:** `regression`, `a11y`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded
- Cart has items with NLA availability
- Styling mode: Patina

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the NLA scenario | Flyout trigger button is visible after scenario loads |
| 2 | Click the flyout trigger button to open the NLA resolution flyout | Flyout panel is visible |
| 3 | Verify focus is now inside the flyout panel | Active focus is inside the flyout — not on the page behind it
    > *Note: WCAG SC 2.4.3. Same principle as modal: flyout open must move focus into the panel. Automated: assert flyout container contains document.activeElement.* |

---

### TC-A11Y-018 — NLA flyout close: focus returns to the trigger element

**Priority:** P2
**Tags:** `regression`, `a11y`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded
- NLA flyout is open

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the NLA flyout | Scenario loaded with flyout trigger |
| 2 | Click to open the flyout | Flyout is open |
| 3 | Close the flyout using its close/dismiss button | Flyout is closed |
| 4 | Verify focus returned to the trigger button | Focus is back on the button that opened the flyout
    > *Note: WCAG SC 2.4.3. Focus return is mandatory for overlays. If the trigger is no longer in the DOM after flyout close, focus should go to a logical nearby element.* |

---

## Screen Reader Semantics

### TC-A11Y-019 — Product images have meaningful alt text (not empty, not filename)

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page with product images visible | Product images are visible in the cart |
| 2 | Verify all product images have non-empty, non-filename alt text | No images have empty alt="" (unless decorative) or raw filename alt text like "product-123.jpg". All cart item images describe the product.
    > *Note: Automated: query all img elements; for each, assert alt is not empty string (unless aria-hidden=true), not a URL, and not a bare filename. WCAG SC 1.1.1.* |

---

### TC-A11Y-020 — Prices formatted for screen readers (not split across spans without labels)

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Living Room" preset
- Brand: Pottery Barn
- Styling mode: Patina
- Desktop viewport (1440px) unless noted otherwise

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | Prices are visible on cart items |
| 2 | Verify price elements read coherently to screen readers | Price text is not split across invisible spans that screen readers would read as separate characters (e.g., "$" + "1" + "," + "2" + "3" + "4"). The price renders as a complete, readable string.
    > *Note: Automated: for each price element, read its aria-label or textContent as a screen reader would (concatenating child text nodes). Assert the result is a recognizable price string like "$1,234.00". WCAG SC 1.3.1.* |

---

### TC-A11Y-021 — Cart item count in masthead is accessible to screen readers

**Priority:** P2
**Tags:** `regression`, `a11y`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has at least 3 items
- Masthead is visible with cart icon

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page with items loaded | Cart button/icon is visible in the masthead |
| 2 | Verify cart icon has an accessible label announcing item count | Cart button accessible name includes item count (e.g., "3 items in cart") so screen reader users know the count without clicking
    > *Note: Automated: get accessible name of the cart masthead button via button.getAttribute("aria-label") or role=button computed accessible name. Assert it contains a number and the word "item". WCAG SC 4.1.2.* |

---

## Mobile Accessibility

### TC-A11Y-022 — Mobile: all interactive elements meet 44×44px touch target minimum

**Priority:** P3
**Tags:** `regression`, `a11y`, `mobile`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with items
- Viewport: 375px wide (mobile)
- Styling mode: Patina

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | *(Mobile only)* Load cart page on a 375px mobile viewport | Cart loaded on mobile viewport with interactive elements visible |
| 2 | *(Mobile only)* Verify qty stepper buttons, remove buttons, and CTAs all have ≥ 44px width and height | All primary interactive elements have a touch target of at least 44×44px on mobile, meeting WCAG 2.5.5 (AAA) and Apple/Google guidelines
    > *Note: Automated: query all button elements and assert getBoundingClientRect().width >= 44 and .height >= 44. Focus on qty stepper ± buttons (most likely to fail at small sizes). WCAG SC 2.5.5.* |

---

### TC-A11Y-023 — Pinch-zoom not disabled (no user-scalable=no in viewport meta)

**Priority:** P3
**Tags:** `smoke`, `a11y`, `mobile`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Any page loaded
- Inspect viewport meta tag in index.html

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load any page | Page loaded |
| 2 | Check viewport meta tag for user-scalable=no or maximum-scale=1 | The viewport meta tag does NOT contain "user-scalable=no" or "maximum-scale=1". Pinch-zoom must remain enabled for low-vision users.
    > *Note: Automated: page.evaluate(() => document.querySelector("meta[name=viewport]").content). Assert the content string does not include "user-scalable=no" or "maximum-scale=1". WCAG SC 1.4.4 (Resize Text).* |

---
