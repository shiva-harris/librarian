# SSC-008: R3: Implementation Approach

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SSC-008 |
| **Title** | R3: Implementation Approach |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

**R3.1** Use two `<iframe>` elements pointing to the same `/patina/` URL with different query parameters for configuration

**R3.2** Each iframe receives its configuration via URL parameters: /patina/?stylingMode=polished&brandId=pottery-barn&darkMode=false /patina/?stylingMode=currentDesign&brandId=pottery-barn&darkMode=false

**R3.3** The URL parameter system (already implemented in `urlParams.js`) handles the initial configuration. The iframes are independent apps.

**R3.4** Cart synchronization: when an item is added/removed in one pane, use `postMessage` to sync the cart state to the other pane

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `urlParams.js` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/ssc-008-r3-implementation-approach.png)
![Dark mode](../screenshots/ssc-008-r3-implementation-approach-dark.png)
![Mobile](../screenshots/ssc-008-r3-implementation-approach-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `urlParams.js`
