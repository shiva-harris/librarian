# AVS-002: Front-end validation (pre-AVS)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | AVS-002 |
| **Title** | Front-end validation (pre-AVS) |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P0 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Required fields cannot be empty (name, street, city, state, zip)
- [x] ZIP must be numeric (no letters), 5 or 9 digits (ZIP+4 with hyphen)
- [x] Phone must be 10 digits
- [x] These errors show inline on the form fields before AVS is invoked

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/avs-002-front-end-validation-pre-avs.png)
![Dark mode](../screenshots/avs-002-front-end-validation-pre-avs-dark.png)
![Mobile](../screenshots/avs-002-front-end-validation-pre-avs-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
