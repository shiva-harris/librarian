# Credit Card Art — UAT Test Cases

> Feature: Brand Wordmark + Randomized Color Palette Card Art
> Status: Implemented (v0.9.99+)
> Source tickets: None (undocumented feature)

---

## Prerequisites

- Signed-in checkout (saved payment cards available)
- Navigate: `window.__PATINA.goTo('checkout')`

---

## Test Cases

### TC-CARD-001: Key Rewards Visa — Brand Co-Branding

**Steps:**
1. Navigate to checkout in Patina mode.
2. Select Key Rewards Visa ***6839 as payment.
3. Inspect the card art thumbnail in the payment section.

**Expected:**
- Card surface uses the active brand's primary color (e.g., PB = near-black #111827,
  WS = red #E81818, WE = dark charcoal #212121).
- Brand SVG wordmark logo visible in bottom-left corner (white, semi-transparent).
- "VISA" network text in bottom-right.
- EMV chip and contactless indicator visible.
- Last 4 digits "6839" displayed.

---

### TC-CARD-002: Non-CBCC Card — Palette Color

**Steps:**
1. Switch payment to Mastercard ***4521.
2. Inspect the card art.

**Expected:**
- Card uses a premium palette color (deterministic from card ID), not the brand color.
- Mastercard overlapping circles (red/orange/yellow) visible.
- Brand name as text in bottom-left (not SVG logo, since non-CBCC).
- Color is consistent — reloading produces the same color for the same card.

---

### TC-CARD-003: American Express Card

**Steps:**
1. Switch payment to Amex ***1005.
2. Inspect the card art.

**Expected:**
- Amex blue (#006FCF) gradient on the card.
- "AMERICAN EXPRESS" text in the network area.
- Card has the distinctive Amex visual treatment.

---

### TC-CARD-004: Brand Switching — CBCC Color Adapts

**Steps:**
1. Select Key Rewards Visa ***6839.
2. Switch brand to WS (red), then PB (near-black), then WE (charcoal).

**Expected:**
- Card color changes to match each brand's primary color.
- Logo wordmark updates to match the active brand.
- The card looks authentically co-branded for each WSI brand.

---

### TC-CARD-005: PaymentMethodModal Card Tiles

**Steps:**
1. Open PaymentMethodModal (click "Change" in payment section).

**Expected:**
- Each saved card displayed with its own card art thumbnail.
- Key Rewards Visa uses brand color; others use palette colors.
- Network logos visible on each card.
- Card art clearly differentiates cards in the selection list.

---

### TC-CARD-006: Confirmation Page Payment Summary

**Steps:**
1. Complete checkout (Place Order).
2. Inspect the payment summary on the confirmation page.

**Expected:**
- Card art for the selected payment card visible in the payment summary.
- Colors and branding match what was shown during checkout.

---

### TC-CARD-007: Today Mode — Card Art Hidden

**Steps:**
1. Set styling mode to Today.
2. Navigate to checkout.

**Expected:**
- No card art thumbnails visible in the payment section header.
- CSS rule `.checkout-payment-header .card-art { display: none }` hides them.
- Payment section shows text-only card information.

---

### TC-CARD-008: Deterministic Color Consistency

**Steps:**
1. Note the color of Mastercard ***4521 on checkout.
2. Navigate away and return to checkout.
3. Compare the card color.

**Expected:**
- Same card produces the same color every time.
- `getCardColor()` hash is deterministic from the card ID string.

---

### TC-CARD-009: Dark Mode — CBCC Brand Color Adaptation

**Steps:**
1. Enable dark mode.
2. Select Key Rewards Visa with PB brand (near-black primary).
3. Inspect card art.

**Expected:**
- Card surface uses `adaptedBrandColor` (warm dark tone via `getDarkBrandColor()`),
  not the raw near-black primary that would be invisible on dark backgrounds.
- Card art remains visually distinct from the dark page surface.
- Text on the card (last 4, expiry, network) remains white and readable.

---

### TC-CARD-010: Dark Mode — Non-CBCC Cards

**Steps:**
1. Enable dark mode.
2. Switch to a non-CBCC card (Mastercard, Amex).

**Expected:**
- Card palette colors are inherently visible on dark surfaces (all are medium-dark
  tones, not near-black).
- Card art renders with proper contrast.

---

### TC-CARD-011: SVG Rendering Quality

**Steps:**
1. Inspect a card art SVG at both desktop and mobile sizes.

**Expected:**
- SVG scales smoothly (vector, not raster).
- EMV chip detail visible at all sizes.
- No pixelation or rendering artifacts.
- Drop shadow renders properly.

---

### TC-CARD-012: Mobile Viewport

**Steps:**
1. Enable Device Preview (375px).
2. Navigate to checkout and PaymentMethodModal.

**Expected:**
- Card art thumbnails constrained to ~100px height on mobile.
- Modal card grid single-column on mobile.
- Card details (last 4, network logo) remain legible at smaller size.
- No overflow or clipping of the card SVG.

---

### TC-CARD-013: Error Card Visual Treatment

**Steps:**
1. Select Visa ***0002 (Update Required) or Mastercard ***9999 (Expired).
2. Inspect the card art.

**Expected:**
- Card uses red (#DC2626) color override (signals attention needed).
- Visual differentiation from healthy cards in the payment modal.
- Network logo and other elements render normally despite the red tint.

---

### TC-CARD-014: Split Payment — Two Card Arts

**Steps:**
1. Enable split payment.
2. Select different cards as primary and secondary.

**Expected:**
- Both cards show their respective card art thumbnails.
- Primary and secondary card art are visually distinct (different colors/networks).
- Both art pieces render in the payment section simultaneously.
