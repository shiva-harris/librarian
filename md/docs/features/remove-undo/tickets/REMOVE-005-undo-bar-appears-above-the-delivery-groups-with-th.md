# REQ-REMOVE-005: Undo bar appears above the delivery groups with the message:

> Created: 2026-04-13 | Feature: Remove Item with Undo

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-REMOVE-005 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Requirements REQ-REMOVE-001 -- "Remove" action link on each cart item row. Hover state transitions to red (hover:text-red-600). REQ-REMOVE-002 -- Inline confirmation step for standard items: "Remove this item?" with "Yes, remove" (red, semibold) and "Keep" actions. Clicking "Keep" cancels the removal and restores the normal action bar. REQ-REMOVE-003 -- Special items (gift cards, swatches, donations) bypass the confirmation dialog and remove on first click. REQ-REMOVE-004 -- On confirmed removal, the item is immediately removed from the cart. Cart totals (subtotal, tax, shipping, quantity badge) update instantly. REQ-REMOVE-005 -- Undo bar appears above the delivery groups with the message: "{name} has been removed from your cart." Copy adapts per patina via copy resolver(DS, 'cart.removedFromCart'). REQ-REMOVE-006 -- "Undo" action on the bar: restores the removed item to the cart via onRestoreCartItem. Cart totals revert to include the restored item. REQ-REMOVE-007 -- "Save for Later" action on the bar: restores the item then immediately moves it to SFL (restore + save in sequence with a 50ms delay). REQ-REMOVE-008 -- Dismiss (X) button to manually close the undo bar. REQ-REMOVE-009 -- Auto-dismiss after 8 seconds via setTimeout in a useEffect hook. Timer resets if a new removal occurs. REQ-REMOVE-010 -- Single-notification model: only the most recent removal is Remove Item wi

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-REMOVE-005_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
