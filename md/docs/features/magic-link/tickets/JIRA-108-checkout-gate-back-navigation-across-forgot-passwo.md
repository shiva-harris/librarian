# JIRA-108: Checkout gate: back navigation across forgot password screens

> Created: 2026-04-13 | Feature: Magic Link Sign-In

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-108 |
| **Epic** | Identity & Authentication |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Sign-In / Authentication Flow Status: Implemented > Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-101 | Forgot Password screen with reset method selection | P0 | | JIRA-102 | Magic link email confirmation screen | P0 | | JIRA-103 | Resend magic link | P1 | | JIRA-104 | Navigation: back to sign-in from magic link screen | P1 | JIRA-108 — Checkout Gate: Back Navigation Across Forgot Password Screens User Story: As a customer navigating the forgot password flow at checkout, I want consistent back navigation, so I can easily return to previous screens. Requirements: The header back arrow navigates between screens: newPassword → codeEntry → forgotPassword → accountFound. The magic link confirmation screen does not show a header back arrow — the "Back to Sign In" body button is the only back navigation (returns to initial screen and clears all state). The guest checkout path remains accessible: from accountFound, the user can still click "Continue as Guest." Navigating back from newPassword to codeEntry clears the code digits (user must re-enter). Navigating all the way back to the initial screen clears all forgot-password state (resetMethod, code digits, passwords, visibility toggles, resend feedback). Acceptance Criteria: • Back arrow appears on forgotPassword, codeEntry, and newPasswo

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-108_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
