# SHARE-001: Copy Link encodes full cart contents into URL

> Created: 2026-04-13 | Feature: Share Cart

| Field | Value |
|-------|-------|
| **Ticket ID** | SHARE-001 |
| **Epic** | Social & Sharing |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Cart Sharing & Collaboration Status: In Development > Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | SHARE-001 | Copy Link encodes full cart contents into URL | P0 | | SHARE-002 | Cart reconstruction from shared URL on page load | P0 | | SHARE-003 | Real email sending via Cloudflare Worker + Resend | P0 | | SHARE-004 | Branded share-cart email template | P1 | SHARE-001 — Copy Link Encodes Full Cart Contents User Story: As a customer, I want to copy a link that contains my exact cart contents, so the person I share it with sees the same items I do. Requirements: The "Copy Link" button generates a URL that encodes all cart items. Each item is encoded as a compact token: sku:qty (e.g., PB-12345:2). Multiple items are comma-separated in a cart URL param: ?cart=PB-12345:2,WE-67890:1,WS-11111:3 If an item has quantity 1, the :1 suffix is optional (bare SKU implies qty 1): ?cart=PB-12345,WE-67890,WS-11111:3 Item attributes that affect the product (personalization, gift card details, protection plans) are encoded as flags after the quantity using a pipe separator: ?cart=PB-12345:2|p,WE-67890:1|g where p = has personalization, g = is gift, w = has protection plan (warranty). The URL must remain under 2,000 characters (safe for all browsers and email clients). If the encoded cart exceeds this limi

## Acceptance Criteria

_See REQUIREMENTS.md §SHARE-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
