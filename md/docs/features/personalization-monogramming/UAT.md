# Personalization & Monogramming — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Load a cart with personalizable items. Use Cart Builder Custom mode to add a pillow,
  towel, or tote bag (item types with `personalizable: true`).
- Alternatively, use a preset that includes personalizable items (PBK or MG presets).

---

## Test Cases

### 1. Modal Launch

1.1. On the cart page, click "Personalize" on an eligible item. Verify the
PersonalizationModal opens with Step 1 (Select Design).

1.2. Verify 8 design templates are displayed in a grid with live web font rendering.

1.3. Verify focus trap: Tab through elements; focus cycles within the modal.

### 2. Step 1 — Select Design

2.1. Click a monogram design. Verify it highlights as selected.

2.2. Click a name design. Verify the selection changes.

2.3. Verify each design shows its font preview with the `sampleText`.

2.4. Click NEXT. Verify navigation to Step 2.

### 3. Step 2 — Edit Text + Color

3.1. Select a monogram design. In Step 2, type "ABC". Verify auto-uppercase is applied.

3.2. Type a 4th character. Verify it is rejected (3-character limit for monogram type).

3.3. Select a name design. Type "Alexander". Verify 9 characters accepted.

3.4. Type a 10th character. Verify it is rejected.

3.5. Verify the live preview renders text in the selected font and color as you type.

3.6. Select a thread color from the swatch palette. Verify the selected swatch shows a
Check icon overlay.

3.7. Verify the live preview text color updates to match the selected swatch.

### 4. Step 3 — Summary

4.1. Complete Steps 1 and 2. Advance to Step 3. Verify the summary shows: design name,
entered text, selected color name, and a preview rendered in the chosen font and color.

4.2. Click APPLY. Verify the modal closes and the personalization details appear on the
cart item row.

### 5. Brand-Specific Design Ordering

5.1. Set brand to Pottery Barn. Open personalization. Verify formal/classic designs appear
first in the grid.

5.2. Switch to Pottery Barn Kids. Open personalization. Verify playful designs appear
first.

5.3. Switch to Mark and Graham. Verify formal ordering (similar to PB).

### 6. Brand-Specific Color Ordering

6.1. Set brand to Pottery Barn. Open personalization, go to Step 2. Verify color swatches
lead with navy, gold, charcoal.

6.2. Switch to Pottery Barn Teen. Verify color swatches lead with pink, coral, lavender.

### 7. Cart Display

7.1. Apply personalization to an item. On the cart page, verify the item row shows:
personalization text, design name, color name, and the $17 surcharge.

7.2. Verify "Edit Design" link appears. Click it. Verify the modal reopens with the
existing personalization data pre-populated.

7.3. Change the text in the modal. Click APPLY. Verify the cart row updates.

### 8. Non-Returnable Warning

8.1. Apply personalization to an item. Verify "Non-returnable" warning text appears on
the cart item row.

8.2. Proceed to checkout. Verify the non-returnable warning is also visible in the
checkout delivery group.

### 9. Delivery Window Extension

9.1. Note the delivery window for a standard item. Apply personalization. Verify the
delivery estimate extends by approximately 2 business days.

### 10. Checkout Display

10.1. Apply personalization to 2 items. Proceed to checkout. Verify both items show
personalization details (text, design, color) in their delivery group rows.

10.2. Verify the $17 surcharge appears per personalized item in the order summary.

### 11. Dark Mode

11.1. Enable dark mode. Open the PersonalizationModal. Verify:
- Input backgrounds are dark (#1e1b18).
- Preview box background is dark (#2e2a27).
- Monogram text preview uses light color (#f5f0eb) for contrast.
- Color swatches render with the same absolute colors (unaffected by theme).

### 12. Mobile

12.1. Enable Device Preview (375px). Open the PersonalizationModal. Verify full-screen
rendering with `slideInUp`.

12.2. Verify the design grid reflows to fit the narrow viewport.

12.3. Verify input fields stack vertically.

12.4. Verify the monogram preview scales appropriately.
