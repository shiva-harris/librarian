# JIRA-009: Partial availability detection and display

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-009 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-009 — Partial Availability Detection and Display User Story: As a customer, I want to know when only some of my requested quantity is available, so I can decide how to adjust my order. Requirements: When an inventory reservation response indicates an item is partially available — the customer requested N units but only M are in stock (where 0 < M < N) — the item is flagged for resolution. The flyout displays the partially available item with: - Product image, name, SKU, price - The requested quantity vs. available quantity (e.g., "You requested 5 — only 3 are available") - A clear visual indicator of the shortfall Partial availability items offer three resolution options: Accept reduced quantity, Remove, or Swap (see JIRA-010, JIRA-011, JIRA-012). Acceptance Criteria: • Items where available quantity < requested quantity are correctly identified. • Both the requested and available quantities are clearly displayed. • All three resolution options are presented. --- JIRA-012 — Partial

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-009_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
