# MLK-007: JIRA-107 — Code Entry + New Password in Checkout Sign-In Gate

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MLK-007 |
| **Title** | JIRA-107 — Code Entry + New Password in Checkout Sign-In Gate |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer who chose the reset code method at checkout, I want to enter my verification code and set a new password, so I can sign in and complete my purchase.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] 6-digit code input works with typing, backspace, and paste.
- [x] "Verify Code" button is disabled until all 6 digits are filled.
- [x] Password mismatch shows an error message.
- [x] Successful password reset completes checkout gate sign-in.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mlk-007-jira-107-code-entry-new-password-in-checkout-sign-in-gate.png)
![Dark mode](../screenshots/mlk-007-jira-107-code-entry-new-password-in-checkout-sign-in-gate-dark.png)
![Mobile](../screenshots/mlk-007-jira-107-code-entry-new-password-in-checkout-sign-in-gate-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
