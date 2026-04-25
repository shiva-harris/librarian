# PCP-011: CP-011: Shareable URL — Copy Link encodes non-default state

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PCP-011 |
| **Title** | CP-011: Shareable URL — Copy Link encodes non-default state |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] "Copy Link" encodes all non-default state into URL query parameters
- [x] Loading a Patina URL with query parameters restores brand, settings, page, and cart
- [x] Only non-default values are encoded — default state produces a clean URL
- [x] Reference: CONTROL-PANEL.md for the full 92-setting parameter table

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pcp-011-cp-011-shareable-url-copy-link-encodes-non-default-state.png)
![Dark mode](../screenshots/pcp-011-cp-011-shareable-url-copy-link-encodes-non-default-state-dark.png)
![Mobile](../screenshots/pcp-011-cp-011-shareable-url-copy-link-encodes-non-default-state-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
