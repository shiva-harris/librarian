# MG-006: MG-006: Oversized Item Indicator

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MG-006 |
| **Title** | MG-006: Oversized Item Indicator |
| **Epic / Theme** | Furniture & White Glove |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Badge: "OVERSIZED ITEM — WHITE GLOVE DELIVERY" with Package icon
- [x] Displayed below the product name when the item is oversized
- [x] Oversized = `item.attributes.whiteGlove === true` OR `item.attributes.delivery === 'whiteGlove'` OR `item.sizeClass === 'large'`
- [x] Badge uses brand `uiColor` in light mode, warm gold `#d4a574` in dark mode
- [x] Uppercase, extra-small text, semibold, wide tracking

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
