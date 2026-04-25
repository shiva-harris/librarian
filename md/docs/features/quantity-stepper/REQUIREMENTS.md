# Quantity Stepper

> Source ticket: PATINA-027

## Description

Per-item quantity stepper on cart item rows. Inline `[-] N [+]` control with
increment and decrement buttons. Min 1, max 10 per SKU (clamped in the `useCart`
reducer). The minus button transforms into a trash icon at quantity 1 -- clicking
it triggers the remove-with-confirmation flow instead of decrementing to 0. Cart
totals (subtotal, tax, shipping) update in real time on every quantity change.

Special items (free swatches) suppress the stepper entirely and show static
"Quantity: X" text instead. Gift cards and donations show the standard stepper.

Direct numeric input is not implemented -- quantity changes are button-only.

## Requirements

1. **REQ-QTY-001** -- Stepper renders as a bordered inline-flex row: `[- ] qty [+]`
   with Minus and Plus Lucide icons.
2. **REQ-QTY-002** -- Minus button disabled (visually muted, no click) at quantity 1.
   At quantity 1, the minus button renders as a Trash2 icon and triggers the remove
   item flow on click.
3. **REQ-QTY-003** -- Plus button disabled at quantity 10 (max per SKU).
4. **REQ-QTY-004** -- Quantity clamped in the `useCart` reducer:
   `Math.max(1, Math.min(10, qty))`. Values outside this range are silently corrected.
5. **REQ-QTY-005** -- Every quantity change triggers immediate cart total recalculation
   (subtotal, tax, estimated shipping).
6. **REQ-QTY-006** -- Free swatches: no stepper shown. Renders static
   "Quantity: X" text (`text-xs font-medium`).
7. **REQ-QTY-007** -- Gift cards: standard stepper shown. Users buy multiples at
   different denominations.
8. **REQ-QTY-008** -- Donations: standard stepper shown.
9. **REQ-QTY-009** -- Stepper buttons have `aria-label` attributes for screen readers:
   "Increase quantity" and "Decrease quantity" (or "Remove item" at qty 1).
10. **REQ-QTY-010** -- Line total updates immediately: `(effectivePrice + personalizationPrice) * qty`.
    When qty > 1 and no discount, per-unit price is shown for clarity.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode toggle |

No dedicated setting key for the stepper itself -- it is always active on eligible items.

## Copy Keys

No patina-specific copy keys. The stepper uses standard numeric display and icon buttons.

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Filled cart page (stepper visible on each item row) |

## Dark Mode Notes

- Stepper border adapts via `isDark` conditional: `#7a726b` in dark mode,
  `border-gray-300` in light mode.
- Quantity text uses DS token `DS.text.qtyText` for dark-mode-aware styling.
- Stepper background and button hover states adapt via `.patina-dark .qty-stepper`
  CSS rules.

## Mobile Notes

- Stepper renders at the same size on mobile -- compact inline layout fits within
  the item row's middle column.
- Touch targets on +/- buttons are at least 28x28px (7 units).
- On narrow viewports, the stepper may wrap below the product name if the row
  layout stacks.

## Technical Notes

- **Component**: Inline in `CartItemRow.jsx` (not a standalone component).
- **State**: Quantity stored per item in the `useCart` reducer. `SET_QUANTITY` action
  with clamping: `Math.max(1, Math.min(10, qty))`.
- **Callback**: `onUpdateQty(itemNum, newQty)` passed from CartPage through
  DeliveryGroup to CartItemRow.
- **Special item detection**: Items with `isSwatch`, `isDonation`, or
  `attributes.freeSwatchOnly` flags are checked to determine stepper visibility.
- **Trash icon at qty 1**: Conditional rendering checks `item.qty <= 1` to swap
  the Minus icon for Trash2 and redirect the click to `onRemove` instead of
  decrement.
