# SHP-010: Consolidation Choices

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHP-010 |
| **Title** | Consolidation Choices |
| **Epic / Theme** | Delivery & Shipping |
| **Priority** | P1 |
| **Status** | Done |

## Description

consolidationChoices: { [groupType]: 'together' | 'asReady' }

## Acceptance Criteria

- [x] Managed in `App.jsx` as `useState({})`
- [x] Passed as prop to CartPage, CheckoutPage, FurnitureCheckoutPage
- [x] Snapshot into `orderData` on place order for confirmation display
- [x] Reset when cart contents change significantly

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `App.jsx` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/shp-010-consolidation-choices.png)
![Dark mode](../screenshots/shp-010-consolidation-choices-dark.png)
![Mobile](../screenshots/shp-010-consolidation-choices-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `App.jsx`
