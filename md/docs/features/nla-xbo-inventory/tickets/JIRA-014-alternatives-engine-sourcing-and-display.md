# JIRA-014: Alternatives engine: sourcing and display

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-014 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-014 — Alternatives Engine: Sourcing and Display User Story: As a customer, I want to see relevant, in-stock alternatives to my unavailable item, so I have good options to choose from without searching the catalog myself. Requirements: For each NLA, XBO, or partially available item, the system sources up to 4 in-stock alternative products. Alternatives are displayed in a vertical stacked list within the item's detail view. Each alternative card shows: - Product image - Product name - Price (and sale price if applicable) - Availability / delivery estimate Alternatives should be relevant to the original item (same category, similar style/function, comparable price range). If no alternatives are available, the alternatives section shows a message (e.g., "No similar items currently in stock") and the only resolution option is Remove (for NLA) or Remove/Keep (for XBO). Alternatives must be genuinely in stock — do not show items that are themselves NLA or XBO. Acceptance Criteria: • Up to

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-014_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
