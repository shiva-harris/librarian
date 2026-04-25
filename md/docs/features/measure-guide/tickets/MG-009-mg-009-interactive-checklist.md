# MG-009: MG-009: Interactive Checklist

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MG-009 |
| **Title** | MG-009: Interactive Checklist |
| **Epic / Theme** | Furniture & White Glove |
| **Priority** | P0 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Each guide has 4–5 checklist steps, each with:
- [x] Primary text (always shown)
- [x] Detail text (shown only when unchecked, hidden when checked)
- [x] Clicking a step toggles it checked/unchecked
- [x] Checked steps: filled CheckSquare icon, strikethrough text, 60% opacity, tinted background
- [x] Unchecked steps: empty Square icon, full opacity, transparent background
- [x] Checklist state is local (`useState`) — resets when the flyout closes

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

- `useState`
