# JIRA-015: Express Checkout: trigger on page load

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-015 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-015 — Express Checkout: Trigger on Page Load User Story: As a customer using Express Checkout, I want inventory issues to surface immediately when the page loads, so I'm not surprised by problems late in the checkout flow. Requirements: In Express Checkout, inventory reservation happens automatically on page load to populate delivery date estimates. If the reservation response contains NLA, XBO, or partial availability items, the flyout triggers immediately. The flyout appears before the customer interacts with any checkout fields. After resolving all items, checkout proceeds normally with the corrected order. Acceptance Criteria: • Flyout triggers automatically on Express Checkout page load when inventory issues exist. • Customer resolves items before interacting with checkout. • Checkout proceeds normally after resolution. --- JIRA-016 — SPARC Checkout: Trigger After Shipping Address User Story: As a customer in regular checkout, I want to know about inventory issues as soon as my

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-015_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
