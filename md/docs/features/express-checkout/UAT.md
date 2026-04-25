# Express Checkout — UAT Test Cases

> Feature: Apple Pay + PayPal Third-Party Payment Buttons
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-052, PATINA-077, PATINA-078

---

## Prerequisites

- Cart with items
- Navigate: `window.__PATINA.goTo('cart')` for cart tests,
  `window.__PATINA.goTo('checkout')` for checkout tests

---

## Test Cases

### TC-EXPRESS-001: Buttons Visible on Cart Page

**Steps:**
1. Build a cart with items.
2. Navigate to the cart page.
3. Scroll to the order summary sidebar.

**Expected:**
- CHECKOUT CTA button visible at the top of the sidebar.
- Apple Pay button below the CTA with black background and Apple Pay logo.
- PayPal button below Apple Pay with yellow (#FFC439) background.
- Both buttons are always visible (not gated by `expressCheckout` setting on cart).

---

### TC-EXPRESS-002: Buttons Hidden on Checkout (Default)

**Steps:**
1. Navigate to checkout.
2. Verify `expressCheckout` setting is `false` (default).

**Expected:**
- Neither Apple Pay nor PayPal buttons appear in the checkout order summary.

---

### TC-EXPRESS-003: Buttons Visible on Checkout (Setting On)

**Steps:**
1. Open Control Panel.
2. Set `expressCheckout` to `true`.
3. Navigate to checkout.

**Expected:**
- Apple Pay and PayPal buttons appear in the checkout order summary sidebar.
- Same styling as on the cart page.

---

### TC-EXPRESS-004: Apple Pay Dark Mode

**Steps:**
1. Enable dark mode (Ctrl+Shift+M).
2. Navigate to cart page.

**Expected:**
- Apple Pay button switches to white background.
- Apple logo SVG inverted via `filter: invert(1)` to show dark logo on white.
- Button contrast is clear against the dark sidebar.

---

### TC-EXPRESS-005: PayPal Dark Mode

**Steps:**
1. Enable dark mode.
2. Navigate to cart page.

**Expected:**
- PayPal button remains yellow (#FFC439) in dark mode.
- Border changes to `#FFC439` (matching the button background).
- Text remains readable.

---

### TC-EXPRESS-006: Hover States

**Steps:**
1. Hover over the Apple Pay button.
2. Hover over the PayPal button.

**Expected:**
- Both buttons show opacity transition on hover.
- Visual feedback confirms the buttons are interactive-looking.

---

### TC-EXPRESS-007: Buttons Non-Functional

**Steps:**
1. Click the Apple Pay button.
2. Click the PayPal button.

**Expected:**
- Neither button triggers a payment flow, redirect, or modal.
- No console errors on click.
- Buttons are visual representations only in the simulation.

---

### TC-EXPRESS-008: Today Mode — Payment Tabs

**Steps:**
1. Set styling mode to Today (`window.__PATINA.setSetting('stylingMode', 'currentDesign')`).
2. Navigate to checkout.

**Expected:**
- Apple Pay, PayPal, and Affirm appear as separate payment type tabs.
- Each tab shows placeholder text ("You'll be redirected to...").
- Tab layout matches production PB/WS checkout tab pattern.

---

### TC-EXPRESS-009: Patina Mode — Header Logos

**Steps:**
1. Set styling mode to Patina.
2. Navigate to checkout.

**Expected:**
- Apple Pay, PayPal, and Affirm logos appear in the payment section header row.
- Logos are small and unobtrusive alongside the selected card display.

---

### TC-EXPRESS-010: PaymentMethodModal Options

**Steps:**
1. Open PaymentMethodModal (click "Change" on payment section).

**Expected:**
- Apple Pay and PayPal appear as options alongside saved credit cards.
- Each has appropriate branding/logo.
- Selecting either does not trigger an external flow.

---

### TC-EXPRESS-011: Mobile Viewport

**Steps:**
1. Enable Device Preview (375px).
2. Navigate to cart page.

**Expected:**
- Apple Pay and PayPal buttons stack vertically, full-width.
- No horizontal overflow.
- Button text/logos remain visible and properly sized.
- Sidebar is not sticky on mobile (buttons scroll with content).

---

### TC-EXPRESS-012: Multiple Brands

**Steps:**
1. Test cart page with PB, WS, and WE brands.

**Expected:**
- Express checkout buttons render identically across all brands.
- Button styling is brand-agnostic (Apple/PayPal branding, not WSI brand colors).
