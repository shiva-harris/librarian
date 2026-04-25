# SSO-011: AC-7: Close and cancel behavior

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SSO-011 |
| **Title** | AC-7: Close and cancel behavior |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Done |

## Description

The user remains signed out on the cart page.

## Acceptance Criteria

- [x] Closing the gate/flyout during a social sign-in loading state cancels the sign-in.
- [x] Reopening the gate after cancellation shows a fresh initial screen with no stale state.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/sso-011-ac-7-close-and-cancel-behavior.png)
![Dark mode](../screenshots/sso-011-ac-7-close-and-cancel-behavior-dark.png)
![Mobile](../screenshots/sso-011-ac-7-close-and-cancel-behavior-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
