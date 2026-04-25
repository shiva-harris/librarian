# SHR-003: SHARE-003 — Real Email Sending via Cloudflare Worker

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-003 |
| **Title** | SHARE-003 — Real Email Sending via Cloudflare Worker |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer, I want to email my cart to someone, so they receive a branded email with a link to my exact cart.

**Requirements:**

`POST /send-share-cart`. { "recipientEmail": "friend@example.com", "senderEmail": "me@example.com", "senderMessage": "Check out this living room set!", "shareUrl": "https://shiva-harris.github.io/patina/?cart=...", "itemCount": 5, "cartTotal": "$2,495.00", "brandName": "Pottery Barn" } Sender email is optional (if omitted, email says "Someone shared a cart"). (SHARE-004). the simulated 1200ms delay. error: "Couldn't send the email. Try copying the link instead."

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Entering a valid email and clicking "Send" delivers a real email within 30 seconds
- [x] The email contains a working link that reconstructs the cart
- [x] Rate limiting prevents more than 5 sends per hour from the same source
- [x] Network failures show a user-friendly error, not a crash

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `ShareCartModal.jsx` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- SHARE-004

## Screenshots

![Default](../screenshots/shr-003-share-003-real-email-sending-via-cloudflare-worker.png)
![Dark mode](../screenshots/shr-003-share-003-real-email-sending-via-cloudflare-worker-dark.png)
![Mobile](../screenshots/shr-003-share-003-real-email-sending-via-cloudflare-worker-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `ShareCartModal.jsx`
