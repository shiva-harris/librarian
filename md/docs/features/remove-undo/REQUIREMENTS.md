# Remove Item with Undo

> Source ticket: PATINA-028

## Description

When a user removes an item from the cart, a two-step flow fires: first an inline
confirmation prompt ("Remove this item? Yes, remove / Keep"), then -- on confirmation --
the item is visually removed and a dismissible undo bar appears at the top of the cart
area. The bar shows the removed item's name, an "Undo" action to restore it, a "Save
for Later" action, and a dismiss (X) button. The bar auto-dismisses after approximately
8 seconds.

Special items (gift cards, swatches, donations) skip the confirmation dialog and remove
immediately -- they are low-value and easily re-added.

Only the most recent removal is tracked. Removing a second item before the first undo
bar expires replaces the first notification (single `removedNotification` state, not a
queue).

## Requirements

1. **REQ-REMOVE-001** -- "Remove" action link on each cart item row. Hover state
   transitions to red (`hover:text-red-600`).
2. **REQ-REMOVE-002** -- Inline confirmation step for standard items: "Remove this
   item?" with "Yes, remove" (red, semibold) and "Keep" actions. Clicking "Keep"
   cancels the removal and restores the normal action bar.
3. **REQ-REMOVE-003** -- Special items (gift cards, swatches, donations) bypass the
   confirmation dialog and remove on first click.
4. **REQ-REMOVE-004** -- On confirmed removal, the item is immediately removed from
   the cart. Cart totals (subtotal, tax, shipping, quantity badge) update instantly.
5. **REQ-REMOVE-005** -- Undo bar appears above the delivery groups with the message:
   "{name} has been removed from your cart." Copy adapts per patina via
   `getPatinaCopy(DS, 'cart.removedFromCart')`.
6. **REQ-REMOVE-006** -- "Undo" action on the bar: restores the removed item to the
   cart via `onRestoreCartItem`. Cart totals revert to include the restored item.
7. **REQ-REMOVE-007** -- "Save for Later" action on the bar: restores the item then
   immediately moves it to SFL (restore + save in sequence with a 50ms delay).
8. **REQ-REMOVE-008** -- Dismiss (X) button to manually close the undo bar.
9. **REQ-REMOVE-009** -- Auto-dismiss after 8 seconds via `setTimeout` in a
   `useEffect` hook. Timer resets if a new removal occurs.
10. **REQ-REMOVE-010** -- Single-notification model: only the most recent removal is
    tracked. Removing a second item replaces the first undo bar. A queue-based model
    for multiple simultaneous undo bars is not implemented.
11. **REQ-REMOVE-011** -- Trash icon at quantity 1: when the quantity stepper's minus
    button is clicked at qty 1, it triggers the same remove flow (confirmation for
    standard items, immediate for special items).

## Setting Keys

No dedicated setting keys. The remove/undo flow is always active.

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode toggle (affects undo bar styling) |

## Copy Keys

| Key | Used In |
|-----|---------|
| `cart.removedFromCart` | Undo bar message ("{name} has been removed from your cart.") |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Filled cart page (undo bar renders in the cart area) |

## Dark Mode Notes

- Undo bar uses `bg-gray-100 border` with DS divider token. Adapts to dark mode
  via the `.patina-dark` wrapper (dark background, light text).
- "Undo" and "Save for Later" action links use dark-adapted link colors.
- Dismiss (X) button icon color adapts for visibility.

## Mobile Notes

- Undo bar renders full-width on mobile.
- Action links ("Undo", "Save for Later") and dismiss button are touch-friendly.
- On narrow viewports, the bar text may wrap but remains legible.
- Inline confirmation prompt fits within the item row's action area without overflow.

## Technical Notes

- **Confirmation state**: `confirmDelete` useState in `CartItemRow.jsx`. Toggled
  on "Remove" click, reset on "Keep" or "Yes, remove".
- **Notification state**: `removedNotification` useState in `CartPage.jsx`. Holds
  `{ itemNum, name, item, timestamp }` -- the full item object for undo restore.
- **Capture before removal**: `handleRemoveWithNotification()` in CartPage captures
  the full item object before calling `onRemove`. This preserved copy enables undo.
- **Undo handler**: Sets `removedNotification` to null and calls
  `onRestoreCartItem(removedNotification.item)`.
- **Save for Later from undo bar**: Restores the item first, then calls
  `onSaveForLater(key)` after a 50ms `setTimeout` to ensure the item is back in
  the cart before the SFL move.
- **Auto-dismiss**: `useEffect` watching `removedNotification` sets an 8-second
  `setTimeout` to clear the notification. Cleanup function clears the timer on
  unmount or new removal.
- **Undo bar position**: Renders between the holiday/sale banner area and the
  delivery groups in the CartPage layout.
