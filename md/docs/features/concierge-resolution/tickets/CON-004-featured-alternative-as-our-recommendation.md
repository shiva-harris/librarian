# REQ-CON-004: Featured Alternative as "Our Recommendation"

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-004 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: When alternatives are available for an NLA or XBO item, the top-ranked alternative is presented as a featured recommendation with the label "Our recommendation" and a primary CTA button. This framing positions the alternative as a curated suggestion rather than a fallback. Acceptance Criteria: • The first alternative is visually elevated with "Our recommendation" label. • A primary CTA (e.g., "Choose this instead") is displayed for the featured alternative. • The featured alternative shows product image, name, price, and delivery estimate. • Clicking the primary CTA swaps the item (same behavior as standard flyout swap). ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
