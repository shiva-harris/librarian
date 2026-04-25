# B2B Selective Checkout — Requirements


> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5

> Feature: B2B Selective Checkout
> Status: Implemented
> Control Panel: `b2bSelectiveCheckout` (default: off)

---

## Overview

B2B/Trade customers maintain a single cart that serves multiple clients and projects.
When checking out, they need the ability to select which items proceed to the checkout
funnel — without grouping the cart by client name or ID (the B2B team explicitly does
not want client-based grouping).

Per-item checkboxes (checked by default) let B2B users pick items for the current order.
Unchecked items remain in the cart for a future checkout cycle.

### Business Value

- B2B teams process orders for multiple clients from a single cart
- Current behavior forces all-or-nothing checkout, requiring manual cart management
- Selective checkout enables efficient multi-order workflows from one cart
- Supports bulk "Move to Saved for Later" for items not yet ready to order

---

## Activation

### Prerequisites
- B2B account must be active (`isB2B === true`)
- Setting `b2bSelectiveCheckout` must be enabled (default: off)

### Control Panel
- Toggle: "B2B Selective Checkout" (Off/On)
- Section: Cart Features
- Visible regardless of B2B account state (setting is always accessible)
- Checkboxes only render when both conditions are met

---

## Per-Item Checkbox

### Location
Left edge of each `CartItemRow`, before the product image.

### Behavior
- **Default state:** Checked (all items selected for checkout)
- **Click:** Toggles selection for that item
- **Visual:** Custom styled checkbox using brand accent color when checked
- **Excluded items:** Donation items (`itemTypeId === 'donation'`) do not get checkboxes — they always follow the order

### Visual Treatment (by mode)

| Element | Today | Patina |
|---------|---------------|--------|--------|
| Checkbox border | `border-gray-300` | `border-gray-300`, `rounded` | Warm border |
| Checked fill | Brand `uiColor` | Brand `uiColor`, `rounded` | Brand `uiColor` |
| Checkmark | White `✓` (Check icon) | Same | Same |
| Container | No rounded corners | `rounded` on checkbox | No rounded corners |

### Dark Mode
- Unchecked border: `#4a4543`
- Checked fill: Brand accent (via `getDarkBrandColor().cta`)
- Checkmark: White
- All contrast WCAG AA compliant

---

## Bulk Controls

### Location
Above the delivery groups section, below "Your Items" heading. Only visible when
`isB2B && b2bSelectiveCheckout`.

### Elements

```
┌──────────────────────────────────────────────────────────────┐
│  ☑ Select All (7 items)          Move unchecked to Saved ›  │
└──────────────────────────────────────────────────────────────┘
```

| Control | Behavior |
|---------|----------|
| **Select All** checkbox | Toggles all items selected/deselected. Label shows total count. |
| **"Move unchecked to Saved"** link | Moves all unchecked items to Saved for Later list. Only visible when at least 1 item is unchecked. Uses existing `handleSaveForLater` handler. |

---

## Checkout Button

### CartOrderSummary Changes

| State | Button Text | Behavior |
|-------|------------|----------|
| Normal (no B2B) | `CHECKOUT` | Proceeds with all items |
| B2B, all selected | `CHECKOUT (7 items)` | Proceeds with all items |
| B2B, partial | `CHECKOUT (4 of 7 items)` | Proceeds with selected items only |
| B2B, none selected | `CHECKOUT (0 items)` | **Disabled** + message below |

### Empty Selection Message
When no items are checked, the Checkout button is disabled and a message appears:
> "Select at least one item to check out"

Styled as `text-xs text-amber-600` (light) / `text-[#ff6b6b]` (dark).

---

## Checkout Flow

| Step | Behavior |
|------|----------|
| 1. Click Checkout | Filter `activeCartItems` to selected items only → `checkoutCartItems` |
| 2. Route to checkout | Pass filtered items to CheckoutPage/FurnitureCheckoutPage |
| 3. Furniture routing | Evaluate White Glove items in **selected** items, not full cart |
| 4. Place order | `orderData` snapshots only the selected/placed items |
| 5. After order | Unchecked items remain in `cart.cartItems`. `selectedForCheckout` resets to include all remaining items. |

---

## State Management

### In App.jsx

```js
// Set of item keys selected for checkout (all checked by default)
const [selectedForCheckout, setSelectedForCheckout] = useState(new Set());

// Filtered items for checkout (null = use full cart)
const [checkoutCartItems, setCheckoutCartItems] = useState(null);
```

### Initialization
When `isB2B && b2bSelectiveCheckout`, the Set is initialized to include all item keys.
Re-initialized when `activeCartItems.length` changes (items added/removed).

### Toggle Handler
```js
const handleToggleCheckoutSelection = (itemKey) => {
  setSelectedForCheckout(prev => {
    const next = new Set(prev);
    next.has(itemKey) ? next.delete(itemKey) : next.add(itemKey);
    return next;
  });
};
```

### Config Export
`selectedForCheckout` is **ephemeral UI state** — not included in config export/import.

---

## Edge Cases

| Case | Behavior |
|------|----------|
| **Nothing checked** | Checkout button disabled, warning message shown |
| **All checked** | Normal checkout behavior, button shows `(7 items)` |
| **Single item in cart** | Checkbox still renders (B2B may want to defer it) |
| **Move unchecked to Saved** | Each unchecked item → `handleSaveForLater()`. Items leave cart, appear in Saved for Later. |
| **Cart mutations** | `useEffect` on item count re-initializes Set to include new items |
| **Non-B2B user** | No checkboxes, no bulk controls, no button changes |
| **Feature toggled off** | All B2B-selective UI disappears immediately |
| **Donation items** | No checkbox — always included in checkout |
| **Gift items** | Checkbox renders normally — gift flag is independent |
| **Protection plans** | Plan follows its item — if item unchecked, plan excluded too |

---

## Acceptance Criteria

- [ ] Setting `b2bSelectiveCheckout` toggles feature on/off in Control Panel
- [ ] Checkboxes only appear when B2B account is active AND setting is on
- [ ] All items checked by default
- [ ] Unchecking items excludes them from checkout
- [ ] Checkout button shows count: `CHECKOUT (N of M items)`
- [ ] Empty selection disables button with warning message
- [ ] "Select All" checkbox toggles all items
- [ ] "Move unchecked to Saved" moves items to Saved for Later list
- [ ] After order placement, unchecked items remain in cart
- [ ] Furniture checkout routing evaluates selected items, not full cart
- [ ] Renders correctly in Today and Patina modes
- [ ] Dark mode passes WCAG AA contrast (verified for PB, WE, WS)
- [ ] Feature off = no UI changes from current behavior
- [ ] Non-B2B users see no changes regardless of setting
