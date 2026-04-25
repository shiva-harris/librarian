# PKA-008: AC-4: Mutual exclusion with other auth flows

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PKA-008 |
| **Title** | AC-4: Mutual exclusion with other auth flows |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Done |

## Description

(email CONTINUE, social buttons, guest checkout) are disabled.

## Acceptance Criteria

- [x] While the passkey verification animation is active, all other authentication options
- [x] While any other auth flow is in progress, the passkey button is disabled.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pka-008-ac-4-mutual-exclusion-with-other-auth-flows.png)
![Dark mode](../screenshots/pka-008-ac-4-mutual-exclusion-with-other-auth-flows-dark.png)
![Mobile](../screenshots/pka-008-ac-4-mutual-exclusion-with-other-auth-flows-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
