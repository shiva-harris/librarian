# SID-008: SID-NAV-008: New Screen ID Rule

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SID-008 |
| **Title** | SID-NAV-008: New Screen ID Rule |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

Every new page, modal, flyout, overlay, or distinct UI state added to Patina must be registered in `src/data/screenIds.js` with a unique ID and the setup required to reach it. The Screen ID must also be rendered via the `<ScreenID>` component so it is visible in dev mode. Adding the Screen ID is part of the same PR as the feature code.

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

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

- `src/data/screenIds.js`
