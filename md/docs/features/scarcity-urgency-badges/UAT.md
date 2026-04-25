# Scarcity and Urgency Badges -- UAT Test Plan

> Source ticket: PATINA-035
> Components: `CartItemRow.jsx`, `AttributePanel.jsx`

## Prerequisites

- Use Cart Builder Custom mode to create items with specific attributes.
- Or use a preset and edit attributes via the Cart Builder's AttributePanel.
- Styling mode: Patina (default).

---

## Low Stock Badges

### TC-BADGE-001: "Only a few left" warning

1. In Cart Builder, add an item and set `lowStock` to "Only a few left".
2. View the cart.
3. **Verify**: red text "Only a few left" appears in the delivery bar area of the item row.
4. **Verify**: text uses error styling (red, medium weight).

### TC-BADGE-002: "Only 2 left" warning

1. Add an item with `lowStock` set to "Only 2 left".
2. **Verify**: "Only 2 left" renders in red text.

### TC-BADGE-003: "Last one!" warning

1. Add an item with `lowStock` set to "Last one!".
2. **Verify**: "Last one!" renders in red text.

### TC-BADGE-004: "Selling fast" warning

1. Add an item with `lowStock` set to "Selling fast".
2. **Verify**: "Selling fast" renders in red text.

### TC-BADGE-005: No low stock badge when attribute absent

1. Add an item with no `lowStock` attribute set.
2. **Verify**: no low stock text appears in the delivery bar area.

---

## Limited Time Offer Labels

### TC-BADGE-010: "Ends Today" LTO label

1. Add an item with a sale price and set `limitedTimeOffer` to "Ends Today".
2. **Verify**: discount label shows "Ends Today $XX.XX each" instead of "Sale $XX.XX each".

### TC-BADGE-011: "Ends Tomorrow" LTO label

1. Add an item with `limitedTimeOffer` set to "Ends Tomorrow" and a sale price.
2. **Verify**: discount label shows "Ends Tomorrow" as the label prefix.

### TC-BADGE-012: "Last 48 Hours" LTO label

1. Add an item with `limitedTimeOffer` set to "Last 48 Hours".
2. **Verify**: discount label shows "Last 48 Hours" prefix.

### TC-BADGE-013: "This Weekend Only" LTO label

1. Add an item with `limitedTimeOffer` set to "This Weekend Only".
2. **Verify**: discount label shows "This Weekend Only" prefix.

### TC-BADGE-014: Clearance takes precedence over LTO

1. Add an item with both `limitedTimeOffer` = "Ends Today" and `clearance` = true.
2. **Verify**: discount label shows "Clearance" (not "Ends Today").

### TC-BADGE-015: LTO without sale price

1. Add an item with `limitedTimeOffer` set but no sale price (regular price only).
2. **Verify**: LTO label does not appear in the price area (no discount to label).
3. **Verify**: no error or visual glitch.

---

## Social Proof

### TC-BADGE-020: Social proof text renders

1. Add an item with `socialProof` set to "47 bought this week".
2. **Verify**: "47 bought this week" appears in muted gray text at the bottom of
   the delivery bar area.

### TC-BADGE-021: Social proof positioned last

1. Add an item with both `lowStock` = "Only 2 left" and `socialProof` = "120 viewing".
2. **Verify**: low stock warning appears ABOVE the social proof text.
3. **Verify**: visual order is: low stock (red), then social proof (muted gray).

### TC-BADGE-022: Social proof custom text

1. Set `socialProof` to a custom string: "Best seller in Lighting".
2. **Verify**: exact text renders as provided.

---

## Multiple Badges on Same Item

### TC-BADGE-030: All three badges simultaneously

1. Add an item with:
   - `lowStock` = "Last one!"
   - `limitedTimeOffer` = "Ends Today" (with a sale price)
   - `socialProof` = "47 bought this week"
2. **Verify**: all three badges render on the same item row.
3. **Verify**: rendering order is: low stock (red) above social proof (muted gray).
4. **Verify**: LTO text appears in the price/discount label area (separate from the badge stack).

### TC-BADGE-031: Low stock + holiday urgency

1. Enable `holidayMode` in Control Panel.
2. Add an item with `lowStock` = "Selling fast".
3. **Verify**: both "Selling fast" (red) and holiday urgency prompt (amber) render.
4. **Verify**: low stock appears before holiday urgency in the stack.

---

## Holiday Urgency

### TC-BADGE-040: Holiday urgency prompt

1. Enable `holidayMode` in Control Panel.
2. View any standard cart item.
3. **Verify**: amber text appears: "Order before 9 PM ET today for fastest processing".

### TC-BADGE-041: Holiday urgency hidden in Today mode

1. Switch to Today (currentDesign) styling mode.
2. Enable `holidayMode`.
3. **Verify**: holiday urgency prompt does NOT appear.

### TC-BADGE-042: Holiday urgency hidden for Rejuvenation

1. Switch to Rejuvenation brand. Enable `holidayMode`.
2. **Verify**: holiday urgency prompt does NOT appear (RJ exclusion).

---

## Dark Mode

### TC-BADGE-050: Badge colors in dark mode

1. Enable dark mode (Ctrl+Shift+M) in Patina.
2. Add an item with `lowStock` and `socialProof` attributes.
3. **Verify**: low stock text is readable against the dark item row background.
4. **Verify**: social proof muted text is visible (not too dim to read).
5. **Verify**: no text-on-text contrast failures.

### TC-BADGE-051: LTO label in dark mode

1. In dark mode, add an item with a sale price and `limitedTimeOffer`.
2. **Verify**: LTO discount label is readable in the price area.

---

## Mobile

### TC-BADGE-060: Badges on mobile viewport

1. Enable Device Preview (mobile, 375px).
2. Add an item with low stock, LTO, and social proof badges.
3. **Verify**: all badges render within the item row without overflow.
4. **Verify**: text wraps naturally if needed.
5. **Verify**: badges are legible at mobile font size.

---

## Brand Variants

### TC-BADGE-070: Badges across brands

For PB, WS, and WE:

1. Switch to the brand.
2. Add items with low stock and social proof attributes.
3. **Verify**: badge colors use the correct DS tokens (no hardcoded colors that
   clash with the brand palette).
4. **Verify**: no green colors anywhere in the badge stack.

---

## Attribute Configuration

### TC-BADGE-080: Setting attributes in Cart Builder

1. Open Cart Builder in Custom mode.
2. Add an item and open the AttributePanel.
3. **Verify**: `lowStock` appears as a select dropdown with 4 options.
4. **Verify**: `limitedTimeOffer` appears as a select dropdown with 4 options.
5. **Verify**: `socialProof` appears as a text input field.
6. Set values for all three. Build the cart.
7. **Verify**: all three badges render on the item in the cart view.

### TC-BADGE-081: Clearing attributes

1. Add an item with all three badge attributes set.
2. Reopen Cart Builder and clear the attribute values.
3. Rebuild the cart.
4. **Verify**: no badges appear on the item.
