# Quantity Stepper -- UAT Test Plan

> Source ticket: PATINA-027
> Components: `CartItemRow.jsx`, `useCart.js`

## Prerequisites

- Cart loaded with at least 3 items via Cart Builder preset (e.g., "Living Room").
- At least one item at quantity 1, one at quantity > 1.
- Styling mode: Patina (default).

---

## Happy Path

### TC-QTY-001: Increment quantity

1. Find an item at quantity 1.
2. Click the `+` button.
3. **Verify**: quantity updates to 2.
4. **Verify**: line total doubles (price x 2).
5. **Verify**: cart subtotal increases by the item's unit price.

### TC-QTY-002: Decrement quantity

1. Find an item at quantity 3 or higher.
2. Click the `-` button.
3. **Verify**: quantity decreases by 1.
4. **Verify**: line total and cart subtotal update immediately.

### TC-QTY-003: Rapid increment

1. Click `+` repeatedly on an item (5 quick clicks).
2. **Verify**: quantity increases with each click.
3. **Verify**: cart totals stay in sync after all clicks resolve.

### TC-QTY-004: Per-unit price display

1. Increment an item to quantity 3 (non-discounted item).
2. **Verify**: per-unit price text appears (e.g., "$149.00 each").
3. **Verify**: line total shows `$149.00 x 3 = $447.00` (or equivalent display).

---

## Boundary Conditions

### TC-QTY-010: Minus disabled at quantity 1

1. Set an item to quantity 1.
2. **Verify**: minus button renders as a Trash2 icon (not a Minus icon).
3. Click the trash icon.
4. **Verify**: remove confirmation dialog appears ("Remove this item? Yes, remove / Keep").
5. **Verify**: quantity does NOT decrement to 0.

### TC-QTY-011: Plus disabled at quantity 10

1. Increment an item to quantity 10.
2. **Verify**: `+` button is visually disabled (muted styling).
3. Click the disabled `+` button.
4. **Verify**: quantity stays at 10. No change occurs.

### TC-QTY-012: Quantity clamping

1. (Code-level verification) Dispatch `SET_QUANTITY` with value 15.
2. **Verify**: quantity clamps to 10.
3. Dispatch `SET_QUANTITY` with value 0.
4. **Verify**: quantity clamps to 1.
5. Dispatch `SET_QUANTITY` with value -3.
6. **Verify**: quantity clamps to 1.

---

## Special Items

### TC-QTY-020: Free swatch -- no stepper

1. Add a free swatch item to the cart (via Cart Builder, select "Swatch" type).
2. **Verify**: no `[-] N [+]` stepper is rendered.
3. **Verify**: static text "Quantity: 1" appears instead.

### TC-QTY-021: Gift card -- stepper shown

1. Add a gift card item to the cart.
2. **Verify**: standard quantity stepper is rendered.
3. Increment to quantity 2.
4. **Verify**: line total updates correctly (gift card amount x 2).

### TC-QTY-022: Donation -- stepper shown

1. Add a donation item to the cart.
2. **Verify**: standard quantity stepper is rendered.
3. **Verify**: increment/decrement work normally.

---

## Real-Time Total Updates

### TC-QTY-030: Subtotal updates on increment

1. Note the current cart subtotal.
2. Increment any item by 1.
3. **Verify**: subtotal increases by exactly the item's effective unit price.

### TC-QTY-031: Tax updates on quantity change

1. Note the current estimated tax.
2. Increment an item from qty 1 to qty 2.
3. **Verify**: tax recalculates proportionally.

### TC-QTY-032: Quantity badge updates

1. Note the cart quantity badge in the masthead.
2. Increment an item from qty 1 to qty 3.
3. **Verify**: badge count increases by 2.

---

## Accessibility

### TC-QTY-040: ARIA labels

1. Inspect the stepper buttons with a screen reader or browser dev tools.
2. **Verify**: `+` button has `aria-label="Increase quantity"`.
3. **Verify**: `-` button has `aria-label="Decrease quantity"` (when qty > 1).
4. **Verify**: `-` button has `aria-label="Remove item"` (when qty = 1).

### TC-QTY-041: Keyboard navigation

1. Tab to the stepper buttons.
2. Press Enter or Space on the `+` button.
3. **Verify**: quantity increments.
4. Tab to the `-` button. Press Enter.
5. **Verify**: quantity decrements (or remove flow triggers at qty 1).

---

## Dark Mode

### TC-QTY-050: Stepper in dark mode

1. Enable dark mode (Ctrl+Shift+M) in Patina.
2. **Verify**: stepper border is warm gray (`#7a726b` range), not light gray.
3. **Verify**: quantity number is readable (light text on dark background).
4. **Verify**: +/- icons are visible against the dark surface.

---

## Mobile

### TC-QTY-060: Stepper on mobile viewport

1. Enable Device Preview (mobile, 375px).
2. **Verify**: stepper renders within the item row without overflow.
3. **Verify**: +/- buttons are tappable (adequate touch target size).
4. Tap `+` and `-` buttons.
5. **Verify**: quantity changes and totals update.

---

## Brand Variants

### TC-QTY-070: Stepper with fontScale brand

1. Switch to Mark and Graham (fontScale = 1.22x).
2. Load a cart with items.
3. **Verify**: stepper scales proportionally with the larger font size.
4. **Verify**: quantity number is centered and readable.
5. **Verify**: stepper does not overflow or clip.
