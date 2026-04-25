# MEM-008: MEMPHIS-006: Item Restrictions

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MEM-008 |
| **Title** | MEMPHIS-006: Item Restrictions |
| **Epic / Theme** | Fulfillment |
| **Priority** | P1 |
| **Status** | Done |

## Description

The production subtitle says it clearly: **"Items shipped directly from manufacturer cannot be picked up at the distribution center."** The restriction is about fulfillment source, not size — items that drop-ship from a manufacturer never pass through the Memphis DC, so they can't be picked up there.

**Cart-level rule:** If ANY item in the cart is manufacturer-direct (White Glove or Doorstep delivery), the Memphis DC pickup checkbox is still visible but those items are called out as ineligible. For Patina v1, we simplify: if the cart contains any WG or Doorstep items, the checkbox does not appear.

> **Production nuance:** The real system checks fulfillment source per-SKU, not > delivery type. Some standard-parcel items may also be manufacturer-direct. For > Patina, we use delivery type as a proxy — WG and Doorstep items are always > manufacturer-direct in our simulation.

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mem-008-memphis-006-item-restrictions.png)
![Dark mode](../screenshots/mem-008-memphis-006-item-restrictions-dark.png)
![Mobile](../screenshots/mem-008-memphis-006-item-restrictions-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
