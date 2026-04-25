# JIRA-013: Group summary screen for multiple affected items

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-013 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-013 — Group Summary Screen for Multiple Affected Items User Story: As a customer with multiple inventory issues in my order, I want to see all affected items at a glance before resolving them one by one, so I understand the full scope of the problem. Requirements: When 2 or more items have inventory issues, the flyout first displays a group summary screen listing all affected items. Items are organized by issue type (NLA, XBO, Partial Availability). Each item in the summary shows: product thumbnail, name, and issue type badge. The customer clicks into an individual item to see its detail view with resolution options. After resolving one item, the flyout advances to the next unresolved item's detail view. A progress indicator shows how many items remain (e.g., "Resolving 2 of 4 items"). When all items are resolved, the flyout closes automatically. Acceptance Criteria: • Group summary displays when 2+ items have issues. • Items are grouped by issue type. • Clicking an item opens its d

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-013_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
