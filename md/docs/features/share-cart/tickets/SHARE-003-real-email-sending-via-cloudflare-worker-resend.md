# SHARE-003: Real email sending via Cloudflare Worker + Resend

> Created: 2026-04-13 | Feature: Share Cart

| Field | Value |
|-------|-------|
| **Ticket ID** | SHARE-003 |
| **Epic** | Social & Sharing |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Cart Sharing & Collaboration Status: In Development > Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | SHARE-001 | Copy Link encodes full cart contents into URL | P0 | | SHARE-002 | Cart reconstruction from shared URL on page load | P0 | | SHARE-003 | Real email sending via Cloudflare Worker + Resend | P0 | | SHARE-004 | Branded share-cart email template | P1 | SHARE-003 — Real Email Sending via Cloudflare Worker User Story: As a customer, I want to email my cart to someone, so they receive a branded email with a link to my exact cart. Requirements: The Cloudflare Worker (magic-link-worker/) is extended with a new endpoint: POST /send-share-cart. Request payload: ```json { "recipientEmail": "friend@example.com", "senderEmail": "me@example.com", "senderMessage": "Check out this living room set!", "shareUrl": "https://shiva-harris.github.io/patina/?cart=...", "itemCount": 5, "cartTotal": "$2,495.00", "brandName": "Pottery Barn" } ``` Email validation: recipient email is required and must be valid format. Sender email is optional (if omitted, email says "Someone shared a cart"). The worker sends the email via Resend API using the branded template Cloudflare Worker Extension The existing magic-link-worker/ is extended with: • New route: POST /send-share-cart • New email template: share-cart-te

## Acceptance Criteria

_See REQUIREMENTS.md §SHARE-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
