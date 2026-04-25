# SHARE-006: Share URL includes presentation state (brand, mode)

> Created: 2026-04-13 | Feature: Share Cart

| Field | Value |
|-------|-------|
| **Ticket ID** | SHARE-006 |
| **Epic** | Social & Sharing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Cart Sharing & Collaboration Status: In Development > Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | SHARE-001 | Copy Link encodes full cart contents into URL | P0 | | SHARE-002 | Cart reconstruction from shared URL on page load | P0 | | SHARE-003 | Real email sending via Cloudflare Worker + Resend | P0 | | SHARE-004 | Branded share-cart email template | P1 | SHARE-006 — Presentation State in Share URL User Story: As a customer sharing my cart, I want the recipient to see the same brand, styling mode, and settings I have active, so the experience matches. Requirements: The share URL includes the current brand (?brand=west-elm). The share URL includes the current styling mode (?mode=polished). Non-default settings that affect the visual presentation are included via the existing s.* parameter system (e.g., s.darkMode=1, s.saleMode=1). Settings that are developer-only (screen IDs, analytics panel, split screen) are excluded from the share URL. The page=cart parameter is always set to ensure the recipient lands on the cart page. Acceptance Criteria: • Sharing from West Elm + Patina dark mode generates a URL with ?brand=west-elm&mode=polished&s.darkMode=1 • Recipient sees the same brand and mode without manually configuring anything --- SHARE-001 — Copy Link Encodes Full Cart Contents User S

## Acceptance Criteria

_See REQUIREMENTS.md §SHARE-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
