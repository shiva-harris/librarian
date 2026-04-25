# JIRA-103: Resend magic link

> Created: 2026-04-13 | Feature: Magic Link Sign-In

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-103 |
| **Epic** | Identity & Authentication |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Sign-In / Authentication Flow Status: Implemented > Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-101 | Forgot Password screen with reset method selection | P0 | | JIRA-102 | Magic link email confirmation screen | P0 | | JIRA-103 | Resend magic link | P1 | | JIRA-104 | Navigation: back to sign-in from magic link screen | P1 | JIRA-103 — Resend Magic Link User Story: As a customer who hasn't received the magic link email, I want to request it again, so I can still sign in without a password. Requirements: Below the confirmation content, a "Resend" link is displayed with the prompt: "Didn't receive it?" Clicking Resend triggers a brief confirmation: the "Resend" text is replaced with "Link sent!" in brand color for ~2.5 seconds, then reverts to the clickable "Resend" link. Resend can be clicked multiple times — each click resets the 2.5-second confirmation timer. No loading spinner is shown for the resend action (it is treated as instantaneous). Acceptance Criteria: • "Resend" link is visible below the confirmation message. • Clicking Resend shows "Link sent!" feedback for ~2.5 seconds. • Resend is re-clickable after the feedback clears. --- JIRA-106 — Forgot Password + Magic Link in Checkout Sign-In Gate User Story: As a customer who forgot my password at checkout, I want the same p

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-103_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
