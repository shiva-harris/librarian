# JIRA-106: Forgot password + magic link in Checkout Sign-In Gate

> Created: 2026-04-13 | Feature: Magic Link Sign-In

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-106 |
| **Epic** | Identity & Authentication |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Sign-In / Authentication Flow Status: Implemented > Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-101 | Forgot Password screen with reset method selection | P0 | | JIRA-102 | Magic link email confirmation screen | P0 | | JIRA-103 | Resend magic link | P1 | | JIRA-104 | Navigation: back to sign-in from magic link screen | P1 | JIRA-106 — Forgot Password + Magic Link in Checkout Sign-In Gate User Story: As a customer who forgot my password at checkout, I want the same password recovery options available from the checkout sign-in gate, so I can still complete my purchase without leaving checkout. Requirements: The CheckoutSignInGate's "Account Found" screen includes a "Forgot your password?" link (replaces the previous inline reset-link-sent message). Clicking the link navigates to a Forgot Password screen identical in layout and behavior to SignInModal's version (JIRA-101): radio cards for reset code vs. magic link. Selecting the magic link option and clicking Continue shows the "Check Your Email" confirmation screen with animated checkmark, email display, resend link, and "Back to Sign In" button. Both SignInModal and checkout gate magic link screens use brand-tinted colors (brand.uiColor via adaptedUiColor) for the checkmark icon and background, consistent with the "no green on the

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-106_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
