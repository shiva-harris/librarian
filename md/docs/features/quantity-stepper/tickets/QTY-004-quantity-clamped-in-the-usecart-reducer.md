# REQ-QTY-004: Quantity clamped in the `useCart` reducer:

> Created: 2026-04-13 | Feature: Quantity Stepper

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-QTY-004 |
| **Epic** | Cart Operations |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Quantity Stepper > Source ticket: PATINA-027 Requirements REQ-QTY-001 -- Stepper renders as a bordered inline-flex row: [- ] qty [+] with Minus and Plus Lucide icons. REQ-QTY-002 -- Minus button disabled (visually muted, no click) at quantity 1. At quantity 1, the minus button renders as a Trash2 icon and triggers the remove item flow on click. REQ-QTY-003 -- Plus button disabled at quantity 10 (max per SKU). REQ-QTY-004 -- Quantity clamped in the useCart reducer: Math.max(1, Math.min(10, qty)). Values outside this range are silently corrected. REQ-QTY-005 -- Every quantity change triggers immediate cart total recalculation (subtotal, tax, estimated shipping).

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-QTY-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
