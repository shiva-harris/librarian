# JIRA-007: XBO item swap with in-stock alternative

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-007 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-004 — NLA Item Swap with In-Stock Alternative User Story: As a customer, I want to replace an out-of-stock item with a similar in-stock product, so I can still get something I want without leaving checkout. Requirements: When alternatives are available for an NLA item, up to 4 in-stock alternatives are displayed in a vertical stacked list below the NLA item's details (see JIRA-014 for alternatives sourcing). The customer can select one alternative by clicking/tapping on it. The selected alternative is visually highlighted. A Swap button becomes active once an alternative is selected. Clicking Swap replaces the NLA item with the selected alternative in the order. The replacement item inherits the original item's quantity (if the alternative has sufficient stock). After swapping, the flyout advances to the next unresolved item or closes. The order summary updates with the replacement item's price and delivery estimate. Acceptance Criteria: • Up to 4 alternatives display in a vertical

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-007_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
