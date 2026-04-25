# FUR-028: Remove confirmation dialog for item removal

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-028 |
| **Epic** | Furniture & White Glove |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-028 — Remove Confirmation Dialog User Story: As a buyer, I want a confirmation step before removing an item from my furniture order, so I don't accidentally delete something from a high-value cart. Requirements: Clicking "Remove" on a cart item triggers a confirmation dialog before deletion. The dialog shows the item name and asks the buyer to confirm. Cancel returns to the checkout without changes. Confirm removes the item and recalculates totals. Acceptance Criteria: • Remove button triggers confirmation dialog. • Cancel preserves the item. • Confirm removes the item and updates totals. --- FUR-009 — ProtectionPlanCard: Add/Remove Toggle User Story: As a buyer, I want a clear, reversible way to add or remove a protection plan, so I don't feel pressured into a decis

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-028_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
