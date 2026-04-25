# PCP-015: CP-015: Session persistence — localStorage save/restore and Reset Session

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PCP-015 |
| **Title** | CP-015: Session persistence — localStorage save/restore and Reset Session |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] All settings persist in `localStorage` across page refreshes and browser restarts
- [x] "Reset Session" clears all `localStorage` keys and reloads the page with `DEFAULT_SETTINGS`
- [x] Cart state also persists in `localStorage`, independent of settings persistence
- [x] URL parameters override `localStorage` on load — a shared link always wins over saved state

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pcp-015-cp-015-session-persistence-localstorage-save-restore-and-res.png)
![Dark mode](../screenshots/pcp-015-cp-015-session-persistence-localstorage-save-restore-and-res-dark.png)
![Mobile](../screenshots/pcp-015-cp-015-session-persistence-localstorage-save-restore-and-res-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
