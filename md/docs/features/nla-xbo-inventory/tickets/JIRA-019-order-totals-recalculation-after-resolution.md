# JIRA-019: Order totals recalculation after resolution

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-019 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-019 — Order Totals Recalculation After Resolution User Story: As a customer, I want my order totals to be accurate after inventory changes, so I know exactly what I'm paying before I place my order. Requirements: After any resolution action (remove, swap, accept partial qty), the order is immediately recalculated: - Subtotal reflects added/removed/swapped items and quantity changes. - Tax is recalculated based on the updated subtotal and items. - Shipping is recalculated if the item mix or delivery methods changed. - Promos and discounts are re-evaluated against the updated items (a promo may no longer apply if the qualifying item was removed). Recalculation happens before the flyout advances to the next item (so running totals are always accurate). The checkout order summary reflects the final state after all resolutions. Acceptance Criteria: • Subtotal, tax, shipping, and promos are all recalculated after each resolution. • Order summary on the checkout page shows correct totals a

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-019_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
