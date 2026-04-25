# REQ-CON-002: Shared Business Logic Hooks

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-002 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: The ConciergePanel uses the same useFlyoutState and useFlyoutLogic hooks as the standard flyout. No business logic is duplicated or modified. The ConciergePanel is a presentation-layer replacement only. Acceptance Criteria: • ConciergePanel imports and consumes useFlyoutState and useFlyoutLogic directly. • No new state management or resolution logic is introduced. • All resolution actions (remove, swap, keep, accept partial) produce identical cart mutations whether executed from the ConciergePanel or the standard flyout. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
