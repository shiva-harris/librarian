# NLA-019: JIRA-019 — Order Totals Recalculation After Resolution

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | NLA-019 |
| **Title** | JIRA-019 — Order Totals Recalculation After Resolution |
| **Epic / Theme** | Inventory Resolution |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer, I want my order totals to be accurate after inventory changes, so I know exactly what I'm paying before I place my order.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] **Subtotal** reflects added/removed/swapped items and quantity changes.
- [x] **Tax** is recalculated based on the updated subtotal and items.
- [x] **Shipping** is recalculated if the item mix or delivery methods changed.
- [x] **Promos and discounts** are re-evaluated against the updated items (a promo may no longer apply if the qualifying item was removed).
- [x] Subtotal, tax, shipping, and promos are all recalculated after each resolution.
- [x] Order summary on the checkout page shows correct totals after the flyout closes.
- [x] Promos that no longer qualify are removed; newly qualifying promos are applied.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/nla-019-jira-019-order-totals-recalculation-after-resolution.png)
![Dark mode](../screenshots/nla-019-jira-019-order-totals-recalculation-after-resolution-dark.png)
![Mobile](../screenshots/nla-019-jira-019-order-totals-recalculation-after-resolution-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
