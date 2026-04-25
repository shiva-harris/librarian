# SID-001: SID-NAV-001: Screen ID Registry

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SID-001 |
| **Title** | SID-NAV-001: Screen ID Registry |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P0 |
| **Status** | Done |

## Description

A centralized registry (`src/data/screenIds.js`) maps every Screen ID string to the state configuration needed to reach that screen. Each entry specifies:

## Acceptance Criteria

- [x] `page` -- Which page to navigate to (cart, checkout, confirmation, etc.)
- [x] `setup` -- A function that configures settings, loads scenarios, etc.
- [x] `modal` -- Which modal to open after page navigation
- [x] `flyout` -- Which flyout panel to open
- [x] `scenario` -- Which scenario to load before navigation
- [x] `triggerFlyout` -- Whether to trigger the NLA/XBO flyout after scenario load
- [x] `signInScreen` -- Which sign-in gate screen to show

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/sid-001-sid-nav-001-screen-id-registry.png)
![Dark mode](../screenshots/sid-001-sid-nav-001-screen-id-registry-dark.png)
![Mobile](../screenshots/sid-001-sid-nav-001-screen-id-registry-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `src/data/screenIds.js`
