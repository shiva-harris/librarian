# SHARE-004: Branded share-cart email template

> Created: 2026-04-13 | Feature: Share Cart

| Field | Value |
|-------|-------|
| **Ticket ID** | SHARE-004 |
| **Epic** | Social & Sharing |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Cart Sharing & Collaboration Status: In Development > Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | SHARE-001 | Copy Link encodes full cart contents into URL | P0 | | SHARE-002 | Cart reconstruction from shared URL on page load | P0 | | SHARE-003 | Real email sending via Cloudflare Worker + Resend | P0 | | SHARE-004 | Branded share-cart email template | P1 | SHARE-004 — Branded Share-Cart Email Template User Story: As a recipient, I want the email to look polished and on-brand, so I trust the link and know who sent it. Requirements: The email template matches the Patina visual language (stone/charcoal palette, clean typography — same family as the magic link template). Email header includes the brand name (e.g., "Pottery Barn"). Body includes: - Sender line: "Shared by [sender email]" or "Someone shared a cart with you" - Item count: "5 items · $2,495.00" - Optional personal message (if provided): displayed in a subtle blockquote - CTA button: "View Cart" linking to the share URL Footer includes: "Powered by Patina · Williams-Sonoma, Inc." The template is pure HTML/CSS (no images, no external resources) for maximum email client compatibility. The email is responsive and looks good on mobile email clients. Acceptance Criteria: • Email renders correctly in Gmail, Apple Mail, and Outlook •

## Acceptance Criteria

_See REQUIREMENTS.md §SHARE-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
