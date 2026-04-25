# REQ-CON-003: NLA Items: Warm "Sold Out" Treatment

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-003 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | displays as muted italic |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: NLA items in the ConciergePanel are shown with "Sold out" in muted italic text, not the standard red "OUT OF STOCK" badge. The tone is informational and calm rather than alarming. Acceptance Criteria: • NLA status displays as muted italic "Sold out" text. • No red badges, uppercase warnings, or exclamation marks appear. • Product image, name, and original price are still clearly visible. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
