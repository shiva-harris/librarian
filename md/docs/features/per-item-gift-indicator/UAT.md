# Per-Item Gift Indicator — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Load a cart with mixed item types using the "Living Room" Quick Start preset (includes
  furniture + standard items).
- Add a gift card via Cart Builder Custom mode.

---

## Test Cases

### 1. Checkbox Visibility

1.1. Verify the "This is a gift" checkbox appears on standard ship-to-home items (e.g.,
pillow, throw, candle).

1.2. Verify the checkbox does NOT appear on gift card items.

1.3. Verify the checkbox does NOT appear on free swatch items.

1.4. Verify the checkbox does NOT appear on White Glove delivery items (e.g., sofa, dining
table).

1.5. Add a donation item. Verify no gift checkbox appears.

### 2. Check / Uncheck Behavior

2.1. Check "This is a gift" on a standard item. Verify the checkbox fill changes to the
active brand color.

2.2. Uncheck the same item. Verify the checkbox returns to the unchecked border style.

2.3. Check multiple items as gifts. Navigate to checkout. Verify the gift state persists
on all marked items.

2.4. Return to cart from checkout. Verify the gift checkboxes remain checked.

### 3. Brand Color Adaptation

3.1. Set brand to Pottery Barn. Check a gift checkbox. Verify fill uses PB near-black
(`#111827`).

3.2. Switch to Williams Sonoma. Verify the checked checkbox uses WS red (`#E81818`).

3.3. Switch to West Elm. Verify the checked checkbox uses WE dark gray (`#212121`).

### 4. Dark Mode

4.1. Enable dark mode (Ctrl+Shift+M). Verify unchecked checkbox border is `#7a726b`
(warm gray, visible on dark surface).

4.2. Check a gift checkbox in dark mode. Verify fill uses `adaptedUiColor` (the
dark-mode-aware brand color, not the raw `primaryColor`).

4.3. Verify checkbox label text is readable against the dark surface.

### 5. Mobile

5.1. Enable Device Preview (375px mobile). Verify the gift checkbox renders at full width
within the cart item row.

5.2. Verify the checkbox touch target is at least 44x44px.

5.3. Tap the checkbox. Verify it toggles correctly on touch.

### 6. State Persistence

6.1. Mark 3 items as gifts on the cart page. Proceed to checkout. Verify all 3 items show
gift state in the checkout delivery groups.

6.2. Return to cart. Verify the 3 checkboxes are still checked.

6.3. Uncheck one item. Proceed to checkout. Verify only 2 items are marked as gifts.

### 7. Edge Cases

7.1. Load a cart with only gift cards. Verify no gift checkboxes appear anywhere.

7.2. Load a cart with only White Glove furniture items. Verify no gift checkboxes appear.

7.3. Load a cart with one eligible item and one ineligible item. Verify the checkbox
appears only on the eligible item.
