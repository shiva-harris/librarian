# REQ-CON-007: Partial Stock: Solution-First Framing

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-007 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: Partial availability items are presented with solution-first language: "We have X of Y" followed by the resolution options. The framing leads with what is available rather than what is missing. Acceptance Criteria: • Partial stock message leads with available quantity (e.g., "We have 3 of the 5 you wanted"). • Resolution options are clearly presented: ship what we have, find a replacement, or remove. • No deficit-focused language (e.g., "2 items short" or "insufficient stock"). ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-007_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
