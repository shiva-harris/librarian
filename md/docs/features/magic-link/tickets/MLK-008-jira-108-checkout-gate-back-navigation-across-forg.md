# MLK-008: JIRA-108 — Checkout Gate: Back Navigation Across Forgot Password Screens

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MLK-008 |
| **Title** | JIRA-108 — Checkout Gate: Back Navigation Across Forgot Password Screens |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer navigating the forgot password flow at checkout, I want consistent back navigation, so I can easily return to previous screens.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Back arrow appears on forgotPassword, codeEntry, and newPassword screens.
- [x] Back arrow does **not** appear on magicLink screen.
- [x] All state is properly reset when navigating backward.
- [x] Guest checkout remains accessible from the accountFound screen.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mlk-008-jira-108-checkout-gate-back-navigation-across-forgot-passwor.png)
![Dark mode](../screenshots/mlk-008-jira-108-checkout-gate-back-navigation-across-forgot-passwor-dark.png)
![Mobile](../screenshots/mlk-008-jira-108-checkout-gate-back-navigation-across-forgot-passwor-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
