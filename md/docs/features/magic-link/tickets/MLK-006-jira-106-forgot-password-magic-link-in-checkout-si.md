# MLK-006: JIRA-106 — Forgot Password + Magic Link in Checkout Sign-In Gate

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MLK-006 |
| **Title** | JIRA-106 — Forgot Password + Magic Link in Checkout Sign-In Gate |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer who forgot my password at checkout, I want the same password recovery options available from the checkout sign-in gate, so I can still complete my purchase without leaving checkout.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] "Forgot your password?" on the checkout gate navigates to a method selector (not an inline message).
- [x] Magic link confirmation screen appears with brand-colored checkmark.
- [x] Resend link works with 2.5s "Link sent!" feedback.
- [x] "Back to Sign In" returns to the initial checkout gate screen and clears all password/reset state.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `brand.uiColor` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- JIRA-101

## Screenshots

![Default](../screenshots/mlk-006-jira-106-forgot-password-magic-link-in-checkout-sign-in-gate.png)
![Dark mode](../screenshots/mlk-006-jira-106-forgot-password-magic-link-in-checkout-sign-in-gate-dark.png)
![Mobile](../screenshots/mlk-006-jira-106-forgot-password-magic-link-in-checkout-sign-in-gate-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
