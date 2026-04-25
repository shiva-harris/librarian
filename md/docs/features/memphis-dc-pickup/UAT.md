# UAT: Memphis DC Pickup


> Feature: memphis-dc-pickup | Version: v1.0.7.9 | Created: 2026-03-29

Covers the Memphis Distribution Center pickup checkbox for eligible associates,
address override behavior, order confirmation display, and interaction with other
checkout features.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `CheckoutPage.jsx`, `ConfirmationPage.jsx`, `associateAccounts.js`
**Settings:** `memphisDcPickup` (bool, default: false)

---

## Prerequisites

All tests assume:
- Signed in as `marcus@wsi.com` (Memphis-eligible associate) unless noted
- `memphisDcPickup` toggle is **enabled** in Control Panel
- Cart has standard parcel items (no White Glove) unless noted
- Use any Quick Start preset that does NOT include furniture (e.g., "Kitchen Essentials")

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('memphisDcPickup', true)
window.__PATINA.goTo('checkout')
```

---

## 1. Checkbox Visibility

### TC-1.1: Checkbox visible for eligible associate
**Steps:**
1. Sign in as `marcus@wsi.com`
2. Enable `memphisDcPickup` in Control Panel
3. Load a cart with standard parcel items
4. Navigate to checkout

**Expected:**
- Memphis DC pickup checkbox appears above the shipping address card
- Label: "Pick up at the MEMPHIS Distribution Center" (MEMPHIS in caps)
- Subtitle: "Items shipped directly from manufacturer cannot be picked up at the distribution center"

### TC-1.2: Checkbox hidden for non-Memphis associate
**Steps:**
1. Sign in as `jamie@wsi.com` (no `memphisDcEligible` flag)
2. Enable `memphisDcPickup`
3. Navigate to checkout

**Expected:** No Memphis DC pickup checkbox anywhere on the page.

### TC-1.3: Checkbox hidden for non-associate accounts
**Steps:**
1. Sign in as any non-associate persona (e.g., `sarah.mitchell@example.com`)
2. Enable `memphisDcPickup`
3. Navigate to checkout

**Expected:** No Memphis DC pickup checkbox. Feature is associate-only.

### TC-1.4: Checkbox hidden when toggle is off
**Steps:**
1. Sign in as `marcus@wsi.com`
2. Disable `memphisDcPickup` in Control Panel
3. Navigate to checkout

**Expected:** No Memphis DC pickup checkbox despite being eligible.

### TC-1.5: Checkbox hidden when cart has White Glove items
**Steps:**
1. Sign in as `marcus@wsi.com`
2. Enable `memphisDcPickup`
3. Load a cart containing furniture with White Glove delivery (e.g., "Living Room" preset)
4. Navigate to checkout

**Expected:** No Memphis DC pickup checkbox. White Glove items are manufacturer-direct
and cannot be picked up at the DC.

---

## 2. Checkbox Behavior

### TC-2.1: Check replaces shipping address with DC address
**Steps:**
1. Navigate to checkout as Marcus (eligible, toggle on, standard cart)
2. Note the current shipping address
3. Check the Memphis DC pickup checkbox

**Expected:**
- Shipping address replaced with: Williams-Sonoma Distribution Center, 4637 Sonoma Cove, Memphis, TN 38118
- DC address displayed in the shipping section
- Previous address is no longer shown

### TC-2.2: Uncheck restores previous address
**Steps:**
1. Check the Memphis DC pickup checkbox (DC address shown)
2. Uncheck the checkbox

**Expected:**
- DC address removed
- Previous shipping address restored exactly as it was before checking

### TC-2.3: Multi-ship hidden when Memphis DC selected
**Steps:**
1. Navigate to checkout with Memphis DC eligible
2. Verify "Ship to multiple addresses" link is visible (if applicable)
3. Check Memphis DC pickup

**Expected:** Multi-ship option disappears. Memphis DC is order-level -- no per-item splitting.

### TC-2.4: Multi-ship returns when Memphis DC unchecked
**Steps:**
1. Check Memphis DC (multi-ship disappears)
2. Uncheck Memphis DC

**Expected:** Multi-ship option reappears.

### TC-2.5: Address book hidden when Memphis DC selected
**Steps:**
1. Check Memphis DC pickup
2. Look for address book selection / "Change" link

**Expected:** Address book is not accessible. The address is locked to the DC.

---

## 3. Shipping Cost

### TC-3.1: Shipping calculated for Memphis ZIP
**Steps:**
1. Check Memphis DC pickup
2. Observe the shipping cost in Order Summary

**Expected:** Shipping calculated using standard rate tables for ZIP 38118.
No special DC rate -- just whatever Memphis costs.

### TC-3.2: Shipping updates when toggling DC pickup
**Steps:**
1. Note shipping cost with home address
2. Check Memphis DC pickup
3. Note new shipping cost

**Expected:** Shipping cost may change (Memphis ZIP may be different zone than
the associate's home address). Total updates accordingly.

---

## 4. Order Confirmation

### TC-4.1: Today mode -- DC address as shipping destination
**Steps:**
1. Set styling mode to Today
2. Check Memphis DC pickup, complete checkout
3. View confirmation page

**Expected:** DC address shown as the shipping destination. No special pickup
messaging (matches production behavior).

### TC-4.2: Patina mode -- pickup label and instructions
**Steps:**
1. Set styling mode to Patina
2. Check Memphis DC pickup, complete checkout
3. View confirmation page

**Expected:**
- "Pick up at Memphis Distribution Center" label above the address
- DC address displayed
- Pickup instructions (hours, dock location, what to bring) -- Patina enhancement

---

## 5. Gift Options

### TC-5.1: Gift options available with DC pickup
**Steps:**
1. Check Memphis DC pickup
2. Look for gift options (gift message, gift wrap)

**Expected:** Gift options remain available. Associates can buy gifts and pick
them up at work -- the gift treatment is for the recipient.

---

## 6. Interaction with Other Features

### TC-6.1: Address verification skipped for DC address
**Steps:**
1. Enable `addressVerification`
2. Check Memphis DC pickup

**Expected:** No AVS modal fires for the DC address. It is a known-good address.

### TC-6.2: Rush shipping available with DC pickup
**Steps:**
1. Check Memphis DC pickup
2. Look for rush/express shipping option

**Expected:** Rush shipping is available. Can rush-ship to the DC.

### TC-6.3: Split payment works with DC pickup
**Steps:**
1. Check Memphis DC pickup
2. Enable split payment across 2 cards

**Expected:** Split payment works normally. No interaction with DC pickup.

### TC-6.4: Associate discount stacks with DC pickup
**Steps:**
1. Sign in as Marcus (associate discount auto-applied)
2. Check Memphis DC pickup
3. Review Order Summary

**Expected:** Associate discount applied to all items AND shipping goes to DC.
Both features coexist. Promo code field shows "Associate Discount" (not editable).

---

## 7. Styling Modes

### TC-7.1: Today mode rendering
**Steps:**
1. Set styling mode to Today
2. Navigate to checkout with Memphis DC eligible

**Expected:** Checkbox renders in a light gray card with flat styling, no rounded
corners, no shadows. Matches production layout.

### TC-7.2: Patina mode rendering
**Steps:**
1. Set styling mode to Patina
2. Navigate to checkout

**Expected:** Checkbox renders with Patina warm styling. Copy may use
`getPatinaCopy(DS, 'checkout.memphisDcLabel')` for patina-specific language.

### TC-7.3: Dark mode rendering
**Steps:**
1. Set Patina mode, enable dark mode (Ctrl+Shift+M)
2. Navigate to checkout

**Expected:** Memphis DC checkbox card adapts to dark palette. Text readable
against dark background. WCAG AA contrast passes.

**Variants:**
- Always-dark patinas (Neon, Wasteland): Same behavior, checkbox inherits dark styling

---

## 8. Mobile Responsiveness

### TC-8.1: Checkbox at 375px
**Steps:**
1. Set Device Preview to mobile (375px)
2. Navigate to checkout as Memphis-eligible associate

**Expected:** Checkbox card stacks cleanly. Label and subtitle wrap without
horizontal overflow. Checkbox remains tappable.

---

## 9. Atelier Copy

### TC-9.1: Patina copy keys override defaults
**Steps:**
1. Switch to an Atelier patina (e.g., Meadow)
2. Navigate to checkout as Memphis-eligible associate

**Expected:** Memphis DC label and subtitle use patina-specific copy from
`getPatinaCopy()`, not the default production strings.

### TC-9.2: Production modes show default copy
**Steps:**
1. Switch to Today
2. Navigate to checkout as Marcus

**Expected:** Default copy renders: "Pick up at the MEMPHIS Distribution Center"
with the manufacturer subtitle.

---

## 10. Control Panel

### TC-10.1: Toggle in correct section
**Steps:**
1. Open Control Panel

**Expected:** `Memphis DC Pickup` toggle appears in the appropriate section
(Checkout or Associate settings area). Default: OFF.

### TC-10.2: Toggle has no effect for non-eligible accounts
**Steps:**
1. Sign in as a non-Memphis associate
2. Enable `memphisDcPickup`

**Expected:** Toggle turns on but no checkbox appears. The toggle is a feature
gate; eligibility is per-account.
