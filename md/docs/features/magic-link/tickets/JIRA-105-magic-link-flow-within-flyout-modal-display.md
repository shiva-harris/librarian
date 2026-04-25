# JIRA-105: Magic link flow within flyout modal display

> Created: 2026-04-13 | Feature: Magic Link Sign-In

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-105 |
| **Epic** | Identity & Authentication |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Sign-In / Authentication Flow Status: Implemented > Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-101 | Forgot Password screen with reset method selection | P0 | | JIRA-102 | Magic link email confirmation screen | P0 | | JIRA-103 | Resend magic link | P1 | | JIRA-104 | Navigation: back to sign-in from magic link screen | P1 | JIRA-105 — Magic Link Flow Within Flyout Modal Display User Story: As a customer using a site where the sign-in modal renders as a right-panel flyout, I want the magic link flow to work identically, so my experience is consistent regardless of modal display mode. Requirements: When the Sign-In Modal is configured with modalDisplay: 'flyout', all magic link screens render inside the FlyoutContainer shell (same as other sign-in screens). The flyout header displays the screen title "Check Your Email" for the magic link confirmation screen. The flyout is closeable via the X button (unlike the inventory resolution flyout, the sign-in flyout is non-blocking). The Screen ID badge for the magic link screen is MODAL-SIGNIN-MAGIC. All content, layout, and interactions are identical between popup and flyout display modes. Acceptance Criteria: • Magic link screens render correctly inside the flyout container. • Flyout header shows "Check Your Email" as the title. • X butt

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-105_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
