# JIRA-018: Toast notification after resolution

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-018 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-018 — Toast Notification After Resolution User Story: As a customer, I want a brief confirmation after I've resolved inventory issues, so I know my changes were applied and I can continue with confidence. Requirements: After the last item is resolved and the flyout closes, a toast notification appears on the checkout page. The toast confirms the changes made (e.g., "Your cart has been updated to reflect available inventory"). The toast auto-dismisses after a reasonable duration (e.g., 5 seconds). The toast does not block any checkout interactions. For multiple resolutions, a single summary toast is shown (not one per item). Acceptance Criteria: • Toast appears on the checkout page after the flyout closes. • Toast auto-dismisses after ~5 seconds. • Toast does not block checkout interactions. • A single toast summarizes all changes. --- JIRA-019 — Order Totals Recalculation After Resolution User Story: As a customer, I want my order totals to be accurate after inventory changes, so I

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-018_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
