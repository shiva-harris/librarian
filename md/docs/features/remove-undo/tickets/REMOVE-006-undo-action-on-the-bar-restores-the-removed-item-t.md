# REQ-REMOVE-006: "Undo" action on the bar: restores the removed item to the

> Created: 2026-04-13 | Feature: Remove Item with Undo

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-REMOVE-006 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Remove Item with Undo > Source ticket: PATINA-028 Requirements REQ-REMOVE-001 -- "Remove" action link on each cart item row. Hover state transitions to red (hover:text-red-600). REQ-REMOVE-002 -- Inline confirmation step for standard items: "Remove this item?" with "Yes, remove" (red, semibold) and "Keep" actions. Clicking "Keep" cancels the removal and restores the normal action bar. REQ-REMOVE-003 -- Special items (gift cards, swatches, donations) bypass the confirmation dialog and remove on first click. REQ-REMOVE-004 -- On confirmed removal, the item is immediately removed from the cart. Cart totals (subtotal, tax, shipping, quantity badge) update instantly. REQ-REMOVE-005 -- Undo bar appears above the delivery groups with the message:

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-REMOVE-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
