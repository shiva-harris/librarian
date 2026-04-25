# REQ-CON-012: 1% Random Trigger Compatibility

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-012 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: The 1% random inventory trigger (used for demo/testing purposes) works identically with the ConciergePanel. When in Patina mode and the random trigger fires, the ConciergePanel renders instead of the standard flyout. No special handling is required. Acceptance Criteria: • Random trigger fires at the same 1% rate regardless of styling mode. • In Patina mode, the random trigger renders the ConciergePanel. • In Today, the random trigger renders the standard flyout. • Resolution behavior is identical regardless of trigger source. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-012_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
