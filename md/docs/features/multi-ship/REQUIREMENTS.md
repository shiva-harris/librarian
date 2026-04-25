# Multi-Ship — Requirements

> Feature: multi-ship | Source: PATINA-069 | Status: Done (v0.9.50+)

## Description

Per-item address assignment for orders shipping to multiple destinations. The holiday
gifting use case: a customer buys 6 items and ships 3 to their mother, 2 to a friend, and
1 to themselves. A right-sliding flyout panel lets the customer assign any saved address
to each cart item individually. When 2+ unique addresses are assigned, checkout regroups
delivery sections by destination address.

Surfaced via a "Ship to Multiple Addresses" link on the checkout page. Requires `holidayMode`
to be active for the link to appear.

---

## Requirements

### Panel Access

1. "Ship to Multiple Addresses" link appears on the checkout page when `holidayMode` is on.
2. Clicking the link opens the `MultiShipPanel` flyout from the right.
3. The flyout slides in with `flyout-slide-in` CSS animation.
4. Width: `desktopWidth` vw on desktop (default 28%), 100vw on mobile.
5. Mobile: 95vh height with bottom-anchored sheet-up positioning.
6. Desktop: full viewport height, pinned to the right edge.

### Item List

7. All shippable cart items are listed with product thumbnail, name, and quantity.
8. NLA (No Longer Available) items are filtered out — they cannot be shipped.
9. Each item has a "Ship to:" dropdown populated with the first 10 saved addresses.
10. The dropdown shows address name + street, city, state, ZIP for standard addresses.
11. Registrant addresses show "Registry Address" label instead of street details.
12. Default selection: the checkout's currently selected shipping address.

### Address Assignment

13. Changing an item's dropdown calls `onAddressChange(itemKey, addressId)`.
14. State tracked via `itemAddressMap` in App.jsx: `{ itemKey: addressId }` per-item overrides.
15. `itemKey` is derived from `item.itemNum` (scenario items) or `item.id` (builder items).

### Shipping Summary

16. When 2+ unique addresses are assigned, a "Shipping Summary" section appears below
    the item list.
17. Each address group card shows: recipient name, street address (or "Registry Address"),
    item count, estimated delivery window, and subtotal.
18. Delivery date estimates rotate through 4 hardcoded windows for demo purposes.
19. If fewer than 2 unique addresses, a hint appears: "Select different addresses for
    at least two items to see a shipping summary."

### Footer

20. "Apply Shipping Addresses" button in the footer commits the assignments and closes
    the flyout.
21. Button uses brand CTA color with adapted dark mode colors.

### Flyout Dismissal

22. Backdrop overlay (black/50 opacity) — click to close.
23. Close button (X) in the brand-colored header.
24. No Escape key handler on the panel itself (backdrop click is the secondary dismiss).

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `holidayMode` | boolean | `false` | Must be on for the "Ship to Multiple Addresses" link to appear |
| `desktopWidth` | number | `28` | Flyout width as % of viewport on desktop |
| `modalDisplay` | string | `flyout` | Display mode (flyout vs popup) |
| `darkMode` | boolean | `false` | Dark mode adaptation for panel surfaces |

## Copy Keys

| Key | Section | Default |
|-----|---------|---------|
| `modal.addressBook.heading` | modal | "Address Book" |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-MULTISHIP` | Multi-ship per-item address assignment flyout |

---

## Dark Mode Notes

- Panel background uses `bg-[#1a1714]` in dark mode, white in light mode.
- Item cards use `bg-[#242120]` with `border-[#3a3530]` in dark mode.
- Select dropdowns adapt: `bg-[#2e2a27]` background with `border-[#3a3530]`.
- Header bar always uses `adaptedCtaColor` (brand-colored), so it works in both modes.
- Text colors switch to `text-gray-100` for primary, `text-gray-400` for secondary.

## Mobile Notes

- Panel renders at 95vh height, anchored to bottom of viewport (sheet-up pattern).
- Full-width (100vw) via `useMobileLayout()` hook.
- Product thumbnails remain at 80px (sufficient for touch context).
- Address dropdowns go full-width in the single-column layout.

## Technical Notes

- **Component:** `src/components/checkout/MultiShipPanel.jsx`
- **State:** `itemAddressMap` in App.jsx — per-item address overrides
- **Grouping:** `groupCartItemsByAddress()` in CheckoutPage.jsx reorganizes delivery groups
  by destination when 2+ unique addresses exist
- **Address data:** First 10 of 100 addresses from `generateRandomAddresses()` in `src/data/addresses.js`
- **Patina support:** Uses `getToneStyle(DS)` for font/casing, `getPatinaCtaColor(DS)` for buttons
- **Delivery estimates:** Hardcoded rotating windows for demo (not calculated from real data)
