# SHARE-002: Cart reconstruction from shared URL on page load

> Created: 2026-04-13 | Feature: Share Cart

| Field | Value |
|-------|-------|
| **Ticket ID** | SHARE-002 |
| **Epic** | Social & Sharing |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Cart Sharing & Collaboration Status: In Development > Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | SHARE-001 | Copy Link encodes full cart contents into URL | P0 | | SHARE-002 | Cart reconstruction from shared URL on page load | P0 | | SHARE-003 | Real email sending via Cloudflare Worker + Resend | P0 | | SHARE-004 | Branded share-cart email template | P1 | SHARE-002 — Cart Reconstruction from Shared URL User Story: As a recipient of a shared cart link, I want the page to load with the exact items my friend shared, so I can review and potentially purchase them. Requirements: On app initialization, urlParams.js parses the cart parameter. Each sku:qty token is resolved to a full product object via the brand's product catalog (getCatalog(brandId)). Items are reconstructed with: - Product name, price, and image from the catalog lookup - Quantity from the URL parameter - Attribute flags decoded back to attributes (personalization marker, gift marker, protection plan marker) If a SKU is not found in the current brand's catalog (e.g., brand was changed or product was removed), skip it silently — don't error. The reconstructed cart replaces any existing cart contents (same behavior as loading a preset or scenario). A subtle toast or banner appears: "Cart shared by a friend" (or patina-specific

## Acceptance Criteria

_See REQUIREMENTS.md §SHARE-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
