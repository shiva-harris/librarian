# MEM-007: MEMPHIS-005: Order-Level Scope

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MEM-007 |
| **Title** | MEMPHIS-005: Order-Level Scope |
| **Epic / Theme** | Fulfillment |
| **Priority** | P1 |
| **Status** | Done |

## Description

Memphis DC pickup is an **order-level** choice. When selected:

If the user unchecks the Memphis DC option, multi-ship becomes available again and the previous address is restored.

## Acceptance Criteria

- [x] ALL eligible items ship to the DC. No per-item splitting.
- [x] Multi-ship is disabled (the multi-ship panel hides or is unavailable).
- [x] The shipping address card shows the DC address for the entire order.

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
