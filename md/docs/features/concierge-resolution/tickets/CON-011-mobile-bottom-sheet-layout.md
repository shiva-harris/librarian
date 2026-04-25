# REQ-CON-011: Mobile: Bottom Sheet Layout

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-011 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: On mobile viewports, the ConciergePanel renders as a bottom sheet, consistent with how the standard flyout behaves on mobile. The bottom sheet slides up from the bottom of the viewport. Acceptance Criteria: • On viewports narrower than the mobile breakpoint, the panel renders as a bottom sheet. • The bottom sheet slides up from the viewport bottom. • All resolution actions and alternatives are accessible within the bottom sheet layout. • Scroll behavior works correctly for content that exceeds the sheet height. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-011_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
