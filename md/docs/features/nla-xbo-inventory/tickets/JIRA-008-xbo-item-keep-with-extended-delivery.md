# JIRA-008: XBO item keep with extended delivery

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-008 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-008 — XBO Item Keep with Extended Delivery User Story: As a customer, I want the option to keep a backordered item and accept the longer wait, so I can still get the exact product I originally chose. Requirements: Each XBO item displays a Keep action button (in addition to Remove and Swap). Clicking Keep confirms that the customer accepts the extended delivery timeline. The item remains in the order with the XBO delivery date displayed. After keeping, the flyout advances to the next unresolved item or closes. No changes are made to the item's price, quantity, or other attributes. Acceptance Criteria: • Clicking Keep retains the item in the order with the extended delivery date. • No price or quantity changes occur. • Flyout advances or closes appropriately. Note: The Keep option is not available for NLA items (zero stock means the item cannot be fulfilled at all). Keep is exclusive to XBO. --- JIRA-005 — XBO Item Detection and Display User Story: As a customer, I want to know when a

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-008_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
