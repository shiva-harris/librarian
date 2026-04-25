# JIRA-011: Partial availability: remove item

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-011 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-011 — Partial Availability: Remove Item User Story: As a customer, I want to remove a partially available item entirely if the reduced quantity doesn't meet my needs, so I can move on with the rest of my order. Requirements: A Remove button is displayed alongside the Accept option. Behavior is identical to NLA/XBO removal (JIRA-003): permanent deletion, order recalculation, flyout advance/close. Acceptance Criteria: • Same as JIRA-003, applied to partially available items. --- JIRA-012 — Partial Availability: Swap for Alternative User Story: As a customer, I want to swap a partially available item for a similar product that has full stock, so I can get the quantity I originally wanted. Requirements: When alternatives are available, up to 4 in-stock alternatives are displayed (see JIRA-014). Selection and swap behavior is identical to JIRA-004. The replacement item should be evaluated against the customer's original requested quantity to confirm availability. Acceptance Criteria: • S

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-011_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
