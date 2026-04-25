# JIRA-104: Navigation: back to sign-in from magic link screen

> Created: 2026-04-13 | Feature: Magic Link Sign-In

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-104 |
| **Epic** | Identity & Authentication |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Sign-In / Authentication Flow Status: Implemented > Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-101 | Forgot Password screen with reset method selection | P0 | | JIRA-102 | Magic link email confirmation screen | P0 | | JIRA-103 | Resend magic link | P1 | | JIRA-104 | Navigation: back to sign-in from magic link screen | P1 | JIRA-104 — Navigation: Back to Sign-In from Magic Link Screen User Story: As a customer on the magic link confirmation screen, I want to go back and try a different sign-in method, so I have flexibility if I change my mind. Requirements: The "Back to Sign In" button navigates to the email entry screen (the root of the sign-in flow). On navigation back, the following state is cleared: - Password field is emptied. - Error messages are cleared. - Password visibility toggle is reset to hidden. The email field retains the previously entered email address. In flyout modal display mode, the back arrow in the flyout header is not shown on the magic link screen (the "Back to Sign In" button in the body is the only back navigation). Acceptance Criteria: • "Back to Sign In" returns to the email entry screen. • Password and error state are cleared; email is preserved. • No back arrow appears in the flyout header for this screen. --- JIRA-102 — Magic Link Email Confirmatio

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-104_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
