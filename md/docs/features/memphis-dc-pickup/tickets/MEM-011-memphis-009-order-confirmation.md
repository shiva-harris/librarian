# MEM-011: MEMPHIS-009: Order Confirmation

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MEM-011 |
| **Title** | MEMPHIS-009: Order Confirmation |
| **Epic / Theme** | Fulfillment |
| **Priority** | P1 |
| **Status** | Done |

## Description

Production shows the DC address as the shipping address with no special pickup messaging. Patina improves on this:

production behavior — no special callout) above the address, plus pickup instructions (hours, dock location, what to bring). This is a Patina enhancement — the kind of confidence-building detail that production should add but hasn't yet.

## Acceptance Criteria

- [x] **Today:** Shows the DC address as the shipping destination (matches
- [x] **Patina/Atelier:** Adds a "Pick up at Memphis Distribution Center" label
- [x] Standard delivery estimate applies (no same-day promise)
- [x] Order tracking shows "Delivered" when the order arrives at the DC

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mem-011-memphis-009-order-confirmation.png)
![Dark mode](../screenshots/mem-011-memphis-009-order-confirmation-dark.png)
![Mobile](../screenshots/mem-011-memphis-009-order-confirmation-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
