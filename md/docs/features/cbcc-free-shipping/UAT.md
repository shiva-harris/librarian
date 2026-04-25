# CBCC Free Shipping — UAT Test Cases

> Feature: Key Rewards Visa Free Standard Shipping (Williams-Sonoma)
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-081, PATINA-127

---

## Prerequisites

- Signed-in checkout with saved payment cards
- Williams-Sonoma brand selected (`window.__PATINA.setBrand('williams-sonoma')`)
- Cart with items that incur standard parcel shipping
- Navigate: `window.__PATINA.goTo('checkout')`

---

## Test Cases

### TC-CBCC-001: Free Shipping on WS with Key Rewards Visa

**Steps:**
1. Set brand to Williams-Sonoma.
2. Build a cart with standard ship-to-home items.
3. Navigate to checkout.
4. Select Key Rewards Visa ***6839 as payment.

**Expected:**
- Standard parcel shipping shows "FREE" in order summary.
- Shipping cost line shows $0.00 or "FREE" label.
- Order total reflects the shipping discount.

---

### TC-CBCC-002: Non-WS Brand — No Free Shipping

**Steps:**
1. Set brand to Pottery Barn (`window.__PATINA.setBrand('pottery-barn')`).
2. Same cart and checkout flow as TC-CBCC-001.
3. Select Key Rewards Visa ***6839.

**Expected:**
- Shipping shows the calculated rate (not free).
- CBCC free shipping benefit does not activate on non-WS brands.

---

### TC-CBCC-003: Non-CBCC Card — No Free Shipping

**Steps:**
1. Set brand to Williams-Sonoma.
2. Navigate to checkout.
3. Select Mastercard ***4521 (non-CBCC).

**Expected:**
- Shipping shows calculated rate.
- No free shipping benefit.

---

### TC-CBCC-004: Switch Card — Benefit Reverts

**Steps:**
1. With CBCC free shipping active (TC-CBCC-001), switch payment to Amex ***1005.

**Expected:**
- Shipping reverts to the calculated parcel rate.
- "FREE" label disappears from shipping line.
- Order total increases by the shipping amount.

---

### TC-CBCC-005: Gift Card Covers Full Order

**Steps:**
1. Set brand to Williams-Sonoma.
2. Navigate to checkout with Key Rewards Visa selected.
3. Apply a gift card that covers the entire merchandise total.

**Expected:**
- Free shipping still applies ($0 on card does not affect the benefit).
- Shipping line shows "FREE."
- The CBCC benefit is tied to card selection, not charge amount.

---

### TC-CBCC-006: White Glove Items Not Discounted

**Steps:**
1. Set brand to Williams-Sonoma.
2. Build a cart with both standard parcel and White Glove delivery items.
3. Navigate to checkout with Key Rewards Visa selected.

**Expected:**
- Standard parcel shipping shows "FREE."
- White Glove delivery fee remains at its calculated rate (not discounted).
- Total shipping = WG fee only (parcel zeroed).

---

### TC-CBCC-007: Rush Surcharge Not Discounted

**Steps:**
1. Set brand to Williams-Sonoma.
2. Enable rush shipping on an eligible order.
3. Select Key Rewards Visa.

**Expected:**
- Standard parcel shipping zeroed (free).
- Rush surcharge ($27.50) still applies.
- Total shipping = rush surcharge only.

---

### TC-CBCC-008: Split Tender — CBCC on Second Card

**Steps:**
1. Set brand to Williams-Sonoma.
2. Select a non-CBCC card as primary (Mastercard ***4521).
3. Enable split payment.
4. Select Key Rewards Visa ***6839 as second card.

**Expected:**
- Free shipping activates (CBCC detected on either card).
- Standard parcel shipping shows "FREE."

---

### TC-CBCC-009: Free Shipping Promo Takes Precedence

**Steps:**
1. Set brand to Williams-Sonoma with Key Rewards Visa selected.
2. Apply promo code `SHIP4FREE`.

**Expected:**
- All shipping zeroed (parcel + WG + doorstep).
- Promo discount supersedes CBCC discount (broader coverage).
- Removing the promo reverts to CBCC free shipping (parcel only).

---

### TC-CBCC-010: Dark Mode Rendering

**Steps:**
1. Enable dark mode.
2. Navigate to WS checkout with CBCC free shipping active.

**Expected:**
- "FREE" label readable on dark surface.
- Shipping line contrast meets WCAG AA.
- No white flashes or unreadable text in the shipping section.
