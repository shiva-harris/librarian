# JIRA-010: Partial availability: accept reduced quantity

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-010 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-010 — Partial Availability: Accept Reduced Quantity User Story: As a customer, I want to accept whatever quantity is available rather than lose the item entirely, so I can still get some of what I ordered. Requirements: A clearly labeled Accept (or "Continue with [N] available") button is displayed. Clicking Accept updates the item's quantity to the available amount. The order subtotal, tax, and shipping recalculate based on the new quantity. The flyout advances or closes after acceptance. Acceptance Criteria: • Item quantity is updated to the available amount after acceptance. • Order totals reflect the reduced quantity. • Flyout advances or closes. --- JIRA-011 — Partial Availability: Remove Item User Story: As a customer, I want to remove a partially available item entirely if the reduced quantity doesn't meet my needs, so I can move on with the rest of my order. Requirements: A Remove button is displayed alongside the Accept option. Behavior is identical to NLA/XBO removal (JIRA

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-010_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
