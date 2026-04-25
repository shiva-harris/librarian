# NLA-003: JIRA-003 — NLA Item Removal

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | NLA-003 |
| **Title** | JIRA-003 — NLA Item Removal |
| **Epic / Theme** | Inventory Resolution |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer, I want to remove an out-of-stock item from my order, so I can continue checking out with my remaining items.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Advances to the next unresolved item (if others remain), or
- [x] Closes automatically (if this was the last/only item)
- [x] Clicking Remove deletes the item from the order permanently.
- [x] Item does not appear in Save for Later after removal.
- [x] Order totals update correctly after removal.
- [x] Flyout advances to next item or closes if none remain.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- JIRA-019
- JIRA-018

## Screenshots

_Screenshots pending — run the feature screenshot script to generate._

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
