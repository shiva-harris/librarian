# ERR-004: E4: Inventory Errors (Place Order)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | ERR-004 |
| **Title** | E4: Inventory Errors (Place Order) |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P1 |
| **Status** | Done |

## Description

**E4.1 — Item Went Out of Stock** if items are unavailable

**E4.2 — Quantity Exceeds Available Stock**

## Acceptance Criteria

- [x] Trigger: simulated — items go OOS between checkout page load and Place Order
- [x] Behavior: triggers the existing NLA flyout system
- [x] This is NOT a new error display — it reuses the existing flyout infrastructure
- [x] The trigger point is new: on Place Order click, check inventory, show flyout
- [x] Trigger: customer changes qty in checkout, new qty exceeds available inventory
- [x] Behavior: inline error below qty field: "Only {n} available"
- [x] Patina: "We only have {n} of these left — want to continue with {n}?"

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/err-004-e4-inventory-errors-place-order.png)
![Dark mode](../screenshots/err-004-e4-inventory-errors-place-order-dark.png)
![Mobile](../screenshots/err-004-e4-inventory-errors-place-order-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
