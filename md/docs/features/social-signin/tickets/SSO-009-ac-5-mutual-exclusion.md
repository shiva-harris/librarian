# SSO-009: AC-5: Mutual exclusion

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SSO-009 |
| **Title** | AC-5: Mutual exclusion |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Done |

## Description

all other buttons (the other social button, CONTINUE, guest checkout) are disabled.

## Acceptance Criteria

- [x] Only one authentication flow can be active at a time. While a social sign-in is loading,
- [x] While the email lookup is in progress, social buttons are disabled.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/sso-009-ac-5-mutual-exclusion.png)
![Dark mode](../screenshots/sso-009-ac-5-mutual-exclusion-dark.png)
![Mobile](../screenshots/sso-009-ac-5-mutual-exclusion-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
