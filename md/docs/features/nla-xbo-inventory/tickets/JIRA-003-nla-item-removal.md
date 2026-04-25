# JIRA-003: NLA item removal

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-003 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-003 — NLA Item Removal User Story: As a customer, I want to remove an out-of-stock item from my order, so I can continue checking out with my remaining items. Requirements: Each NLA item in the flyout displays a Remove action button. Clicking Remove permanently deletes the item from the order. The item is not moved to Save for Later. After removal, the flyout either: - Advances to the next unresolved item (if others remain), or - Closes automatically (if this was the last/only item) The order summary, subtotal, tax, and shipping are recalculated to reflect the removal (see JIRA-019). A toast notification confirms the removal (see JIRA-018). Acceptance Criteria: • Clicking Remove deletes the item from the order permanently. • Item does not appear in Save for Later after removal. • Order totals update correctly after removal. • Flyout advances to next item or closes if none remain. --- JIRA-006 — XBO Item Removal User Story: As a customer, I want to remove a backordered item from my o

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
