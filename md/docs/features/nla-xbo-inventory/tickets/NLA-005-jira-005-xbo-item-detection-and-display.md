# NLA-005: JIRA-005 — XBO Item Detection and Display

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | NLA-005 |
| **Title** | JIRA-005 — XBO Item Detection and Display |
| **Epic / Theme** | Inventory Resolution |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer, I want to know when an item in my order is extremely backordered, so I can decide whether the extended wait time is acceptable.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Product image
- [x] Product name and SKU
- [x] Price
- [x] The extended delivery estimate (e.g., "Estimated delivery: Jun 15 - Jul 2")
- [x] A clear status message (e.g., "This item is on extended backorder")
- [x] Items with delivery dates > 60 days from today are correctly identified as XBO.
- [x] The extended delivery date is clearly displayed.
- [x] All three resolution options (Remove, Swap, Keep) are presented.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- JIRA-006
- JIRA-007
- JIRA-008

## Screenshots

_Screenshots pending — run the feature screenshot script to generate._

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
