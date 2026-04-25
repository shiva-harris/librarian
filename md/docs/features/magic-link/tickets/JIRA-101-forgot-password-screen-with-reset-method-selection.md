# JIRA-101: Forgot Password screen with reset method selection

> Created: 2026-04-13 | Feature: Magic Link Sign-In

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-101 |
| **Epic** | Identity & Authentication |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Sign-In / Authentication Flow Status: Implemented > Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-101 | Forgot Password screen with reset method selection | P0 | | JIRA-102 | Magic link email confirmation screen | P0 | | JIRA-103 | Resend magic link | P1 | | JIRA-104 | Navigation: back to sign-in from magic link screen | P1 | JIRA-101 — Forgot Password Screen with Reset Method Selection User Story: As a customer who forgot my password, I want to choose how I recover access to my account, so I can pick the method that works best for me. Requirements: The Forgot Password screen is accessible from the Password screen via a "Forgot your password?" link. The screen displays the customer's email address (carried forward from the email entry screen). Two reset method options are presented as radio-style option cards: - "Send me a reset code" (default selected) — icon: KeyRound. Description: "We'll send a 6-digit code to your email. Enter it here to reset your password." - "Email me a sign-in link" — icon: Mail. Description: "We'll send a link you can click to sign in — no password needed." A Continue button submits the selected method. Clicking Continue with the "link" method selected transitions to the magic link confirmation screen (JIRA-102). Clicking Continue with the "code" method se

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-101_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
