# MLK-002: JIRA-102 — Magic Link Email Confirmation Screen

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MLK-002 |
| **Title** | JIRA-102 — Magic Link Email Confirmation Screen |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P0 |
| **Status** | Done |

## Description

**User Story:** As a customer who requested a magic link, I want confirmation that the link was sent, so I know to check my email.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] A **success icon** — a brand-colored checkmark in a circular brand-tinted background, with a subtle scale-in animation.
- [x] A heading: **"Check your email"**
- [x] Body text: "We sent a sign-in link to **{email}**. Click the link to sign in — no password needed."
- [x] Confirmation screen shows the animated checkmark icon.
- [x] The customer's email address is displayed in the body text.
- [x] "Back to Sign In" returns to the email entry screen.
- [x] No primary sign-in action is available on this screen (sign-in happens via the emailed link).

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mlk-002-jira-102-magic-link-email-confirmation-screen.png)
![Dark mode](../screenshots/mlk-002-jira-102-magic-link-email-confirmation-screen-dark.png)
![Mobile](../screenshots/mlk-002-jira-102-magic-link-email-confirmation-screen-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
