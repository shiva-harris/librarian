# REQ-QTY-010: Line total updates immediately: `(effectivePrice + personalizationPrice) * qty`.

> Created: 2026-04-13 | Feature: Quantity Stepper

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-QTY-010 |
| **Epic** | Cart Operations |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

> Source ticket: PATINA-027 Per-item quantity stepper on cart item rows. Inline [-] N [+] control with increment and decrement buttons. Min 1, max 10 per SKU (clamped in the useCart reducer). The minus button transforms into a trash icon at quantity 1 -- clicking it triggers the remove-with-confirmation flow instead of decrementing to 0. Cart totals (subtotal, tax, shipping) update in real time on every quantity change. Special items (free swatches) suppress the stepper entirely and show static "Quantity: X" text instead. Gift cards and donations show the standard stepper. Direct numeric input is not implemented -- quantity changes are button-only. Requirements REQ-QTY-001 -- Stepper renders as a bordered inline-flex row: [- ] qty [+] with Minus and Plus Lucide icons. REQ-QTY-002 -- Minus button disabled (visually muted, no click) at quantity 1. At quantity 1, the minus button renders as a Trash2 icon and triggers the remove item flow on click. REQ-QTY-003 -- Plus button disabled at quantity 10 (max per SKU). REQ-QTY-004 -- Quantity clamped in the useCart reducer: Math.max(1, Math.min(10, qty)). Values outside this range are silently corrected. REQ-QTY-005 -- Every quantity change triggers immediate cart total recalculation (subtotal, tax, estimated shipping). REQ-QTY-006 -- Free swatches: no stepper shown. Renders static "Quantity: X" text (text-xs font-medium). REQ-QTY-007 --

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-QTY-010_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
