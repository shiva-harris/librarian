# SID-005: SID-NAV-005: URL Parameter Support

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SID-005 |
| **Title** | SID-NAV-005: URL Parameter Support |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

The URL parameter `?screenId=<ID>` is recognized on page load and automatically calls `goToScreenId()` after the app mounts. This allows bookmarking and sharing specific screen states.

param itself), so refreshing lands on the same visual state

## Acceptance Criteria

- [x] The `screenId` param takes precedence over other URL params when present
- [x] After navigation, the URL is updated to reflect the resulting state (not the screenId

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
