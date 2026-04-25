# SHR-010: Cloudflare Worker Extension

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-010 |
| **Title** | Cloudflare Worker Extension |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P1 |
| **Status** | Done |

## Description

The existing `magic-link-worker/` is extended with:

## Acceptance Criteria

- [x] New route: `POST /send-share-cart`
- [x] New email template: `share-cart-template.js`
- [x] Shared CORS and rate-limiting logic with the magic link endpoint

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/shr-010-cloudflare-worker-extension.png)
![Dark mode](../screenshots/shr-010-cloudflare-worker-extension-dark.png)
![Mobile](../screenshots/shr-010-cloudflare-worker-extension-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `share-cart-template.js`
