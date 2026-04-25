# REQ-CON-006: Backorder Items: Calm Delivery Date Update

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-006 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | displays as a calm delivery date message |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: Backorder (XBO) items are presented with a calm delivery date update rather than a yellow warning badge. The copy frames the delay as a delivery timeline update, not an error or problem. Acceptance Criteria: • XBO status displays as a calm delivery date message (e.g., "Delivery now expected by [date]"). • No yellow warning badges, caution icons, or urgent language appear. • The three resolution options (keep, swap, remove) are presented with warm, clear labels. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
