# JIRA-002: NLA item detection and display

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-002 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-002 — NLA Item Detection and Display User Story: As a customer, I want to be clearly informed when an item in my order is no longer available, so I understand why I need to take action before I can complete checkout. Requirements: When an inventory reservation response indicates an item is No Longer Available (NLA) — meaning zero units are available — the item is flagged for resolution. The flyout displays the NLA item with: - Product image - Product name and SKU - Original price - A clear status message (e.g., "This item is no longer available") The item's unavailable status is visually distinct (e.g., a badge, icon, or color treatment) so the customer immediately understands the problem. If multiple items are NLA, all are collected and presented (see JIRA-013 for group summary). Acceptance Criteria: • NLA items returned from the inventory reservation API are correctly identified and displayed. • Each NLA item shows product image, name, SKU, price, and an unavailable status message

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
