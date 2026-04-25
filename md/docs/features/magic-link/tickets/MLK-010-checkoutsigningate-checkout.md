# MLK-010: CheckoutSignInGate (checkout)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MLK-010 |
| **Title** | CheckoutSignInGate (checkout) |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Done |

## Description

[Initial] → [Account Found] → [Forgot Password] │              │                    │ │         [Guest Confirm]  ┌───────┴────────┐ │                          │                │ │                    Reset Code        Magic Link │                          │                │ │                    [Code Entry]  [Check Your Email] │                          │           (confirmation) │                    [New Password]       │ │                          │        Back to Sign In │                    onComplete()         │ │                    (signIn)          [Initial] │ └── Social (Google/Apple) → onComplete(signIn)

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mlk-010-checkoutsigningate-checkout.png)
![Dark mode](../screenshots/mlk-010-checkoutsigningate-checkout-dark.png)
![Mobile](../screenshots/mlk-010-checkoutsigningate-checkout-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
