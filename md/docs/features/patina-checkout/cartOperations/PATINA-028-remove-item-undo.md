# PATINA-028: Remove Item with Undo Bar


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-028 |
| **Title** | Remove item with undo bar (8s auto-dismiss) |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `CartPage.jsx` + `CartItemRow.jsx` |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

When a user removes an item from the cart, show a dismissible undo bar with approximately
8-second auto-dismiss. The item is visually removed immediately but can be restored by
clicking "Undo." The bar also offers a "Save for Later" action.

### Source Requirements
- REQ-CART-002: Remove items with undo opportunity (dismissible bar, ~8 second auto-dismiss)

## Acceptance Criteria

- [x] "Remove" link/button on each cart item row (with inline confirmation step via `confirmDelete` state)
- [x] Item visually removed from cart immediately on click
- [x] Undo bar appears with item name: "{name} has been removed from your cart."
- [x] Clicking "Undo" restores the item via `onRestoreCartItem`
- [x] "Save for Later" action on the bar: restores then immediately saves for later
- [x] Dismiss (X) button to manually close the bar
- [x] Bar auto-dismisses after 8 seconds (`setTimeout` in `useEffect`)
- [x] Cart totals update immediately on remove (and revert on undo)
- [ ] Multiple removes can be undone independently — **partial**: only the most recent removal is tracked (single `removedNotification` state, not a queue)

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `delivery.whiteGloveLabel` | delivery |
| `delivery.whiteGloveSublabel` | delivery |
| `delivery.shipToHomeLabel` | delivery |
| `delivery.shipToHomeSublabel` | delivery |
| `delivery.doorstepLabel` | delivery |
| `delivery.doorstepSublabel` | delivery |
| `delivery.perishableLabel` | delivery |
| `delivery.perishableSublabel` | delivery |
| `delivery.digitalLabel` | delivery |
| `delivery.digitalSublabel` | delivery |
| `delivery.bopisLabel` | delivery |
| `delivery.bopisSublabel` | delivery |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CartPage passes `DS` and `isDark` to all child components (CartItemRow, DeliveryGroup, CartOrderSummary).
- Brand color adaptation happens inline: `isDark ? darkBrand?.ui : brand?.primaryColor` for buttons, icons, and borders.
- Dark mode flyouts use `DS.darkColors.surfaceBg` (#242120) background and `#3a3533` borders.
- Quantity stepper restyled in dark mode via `.patina-dark .qty-stepper` CSS rules (dark backgrounds, warm borders).

## Mobile Notes

- CartPage uses `useMobileLayout()` hook to detect mobile/tablet and conditionally adjust layout.
- Item list stacks vertically on mobile; order summary moves below items via `flex-col` and `order:` CSS.
- Flyout width is dynamic: `w-[90vw]` on mobile vs `w-[480px]` on desktop.
- `isMobileLayout` passed through prop chain to DeliveryGroup, CartItemRow, CartOrderSummary for JS-level layout decisions.

## Technical Notes

- `handleRemoveWithNotification()` in CartPage captures the full item object before removal
- `removedNotification` state holds `{ itemNum, name, item, timestamp }`
- The undo bar renders between the holiday/sale banner area and the delivery groups

## Dark Mode / Font Scale

- Undo bar uses `bg-gray-100 border` with DS divider token — adapts to dark mode via `.patina-dark` wrapper
- Font sizes use relative units — fontScale applies automatically
