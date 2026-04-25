# NLA-013: JIRA-013 — Group Summary Screen for Multiple Affected Items

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | NLA-013 |
| **Title** | JIRA-013 — Group Summary Screen for Multiple Affected Items |
| **Epic / Theme** | Inventory Resolution |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer with multiple inventory issues in my order, I want to see all affected items at a glance before resolving them one by one, so I understand the full scope of the problem.

**Requirements:**

**Acceptance Criteria:**

**Note:** When only a single item has an issue, the flyout skips the group summary and goes directly to the item's detail view.

## Acceptance Criteria

- [x] Group summary displays when 2+ items have issues.
- [x] Items are grouped by issue type.
- [x] Clicking an item opens its detail/resolution view.
- [x] Progress indicator reflects current state.
- [x] Flyout closes after the last item is resolved.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

_Screenshots pending — run the feature screenshot script to generate._

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
