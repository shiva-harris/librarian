# Affirm BNPL — UAT Test Cases

> Feature: Affirm Buy Now Pay Later Integration
> Status: Partial (logo/button only, no SDK integration)
> Source tickets: PATINA-079

---

## Prerequisites

- Cart with items
- Navigate: `window.__PATINA.goTo('checkout')`

---

## Test Cases

### TC-AFFIRM-001: Logo in Patina Payment Header

**Steps:**
1. Set styling mode to Patina.
2. Navigate to checkout.
3. Locate the payment section header.

**Expected:**
- Affirm logo visible in the payment section header row.
- Logo appears alongside Apple Pay and PayPal logos.
- Logo renders from `public/images/affirm.svg`.

---

### TC-AFFIRM-002: Tab in Today Mode

**Steps:**
1. Set styling mode to Today (`window.__PATINA.setSetting('stylingMode', 'currentDesign')`).
2. Navigate to checkout.
3. Locate the payment type tabs.

**Expected:**
- Affirm tab visible alongside Credit/Debit, Apple Pay, and PayPal tabs.
- Clicking the Affirm tab shows redirect placeholder text.
- No application flow or modal is triggered.

---

### TC-AFFIRM-003: Option in PaymentMethodModal

**Steps:**
1. Navigate to checkout (Patina mode).
2. Open PaymentMethodModal (click "Change" on payment section).

**Expected:**
- Affirm appears as a selectable option in the modal.
- Affirm entry has the Affirm logo.
- Selecting Affirm does not trigger an external flow.

---

### TC-AFFIRM-004: No Prequalification Flow

**Steps:**
1. Click on the Affirm option in any context (header, tab, or modal).

**Expected:**
- No Affirm application modal opens.
- No redirect to an external Affirm page.
- No monthly payment estimate is displayed.
- The interaction is visual only.

---

### TC-AFFIRM-005: Independence from Financing Choice

**Steps:**
1. Set `financingChoiceToggle` to `false`.
2. Navigate to checkout.

**Expected:**
- Affirm logo still appears in the payment header.
- Affirm tab still appears in Today mode.
- The `financingChoiceToggle` controls the CBCC financing card, not Affirm.

---

### TC-AFFIRM-006: Dark Mode Rendering

**Steps:**
1. Enable dark mode.
2. Navigate to checkout.

**Expected:**
- Affirm logo visible with adequate contrast on dark surface.
- No inversion or color change on the logo (standard brand colors).
- PaymentMethodModal tile adapts to dark mode; logo remains unchanged.

---

### TC-AFFIRM-007: Mobile Viewport

**Steps:**
1. Enable Device Preview (375px).
2. Navigate to checkout.

**Expected:**
- Affirm logo scales appropriately in the payment header.
- In Today mode, Affirm tab is full-width in the tab bar.
- No horizontal overflow or logo truncation.

---

### TC-AFFIRM-008: Multiple Brands

**Steps:**
1. Test checkout with PB, WS, and WE brands.

**Expected:**
- Affirm logo and option render identically across all brands.
- Affirm branding is consistent regardless of WSI brand selection.
