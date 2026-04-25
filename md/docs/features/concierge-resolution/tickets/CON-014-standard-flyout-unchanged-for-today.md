# REQ-CON-014: Standard Flyout Unchanged for Today

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-014 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: The standard flyout (Flyout.jsx, FlyoutContainer.jsx, and all child components) is completely unchanged for Today styling mode. The ConciergePanel is additive; it does not modify existing flyout behavior. Acceptance Criteria: • Today mode renders the standard flyout with no visual or behavioral changes. • • No regressions in standard flyout functionality after ConciergePanel is added. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-014_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
