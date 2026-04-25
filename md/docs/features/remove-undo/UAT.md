# Remove Item with Undo -- UAT Test Plan

> Source ticket: PATINA-028
> Components: `CartPage.jsx`, `CartItemRow.jsx`

## Prerequisites

- Cart loaded with at least 4 items via Cart Builder preset.
- Include at least one special item (gift card or swatch) if testing TC-REMOVE-022/023.
- Styling mode: Patina (default).

---

## Happy Path

### TC-REMOVE-001: Inline confirmation prompt

1. Click "Remove" on a standard cart item.
2. **Verify**: action bar changes to "Remove this item? Yes, remove | Keep".
3. **Verify**: "Yes, remove" is styled red/semibold. "Keep" is neutral.
4. Click "Keep".
5. **Verify**: normal action bar restores (Remove | Save for Later | ...).
6. Item remains in cart unchanged.

### TC-REMOVE-002: Confirm removal

1. Click "Remove" on a standard item, then click "Yes, remove".
2. **Verify**: item disappears from the cart immediately.
3. **Verify**: undo bar appears with "{item name} has been removed from your cart."
4. **Verify**: cart subtotal decreases by the removed item's line total.
5. **Verify**: quantity badge in masthead decreases.

### TC-REMOVE-003: Undo restore

1. Remove an item (confirmed). Undo bar is visible.
2. Click "Undo" on the bar.
3. **Verify**: item reappears in the cart at its original position with original attributes.
4. **Verify**: cart totals revert to pre-removal values.
5. **Verify**: undo bar disappears.

### TC-REMOVE-004: Save for Later from undo bar

1. Remove an item. Undo bar is visible.
2. Click "Save for Later" on the undo bar.
3. **Verify**: item does NOT return to the active cart.
4. **Verify**: item appears in the Save for Later section.
5. **Verify**: undo bar disappears.

### TC-REMOVE-005: Dismiss undo bar

1. Remove an item. Undo bar is visible.
2. Click the dismiss (X) button.
3. **Verify**: undo bar closes immediately.
4. **Verify**: item is NOT restored to the cart.

### TC-REMOVE-006: Auto-dismiss after 8 seconds

1. Remove an item. Note the time.
2. Wait approximately 8 seconds without interacting with the bar.
3. **Verify**: undo bar auto-dismisses.
4. **Verify**: item remains removed from the cart.

---

## Trash Icon at Quantity 1

### TC-REMOVE-010: Trash icon triggers remove

1. Find an item at quantity 1.
2. **Verify**: the minus button in the quantity stepper shows a Trash2 icon.
3. Click the trash icon.
4. **Verify**: inline confirmation prompt appears ("Remove this item? Yes, remove / Keep").
5. Click "Yes, remove".
6. **Verify**: item is removed and undo bar appears.

---

## Special Items

### TC-REMOVE-020: Gift card immediate removal

1. Add a gift card to the cart.
2. Click "Remove" on the gift card item.
3. **Verify**: item is removed immediately -- no confirmation dialog.
4. **Verify**: undo bar appears with the gift card name.

### TC-REMOVE-021: Swatch immediate removal

1. Add a free swatch to the cart.
2. Click "Remove" on the swatch.
3. **Verify**: immediate removal, no confirmation prompt.

### TC-REMOVE-022: Donation immediate removal

1. Add a donation item to the cart.
2. Click "Remove" on the donation.
3. **Verify**: immediate removal, no confirmation prompt.

---

## Edge Cases

### TC-REMOVE-030: Sequential removes (single notification)

1. Remove item A. Undo bar shows for item A.
2. Before the 8-second timer expires, remove item B.
3. **Verify**: undo bar updates to show item B's name.
4. Click "Undo".
5. **Verify**: item B is restored. Item A is NOT restored (its undo opportunity is lost).

### TC-REMOVE-031: Remove last item in cart

1. Remove items until only one remains.
2. Remove the last item.
3. **Verify**: page transitions to empty cart state.
4. **Verify**: undo bar still appears (rendered in the empty cart view or above it).

### TC-REMOVE-032: Undo then re-remove

1. Remove an item. Click "Undo" to restore it.
2. Remove the same item again.
3. **Verify**: confirmation prompt appears again (confirmation state was reset).
4. Confirm removal.
5. **Verify**: undo bar reappears with the item's name.

### TC-REMOVE-033: Remove item with protection plan

1. Add a furniture item with a protection plan enabled.
2. Remove the item.
3. Click "Undo".
4. **Verify**: item is restored with its protection plan still attached.

### TC-REMOVE-034: Remove item with personalization

1. Add a personalized item (monogram or custom text).
2. Remove the item.
3. Click "Undo".
4. **Verify**: item is restored with all personalization attributes intact.

---

## Dark Mode

### TC-REMOVE-040: Undo bar in dark mode

1. Enable dark mode (Ctrl+Shift+M) in Patina.
2. Remove an item.
3. **Verify**: undo bar has a dark background matching the cart page palette.
4. **Verify**: text is light and readable.
5. **Verify**: "Undo" and "Save for Later" links use dark-adapted link colors.
6. **Verify**: dismiss (X) icon is visible.

### TC-REMOVE-041: Confirmation prompt in dark mode

1. In dark mode, click "Remove" on a standard item.
2. **Verify**: "Remove this item?" text is readable.
3. **Verify**: "Yes, remove" is red and legible against dark background.
4. **Verify**: "Keep" text is visible.

---

## Mobile

### TC-REMOVE-050: Remove flow on mobile

1. Enable Device Preview (mobile, 375px).
2. Click "Remove" on an item.
3. **Verify**: confirmation prompt fits within the item row without overflow.
4. Confirm removal.
5. **Verify**: undo bar renders full-width at the top of the cart area.
6. **Verify**: all actions (Undo, Save for Later, X) are tappable.

---

## Patina Copy Adaptation

### TC-REMOVE-060: Undo bar copy in Atelier patinas

1. Switch to an Atelier patina (e.g., Neon).
2. Remove an item.
3. **Verify**: undo bar message uses patina-adapted copy from
   `getPatinaCopy(DS, 'cart.removedFromCart')` instead of the default English text.
