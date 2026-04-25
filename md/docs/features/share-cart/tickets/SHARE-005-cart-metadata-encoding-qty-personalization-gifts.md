# SHARE-005: Cart metadata encoding (qty, personalization, gifts)

> Created: 2026-04-13 | Feature: Share Cart

| Field | Value |
|-------|-------|
| **Ticket ID** | SHARE-005 |
| **Epic** | Social & Sharing |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Cart Sharing & Collaboration Status: In Development > Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | SHARE-001 | Copy Link encodes full cart contents into URL | P0 | | SHARE-002 | Cart reconstruction from shared URL on page load | P0 | | SHARE-003 | Real email sending via Cloudflare Worker + Resend | P0 | | SHARE-004 | Branded share-cart email template | P1 | SHARE-005 — Cart Metadata Encoding User Story: As a customer sharing a personalized cart, I want the recipient to see that items have personalization, gift wrapping, or protection plans, so the shared cart is a faithful representation of what I built. Requirements: Attribute flags are encoded as single characters after the quantity: - p = item has personalization/monogramming - g = item is marked as a gift - w = item has a protection plan (warranty) - s = item has a sale price applied Full personalization details (monogram text, color, font) are NOT encoded in the URL — only the flag. The recipient sees "Personalized" but not the specific details. (Full detail encoding would blow the URL length budget.) Gift card items encode their type: e = eGift, f = physical gift card. BOPIS items encode their delivery type: b = BOPIS pickup. On reconstruction, flagged items get the appropriate visual indicators (personalization badge, gift ribbo

## Acceptance Criteria

_See REQUIREMENTS.md §SHARE-005_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
