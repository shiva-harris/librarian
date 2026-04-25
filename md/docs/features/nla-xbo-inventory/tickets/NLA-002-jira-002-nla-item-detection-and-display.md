# NLA-002: JIRA-002 — NLA Item Detection and Display

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | NLA-002 |
| **Title** | JIRA-002 — NLA Item Detection and Display |
| **Epic / Theme** | Inventory Resolution |
| **Priority** | P0 |
| **Status** | Done |

## Description

**User Story:** As a customer, I want to be clearly informed when an item in my order is no longer available, so I understand why I need to take action before I can complete checkout.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Product image
- [x] Product name and SKU
- [x] Original price
- [x] A clear status message (e.g., "This item is no longer available")
- [x] NLA items returned from the inventory reservation API are correctly identified and displayed.
- [x] Each NLA item shows product image, name, SKU, price, and an unavailable status message.
- [x] The status is visually distinct from available items.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- JIRA-013

## Screenshots

![Default](../screenshots/nla-002-jira-002-nla-item-detection-and-display.png)
![Dark mode](../screenshots/nla-002-jira-002-nla-item-detection-and-display-dark.png)
![Mobile](../screenshots/nla-002-jira-002-nla-item-detection-and-display-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
