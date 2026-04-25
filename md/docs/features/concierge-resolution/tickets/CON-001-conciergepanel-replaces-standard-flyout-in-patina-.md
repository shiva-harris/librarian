# REQ-CON-001: ConciergePanel Replaces Standard Flyout in Patina Mode

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-001 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: When DS.isPatina or DS.isWarm evaluates to true and the flyout trigger fires, the ConciergePanel component renders instead of the standard Flyout component. The ConciergePanel is a slide-in panel from the right side of the viewport with warm, conversational styling. Acceptance Criteria: • ConciergePanel renders when DS.isPatina or DS.isWarm is true. • Standard Flyout renders when neither condition is true. • The panel slides in from the right with a smooth transition. • The panel uses warm typography, generous spacing, and soft color treatments consistent with the Patina design language. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
