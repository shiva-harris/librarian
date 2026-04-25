# SHR-008: URL Encoding Format

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-008 |
| **Title** | URL Encoding Format |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P1 |
| **Status** | Done |

## Description

?cart=SKU:QTY|FLAGS,SKU:QTY|FLAGS,...

Examples:

## Acceptance Criteria

- [x] Simple: `?cart=PB-12345,PB-67890:3`
- [x] With flags: `?cart=PB-12345:2|pw,WE-67890|g,WS-11111:3`
- [x] Full URL: `https://shiva-harris.github.io/patina/?cart=PB-12345:2,WE-67890&brand=pottery-barn&mode=polished`

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- PB-12345
- PB-67890
- WE-67890
- WS-11111

## Screenshots

![Default](../screenshots/shr-008-url-encoding-format.png)
![Dark mode](../screenshots/shr-008-url-encoding-format-dark.png)
![Mobile](../screenshots/shr-008-url-encoding-format-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
