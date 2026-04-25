# JIRA-020: Empty cart handling: all items removed

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-020 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-020 — Empty Cart Handling: All Items Removed User Story: As a customer who had to remove all items due to inventory issues, I want a clear path to continue shopping, so I'm not stuck on a broken checkout page. Requirements: If the customer removes every item in the order via the flyout (and does not swap any), the flyout closes and the customer is redirected to the empty cart page. The empty cart page displays a message and a "Continue Shopping" (or equivalent) call to action. If the customer swaps at least one item, checkout continues normally with the replacement(s) — this scenario does not apply. Edge case: if the order contained a single item and it was NLA, the flyout shows that single item. Removing it results in redirect to empty cart. Acceptance Criteria: • Removing all items redirects to the empty cart page. • Empty cart page has a clear "Continue Shopping" action. • Swapping at least one item keeps the customer in checkout. --- JIRA-013 — Group Summary Screen for Multiple

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-020_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
