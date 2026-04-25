# AVS-004: Simulation logic

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | AVS-004 |
| **Title** | Simulation logic |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P1 |
| **Status** | Done |

## Description

Since no real AVS API exists, the simulation should: auto-corrected: all-lowercase city/street, wrong zip for the city/state, missing street suffix (use a small dictionary of ~20 major US cities) simulation. Default: on.

## Acceptance Criteria

- [x] **Trigger "close match"** when the address has obvious issues that can be
- [x] **Trigger "not found"** when the city name doesn't match any known city
- [x] **Pass silently** for all other addresses (the happy path)
- [x] A Control Panel toggle (`addressVerification: true`) enables/disables the

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/avs-004-simulation-logic.png)
![Dark mode](../screenshots/avs-004-simulation-logic-dark.png)
![Mobile](../screenshots/avs-004-simulation-logic-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
