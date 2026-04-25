# MG-008: MG-008: Dimension Parsing

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MG-008 |
| **Title** | MG-008: Dimension Parsing |
| **Epic / Theme** | Furniture & White Glove |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Product names are regex-parsed for embedded dimensions (e.g., `96"`, `72×84`)
- [x] When found, displayed below the product name: "Dimensions: 72" W × 84" D" or "Width: 96""
- [x] Pattern: `(\d{2,3})[""″]?\s*[×xX]\s*(\d{2,3})` for W×D, `(\d{2,3})[""″]` for width-only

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
