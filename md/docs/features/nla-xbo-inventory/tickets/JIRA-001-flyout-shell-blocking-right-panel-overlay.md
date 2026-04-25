# JIRA-001: Flyout shell: blocking right-panel overlay

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-001 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-001 — Flyout Shell: Blocking Right-Panel Overlay User Story: As a customer in checkout, I want to see a clear, focused panel when there are inventory issues with my order, so I can resolve them without distraction before completing my purchase. Requirements: When one or more items have inventory issues (NLA, XBO, or partial availability), a flyout panel slides in from the right side of the viewport. The flyout is blocking — the customer cannot interact with the checkout page behind it. The background is visually dimmed or overlaid to indicate it is inactive. There is no close button (X) on the flyout. The customer cannot dismiss it by clicking outside, pressing Escape, or any other means. The only way to close the flyout is to resolve every affected item. The flyout has a header area identifying the nature of the issue (e.g., "Items Needing Your Attention"). The flyout has a scrollable body area for item display and resolution controls. The flyout has a footer area for primary actio

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
