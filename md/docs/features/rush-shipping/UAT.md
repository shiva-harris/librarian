# Rush Shipping — UAT Test Cases

> Feature: rush-shipping | Source: PATINA-085, PATINA-126 | Status: Done

---

## Prerequisites

- Ensure `rushShippingToggle` is `true` (default) in the Control Panel.
- Load a cart with only parcel ship-to-home items (no furniture, no perishables, no BOPIS).
  Use Cart Builder Quick Start preset "Candles & Decor" or similar all-parcel preset.
- Navigate to checkout.

---

## Test Cases

### TC-001: Rush Option Visible — All Eligible

1. Load a cart with only ship-to-home parcel items.
2. Navigate to checkout.
3. **Expected:** Shipping speed selector appears in the shipping section with two options:
   Standard and Next-Day Rush. Both are selectable.

### TC-002: Rush Option Hidden — White Glove Blocker

1. Load a cart that includes a White Glove furniture item (use "Living Room" preset).
2. Navigate to checkout.
3. **Expected:** Shipping speed selector is not rendered. No trace of rush shipping in
   the UI. Standard shipping is applied automatically.

### TC-003: Rush Option Hidden — Perishable Blocker

1. Load a WS cart with perishable food items.
2. Navigate to checkout.
3. **Expected:** Shipping speed section hidden. Perishable items use their own CYODD
   scheduling, incompatible with rush.

### TC-004: Rush Option Hidden — BOPIS Blocker

1. Load a cart with a BOPIS item (switched to in-store pickup).
2. Navigate to checkout.
3. **Expected:** Shipping speed section hidden. Store pickup items bypass shipping entirely.

### TC-005: Rush Option Hidden — Digital Item Blocker

1. Load a cart with a digital gift card.
2. Navigate to checkout.
3. **Expected:** Shipping speed section hidden. Digital items have no physical shipment.

### TC-006: Rush Option Hidden — Backorder Blocker

1. Load the Backorder scenario (`window.__PATINA.loadScenario('backorder')`).
2. Navigate to checkout.
3. **Expected:** Shipping speed section hidden. Backordered items are not in stock.

### TC-007: Rush Option Hidden — Doorstep Blocker

1. Load a cart with a doorstep delivery item (large furniture without White Glove).
2. Navigate to checkout.
3. **Expected:** Shipping speed section hidden.

### TC-008: Select Next-Day Rush

1. On an eligible cart, click the Next-Day Rush option.
2. **Expected:** `shippingSpeed` switches to `'nextDay'`. Order summary updates to
   show the rush surcharge.

### TC-009: Rush Surcharge Display

1. Select Next-Day Rush.
2. **Expected:** Order summary shipping line shows the standard shipping cost plus
   an amber sub-line: "Includes +$27.50 next-day rush" with a Zap icon. Grand total
   increases by $27.50.

### TC-010: Switch Back to Standard

1. Select Next-Day Rush, then switch back to Standard.
2. **Expected:** Rush surcharge removed from order summary. Grand total decreases by
   $27.50. Amber sub-line disappears.

### TC-011: Auto-Reset on Eligibility Loss

1. Select Next-Day Rush on an eligible cart.
2. Add a White Glove furniture item to the cart (via Cart Builder or dev API).
3. Return to checkout.
4. **Expected:** `shippingSpeed` auto-resets to `'standard'`. Shipping speed section
   disappears. Rush surcharge removed from the total.

### TC-012: Donation Items Skipped

1. Load a cart with parcel items and a donation item.
2. Navigate to checkout.
3. **Expected:** Rush option is available. Donation items do not block eligibility
   (they are skipped in the eligibility check).

### TC-013: rushShippingToggle Off

1. Set `rushShippingToggle` to `false` in the Control Panel.
2. Navigate to checkout with an eligible cart.
3. **Expected:** Shipping speed section is hidden entirely, even though all items
   are eligible. The toggle overrides eligibility.

### TC-014: rushShippingToggle On

1. Set `rushShippingToggle` to `true`.
2. **Expected:** Shipping speed section appears for eligible carts.

### TC-015: Mixed Cart — One Ineligible Item

1. Load a cart with 5 parcel items and 1 perishable item.
2. Navigate to checkout.
3. **Expected:** Rush option hidden. The single perishable item blocks rush for the
   entire order (all-or-nothing rule).

### TC-016: Blocker Reasons

1. Programmatically call `getNextDayEligibility(items)` on a mixed cart via console.
2. **Expected:** Returns `{ eligible: false, blockers: [...] }` where each blocker
   has a `name` (item name) and `reason` string matching the documented reason messages
   (e.g., "White Glove items require scheduled delivery").

### TC-017: Surcharge in Grand Total

1. Note the grand total with standard shipping.
2. Switch to Next-Day Rush.
3. **Expected:** Grand total = previous total + $27.50. The surcharge is additive to
   standard shipping, not a replacement.

### TC-018: Dark Mode — Shipping Cards

1. Enable dark mode in Patina mode.
2. View the shipping speed selector with an eligible cart.
3. **Expected:** Shipping cards use dark backgrounds (`#2e2a27`) with `#3a3533` borders.
   Text is readable. Amber rush surcharge text uses `text-amber-400`.

### TC-019: Mobile Viewport

1. Enable Device Preview (mobile, 375px).
2. View the shipping speed selector.
3. **Expected:** Shipping cards stack vertically. Card padding adjusts. Cost and delivery
   time text stacks instead of side-by-side. No horizontal overflow.

### TC-020: Multiple Brands

1. Test rush eligibility with PB, WS, and WE (all with parcel-only carts).
2. **Expected:** Rush option appears for all brands when all items are eligible.
   Brand color adapts on the shipping icon.

### TC-021: Order Confirmation — Rush Displayed

1. Select Next-Day Rush and place the order.
2. View the confirmation page.
3. **Expected:** Confirmation shows the rush shipping selection and surcharge in the
   payment/shipping summary.

### TC-022: Free Swatch Blocker

1. Load a cart with a free swatch item.
2. Navigate to checkout.
3. **Expected:** Rush option hidden. Free swatches are vendor-fulfilled and not
   expeditable.
