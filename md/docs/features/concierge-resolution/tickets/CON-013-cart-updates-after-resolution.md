# REQ-CON-013: Cart Updates After Resolution

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-013 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: After all decisions are applied through the ConciergePanel, the cart updates correctly. Subtotal, tax, shipping, and promo eligibility are recalculated. This is guaranteed by the shared useFlyoutLogic hooks and requires no ConciergePanel-specific logic. Acceptance Criteria: • Removing an item updates the cart total, tax, and shipping. • Swapping an item updates the cart with the replacement item's price and delivery. • Accepting a partial quantity adjusts the line item quantity and recalculates totals. • Promo codes are re-evaluated against the updated cart contents. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-013_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
