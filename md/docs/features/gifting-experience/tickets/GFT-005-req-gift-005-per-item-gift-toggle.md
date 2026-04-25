# GFT-005: REQ-GIFT-005: Per-Item Gift Toggle

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-005 |
| **Title** | REQ-GIFT-005: Per-Item Gift Toggle |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Checkbox per eligible item: "This is a gift"
- [x] Checking sets `item.attributes.isGift = true` via `onToggleGift(itemKey, true)`
- [x] Unchecking also clears that item's gift wrap selection (cascading uncheck)
- [x] State persists across modal open/close via App.jsx `handleToggleGift`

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
