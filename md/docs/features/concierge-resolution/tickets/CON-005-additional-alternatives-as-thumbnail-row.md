# REQ-CON-005: Additional Alternatives as Thumbnail Row

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-005 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: Beyond the featured recommendation, remaining alternatives (up to 3 more) are displayed as a compact thumbnail row under a "More options" label. This keeps the panel focused on the recommended choice while still providing additional options. Acceptance Criteria: • Up to 3 additional alternatives appear as thumbnails below the featured recommendation. • The section is labeled "More options." • Clicking a thumbnail selects it and updates the swap CTA accordingly. • Thumbnails show product image and price. ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-005_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
