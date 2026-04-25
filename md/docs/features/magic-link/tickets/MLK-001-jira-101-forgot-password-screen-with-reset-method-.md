# MLK-001: JIRA-101 — Forgot Password Screen with Reset Method Selection

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MLK-001 |
| **Title** | JIRA-101 — Forgot Password Screen with Reset Method Selection |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P0 |
| **Status** | Done |

## Description

**User Story:** As a customer who forgot my password, I want to choose how I recover access to my account, so I can pick the method that works best for me.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] **"Send me a reset code"** (default selected) — icon: KeyRound. Description: "We'll send a 6-digit code to your email. Enter it here to reset your password."
- [x] **"Email me a sign-in link"** — icon: Mail. Description: "We'll send a link you can click to sign in — no password needed."
- [x] Both reset methods are displayed as selectable radio cards.
- [x] The "reset code" option is selected by default.
- [x] Continue navigates to the correct screen based on the selected method.
- [x] The customer's email is visible on the screen.

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- JIRA-102

## Screenshots

_Screenshots pending — run the feature screenshot script to generate._

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
