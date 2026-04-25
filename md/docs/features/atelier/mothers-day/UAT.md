# UAT: Mother's Day Patina ("I Love Mom")


> Feature: mothers-day | Version: v1.0.7.9 | Created: 2026-03-29

Covers the seasonal Mother's Day Atelier patina: visual identity, copy tone,
layout slot rendering, dark mode, WCAG compliance, and the full cart-to-confirmation
flow in the patina's warm, gift-focused voice.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `src/layouts/mothers-day/` (5 layout slots), `ds.js`, `patinaCopy.js`
**Patina ID:** `mothersday`
**Display Name:** I Love Mom

---

## Prerequisites

All tests assume:
- Patina selected via Control Panel ATELIER section or dev API
- Cart has items (use any Quick Start preset)
- Default brand: Pottery Barn unless noted

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('stylingMode', 'mothersday')
window.__PATINA.goTo('cart')
```

---

## 1. Patina Activation

### TC-1.1: Select from ATELIER section
**Steps:**
1. Open Control Panel
2. Navigate to ATELIER section
3. Select "I Love Mom" patina

**Expected:**
- Page immediately re-renders with Mother's Day visual identity
- Warm cream/blush background, dusty rose accents, warm serif headings
- Patina intro popup appears on first selection

### TC-1.2: Activate via dev API
**Steps:**
1. Run `window.__PATINA.setSetting('stylingMode', 'mothersday')`

**Expected:** Same result as Control Panel selection. Immediate re-render.

### TC-1.3: URL deep link
**Steps:**
1. Navigate to `?mode=mothersday`

**Expected:** App loads directly in the Mother's Day patina.

---

## 2. Visual Identity

### TC-2.1: Color palette
**Steps:**
1. Activate Mother's Day patina
2. Inspect the page background, card surfaces, and accent elements

**Expected:**
- Page background: warm cream/blush (#fdf6f0 range)
- Card surfaces: soft white with warm undertone (#fffaf7 range)
- Accent color: dusty rose / warm pink (#d4869c range)
- Secondary accent: soft gold (#c9a96e range)
- Text: warm charcoal (#3d2c2c), muted mauve-gray (#8a7070)
- CTA buttons: warm rose with white text
- Borders: soft pink-tinged gray

### TC-2.2: Typography
**Steps:**
1. Inspect heading fonts and body fonts

**Expected:**
- Headings: warm serif font (Cormorant Garamond, Playfair Display, or similar)
- Body: clean, warm sans-serif
- Tone is lowercase-friendly, not shouty

### TC-2.3: Visual motifs
**Steps:**
1. Browse the cart and checkout pages
2. Look for decorative elements

**Expected:**
- Subtle heart accents (not Valentine's-level)
- Soft floral touches where appropriate
- Gold accents for premium feel
- No garish or overwhelming decoration

---

## 3. Layout Slot Rendering

### TC-3.1: MothersdayCartItemRow
**Steps:**
1. Navigate to cart with items
2. Inspect cart item rows

**Expected:**
- Warm card styling with blush/cream palette
- Heart icon accent on gift-eligible items
- Soft pink sale badges
- Gold-tinted protection plan prompts
- NOT default CartItemRow rendering

### TC-3.2: MothersdayOrderSummary
**Steps:**
1. Inspect the Order Summary sidebar

**Expected:**
- Warm serif heading
- Blush background with gold accents
- Heading: "The Perfect Package" (not "Order Summary")
- Place Order button: "Send the Love" (not "Place Order")

### TC-3.3: MothersdayDeliveryGroup
**Steps:**
1. Inspect delivery group headers

**Expected:**
- Delivery type badges with floral/warm colors
- Heart motif on gift-wrapped items
- Warm date formatting

### TC-3.4: MothersdayProductCarousel
**Steps:**
1. Scroll to the product carousel section

**Expected:**
- Heading: "She'd Love These Too" or "More Ideas for Mom"
- Soft shadow cards on blush background
- Gold-accented price display

### TC-3.5: MothersdayDeliveryDetailCard (Furniture Checkout)
**Steps:**
1. Load a cart with White Glove items
2. Navigate to furniture checkout in mothersday patina

**Expected:**
- Warm delivery card with rose/gold accents
- Confidence-building copy focused on gift delivery
- NOT default DeliveryDetailCard rendering

---

## 4. Copy Tone

### TC-4.1: Cart page copy
**Steps:**
1. Navigate to cart page

**Expected:**
- Cart heading: "Gifts for Mom" (not "Shopping Cart")
- Checkout button: "Ready to Make Her Day" (not "Proceed to Checkout")
- Save for Later: "Save This Idea"
- Remove: "Not This One"

### TC-4.2: Checkout page copy
**Steps:**
1. Navigate to checkout

**Expected:**
- Delivery heading: "Deliver to Mom" (not "Ship to Home")
- Protection plan: "Protect Her Gift"
- Promo: "Have a little something extra?"
- Help: "Need gift advice?"

### TC-4.3: Confirmation page copy
**Steps:**
1. Complete checkout (Place Order)
2. View confirmation

**Expected:**
- Heading: "She's Going to Love It" (not "Order Confirmed")
- Warm, personal tone throughout

### TC-4.4: Empty cart copy
**Steps:**
1. Clear the cart
2. View empty cart state

**Expected:**
- Heading: "Start shopping for Mom"
- Rotating brand-specific headlines (warm, gift-focused)

### TC-4.5: No generic copy leaking through
**Steps:**
1. Navigate cart, checkout, and confirmation
2. Search for default strings: "Proceed to Checkout", "Order Summary",
   "Save for Later", "Place Order", "Order Confirmed"

**Expected:** None of the default strings appear. All copy replaced with
Mother's Day patina-specific language.

---

## 5. Dark Mode

### TC-5.1: Dark mode opt-in
**Steps:**
1. Activate Mother's Day patina
2. Toggle dark mode (Ctrl+Shift+M)

**Expected:**
- Page canvas: deep warm burgundy-brown (#1e1518)
- Card surfaces: dark rose-tinted (#2a1e22)
- Text: warm cream (#f5ede8), muted mauve (#c4a8a8)
- Accent: brighter rose for contrast
- CTA: rose with cream text

### TC-5.2: Light-first default
**Steps:**
1. Activate Mother's Day patina without toggling dark mode

**Expected:** Light mode is the default. The patina is light-first, not
isDarkFirst.

### TC-5.3: WCAG contrast in dark mode
**Steps:**
1. Enable dark mode
2. Inspect text contrast against dark backgrounds

**Expected:**
- Primary text (#f5ede8) on canvas (#1e1518): passes WCAG AA (4.5:1+)
- Muted text (#c4a8a8) on canvas: passes AA
- CTA button text on rose background: passes AA
- No invisible or barely-visible text

### TC-5.4: darkModeCss.js selectors present
**Steps:**
1. Enable dark mode
2. Inspect DOM for `.mothersday-dark` CSS overrides

**Expected:** `.mothersday-dark` selectors in darkModeCss.js override
Tailwind utility classes (e.g., `.text-gray-900` becomes light text on
dark backgrounds).

---

## 6. Brand Behavior

### TC-6.1: All 8 active brands render correctly
**Steps:**
1. Test Mother's Day patina with: PB, WS, WE, PBK, PBT, MG, RJ, GR

**Expected:**
- Each brand's logo renders in the Masthead
- Brand color used for CTA buttons (adapted to rose theme)
- No brand colors clashing with the blush/rose palette
- Navigation updates per brand

### TC-6.2: PB (near-black primary) stress test
**Steps:**
1. Set brand to Pottery Barn
2. View cart and checkout

**Expected:** PB's near-black (#111827) accent works with the warm rose
palette. CTA buttons legible. No contrast failures.

### TC-6.3: WS (red primary) stress test
**Steps:**
1. Set brand to Williams Sonoma
2. View cart and checkout

**Expected:** WS red does not clash with the rose/pink palette. If red
conflicts with rose, the patina should use `adaptedCtaColor` for harmony.

---

## 7. Mobile Responsiveness

### TC-7.1: Cart at 375px
**Steps:**
1. Set Device Preview to mobile (375px)
2. View cart in Mother's Day patina

**Expected:**
- Layout stacks cleanly
- Heart accents scale appropriately
- No horizontal overflow
- Product images and prices aligned

### TC-7.2: Checkout at 375px
**Steps:**
1. Mobile viewport, navigate to checkout

**Expected:** All sections stack vertically. Form fields usable. CTA buttons
full-width. No text truncation.

### TC-7.3: Product carousel at 375px
**Steps:**
1. Mobile viewport, scroll to product carousel

**Expected:** Cards scroll horizontally. "She'd Love These Too" heading
wraps cleanly (no orphan words).

---

## 8. Modals and Overlays

### TC-8.1: Address book modal in patina
**Steps:**
1. Open address book modal in Mother's Day patina

**Expected:**
- Modal background matches patina palette (blush/cream)
- Typography uses patina's serif heading font
- Copy adapts via `getPatinaCopy()` and `getPatinaTone()`

### TC-8.2: Payment modal in patina
**Steps:**
1. Open payment method modal

**Expected:** Rose/gold accents. Warm styling. No white-box-with-system-font
appearance.

### TC-8.3: Gift options modal
**Steps:**
1. Open gift options for an item

**Expected:** Gift wrap and message UI adapts to the warm, personal tone.
"Gift message" might read as "A note for Mom" or similar patina copy.

---

## 9. WCAG Compliance

### TC-9.1: Minimum font size
**Steps:**
1. Inspect the smallest text on cart and checkout pages

**Expected:** All readable text is `text-sm` (14px/0.875rem) minimum.
Only decorative labels or timestamps may use `text-xs`.

### TC-9.2: Contrast ratios in light mode
**Steps:**
1. Check primary text (#3d2c2c) on cream background (#fdf6f0)
2. Check muted text (#8a7070) on cream background
3. Check CTA button text on rose background

**Expected:**
- Primary text: 5:1+ contrast ratio
- Muted text: 4.5:1+ ratio
- CTA text: 4.5:1+ ratio
- All pass WCAG AA

### TC-9.3: Focus indicators visible
**Steps:**
1. Tab through interactive elements on checkout

**Expected:** Focus rings visible on all focusable elements. Focus ring
color has sufficient contrast against the blush/cream background.

---

## 10. Full Flow

### TC-10.1: Cart to confirmation
**Steps:**
1. Load a cart preset
2. Activate Mother's Day patina
3. Navigate: Cart -> Checkout -> Place Order -> Confirmation

**Expected:**
- Every page renders in the Mother's Day visual identity
- Copy is consistent throughout (warm, personal, gift-focused)
- No page reverts to default/production styling
- Confirmation: "She's Going to Love It"

### TC-10.2: Dark mode full flow
**Steps:**
1. Enable dark mode
2. Navigate the full flow: Cart -> Checkout -> Confirmation

**Expected:** Every page maintains the dark burgundy palette. No light-mode
pages flash during transitions. Copy and layout slots render on dark surfaces.

---

## 11. Edge Cases

### TC-11.1: Switching away and back
**Steps:**
1. Activate Mother's Day patina
2. Switch to Today
3. Switch back to Mother's Day

**Expected:** Patina re-renders correctly. No stale CSS or copy from the
previous mode.

### TC-11.2: fontScale brand (Mark & Graham)
**Steps:**
1. Set brand to Mark & Graham (fontScale 1.22x)
2. Activate Mother's Day patina

**Expected:** All text scales proportionally. No overflow, no broken buttons,
no cramped layout from the larger font size.

### TC-11.3: Empty cart in patina
**Steps:**
1. Clear the cart
2. View empty cart in Mother's Day patina

**Expected:**
- "Start shopping for Mom" heading
- Rotating brand-specific headlines render
- Product carousels use patina styling
- No generic empty cart copy
