# NLA-017: JIRA-017 — SPARC Checkout: Re-Trigger on Quantity Change

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | NLA-017 |
| **Title** | JIRA-017 — SPARC Checkout: Re-Trigger on Quantity Change |
| **Epic / Theme** | Inventory Resolution |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer who changes item quantities during checkout, I want to be informed if my new quantities exceed available stock, so I can adjust before placing my order.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Increasing quantity beyond stock triggers the flyout with partial availability.
- [x] Decreasing quantity does not trigger the flyout.
- [x] Resolution options are identical to the initial partial availability flow.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/nla-017-jira-017-sparc-checkout-re-trigger-on-quantity-change.png)
![Dark mode](../screenshots/nla-017-jira-017-sparc-checkout-re-trigger-on-quantity-change-dark.png)
![Mobile](../screenshots/nla-017-jira-017-sparc-checkout-re-trigger-on-quantity-change-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
