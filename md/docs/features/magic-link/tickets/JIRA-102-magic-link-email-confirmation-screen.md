# JIRA-102: Magic link email confirmation screen

> Created: 2026-04-13 | Feature: Magic Link Sign-In

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-102 |
| **Epic** | Identity & Authentication |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Sign-In / Authentication Flow Status: Implemented > Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-101 | Forgot Password screen with reset method selection | P0 | | JIRA-102 | Magic link email confirmation screen | P0 | | JIRA-103 | Resend magic link | P1 | | JIRA-104 | Navigation: back to sign-in from magic link screen | P1 | JIRA-102 — Magic Link Email Confirmation Screen User Story: As a customer who requested a magic link, I want confirmation that the link was sent, so I know to check my email. Requirements: After the customer selects the magic link method and clicks Continue, the screen transitions to a "Check Your Email" confirmation screen. The screen displays: - A success icon — a brand-colored checkmark in a circular brand-tinted background, with a subtle scale-in animation. - A heading: "Check your email" - Body text: "We sent a sign-in link to {email}. Click the link to sign in — no password needed." The screen is informational only — there is no form input or primary action to complete sign-in from this screen. The customer must open their email and click the link. A "Back to Sign In" secondary button returns the customer to the initial email entry screen (clears password state). Acceptance Criteria: • Confirmation screen shows the animated checkmark icon. • The customer

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-102_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
