# PCP-010: CP-010: Config export/import — JSON round-trip for all settings

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PCP-010 |
| **Title** | CP-010: Config export/import — JSON round-trip for all settings |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Export: downloads the current settings, brand, and cart state as a JSON file
- [x] Import: loads a JSON file and restores the full application state
- [x] Round-trip preserves all 92 settings, brand selection, and cart contents
- [x] Useful for saving demo configurations and sharing setups between team members

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pcp-010-cp-010-config-export-import-json-round-trip-for-all-settings.png)
![Dark mode](../screenshots/pcp-010-cp-010-config-export-import-json-round-trip-for-all-settings-dark.png)
![Mobile](../screenshots/pcp-010-cp-010-config-export-import-json-round-trip-for-all-settings-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
