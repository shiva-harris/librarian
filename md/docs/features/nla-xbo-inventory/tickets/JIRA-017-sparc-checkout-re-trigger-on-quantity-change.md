# JIRA-017: SPARC Checkout: re-trigger on quantity change

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-017 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-017 — SPARC Checkout: Re-Trigger on Quantity Change User Story: As a customer who changes item quantities during checkout, I want to be informed if my new quantities exceed available stock, so I can adjust before placing my order. Requirements: If a customer increases the quantity of an item after the initial successful reservation, a new reservation check is performed. If the updated quantity exceeds available stock, the flyout re-triggers showing the affected item as partially available. The customer resolves the partial availability using the standard options (accept reduced qty, remove, or swap). Decreasing quantity does not trigger the flyout (only increases that exceed stock). Acceptance Criteria: • Increasing quantity beyond stock triggers the flyout with partial availability. • Decreasing quantity does not trigger the flyout. • Resolution options are identical to the initial partial availability flow. --- JIRA-016 — SPARC Checkout: Trigger After Shipping Address User Story:

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-017_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
