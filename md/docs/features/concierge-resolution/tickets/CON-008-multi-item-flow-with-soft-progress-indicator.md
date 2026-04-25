# REQ-CON-008: Multi-Item Flow with Soft Progress Indicator

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-008 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: When multiple items need resolution, the ConciergePanel walks through items one at a time with a soft progress indicator (e.g., subtle dots or "1 of 3" text). The experience feels like a guided conversation, not a queue of error dialogs. Acceptance Criteria: • Items are presented one at a time, not as a batch list. • A progress indicator shows current position and total items (e.g., dots, step counter). • The progress indicator uses muted, understated styling consistent with the Patina palette. • After resolving one item, the panel transitions smoothly to the next. • After the last item is resolved, the panel closes with a warm confirmation. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-008_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
