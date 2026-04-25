# MG-005: MG-005: Product Image Display

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MG-005 |
| **Title** | MG-005: Product Image Display |
| **Epic / Theme** | Furniture & White Glove |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] 96×96 pixel product thumbnail displayed to the left of the item name
- [x] Uses real product photo via `getProductImageUrl(item.imageKey)` when available
- [x] Falls back to SVG `ProductImage` component when no real photo exists
- [x] Image has a subtle background fill (`#f3f4f6` light, `#1a1714` dark)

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
