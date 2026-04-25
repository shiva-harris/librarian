# REQ-CON-009: Copy Sourced from copy system Concierge Keys

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-009 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | message |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: All user-facing copy in the ConciergePanel is sourced from copy resolver using concierge.* keys. No copy is hardcoded in the component. This allows centralized copy management and future localization. Acceptance Criteria: • Every label, heading, status message, and CTA in the ConciergePanel uses a concierge.* key from copy resolver. • No hardcoded strings appear in the ConciergePanel component source. • Copy keys cover: greeting, NLA status, XBO status, partial status, recommendation label, more options label, resolution CTAs, progress text, and confirmation message. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-009_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
