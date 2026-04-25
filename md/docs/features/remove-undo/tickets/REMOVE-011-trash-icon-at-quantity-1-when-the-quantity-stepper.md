# REQ-REMOVE-011: Trash icon at quantity 1: when the quantity stepper's minus

> Created: 2026-04-13 | Feature: Remove Item with Undo

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-REMOVE-011 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Source ticket: PATINA-028 When a user removes an item from the cart, a two-step flow fires: first an inline confirmation prompt ("Remove this item? Yes, remove / Keep"), then -- on confirmation -- the item is visually removed and a dismissible undo bar appears at the top of the cart area. The bar shows the removed item's name, an "Undo" action to restore it, a "Save for Later" action, and a dismiss (X) button. The bar auto-dismisses after approximately 8 seconds. Special items (gift cards, swatches, donations) skip the confirmation dialog and remove immediately -- they are low-value and easily re-added. Only the most recent removal is tracked. Removing a second item before the first undo Requirements REQ-REMOVE-001 -- "Remove" action link on each cart item row. Hover state transitions to red (hover:text-red-600). REQ-REMOVE-002 -- Inline confirmation step for standard items: "Remove this item?" with "Yes, remove" (red, semibold) and "Keep" actions. Clicking "Keep" cancels the removal and restores the normal action bar. REQ-REMOVE-003 -- Special items (gift cards, swatches, donations) bypass the confirmation dialog and remove on first click. REQ-REMOVE-004 -- On confirmed removal, the item is immediately removed from the cart. Cart totals (subtotal, tax, shipping, quantity badge) update instantly. REQ-REMOVE-005 -- Undo bar appears above the delivery groups with the message: "

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-REMOVE-011_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
