# JIRA-012: Partial availability: swap for alternative

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-012 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-012 — Partial Availability: Swap for Alternative User Story: As a customer, I want to swap a partially available item for a similar product that has full stock, so I can get the quantity I originally wanted. Requirements: When alternatives are available, up to 4 in-stock alternatives are displayed (see JIRA-014). Selection and swap behavior is identical to JIRA-004. The replacement item should be evaluated against the customer's original requested quantity to confirm availability. Acceptance Criteria: • Same as JIRA-004, applied to partially available items. --- JIRA-004 — NLA Item Swap with In-Stock Alternative User Story: As a customer, I want to replace an out-of-stock item with a similar in-stock product, so I can still get something I want without leaving checkout. Requirements: When alternatives are available for an NLA item, up to 4 in-stock alternatives are displayed in a vertical stacked list below the NLA item's details (see JIRA-014 for alternatives sourcing). The custome

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-012_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
