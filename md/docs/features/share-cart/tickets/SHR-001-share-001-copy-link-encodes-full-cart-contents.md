# SHR-001: SHARE-001 — Copy Link Encodes Full Cart Contents

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-001 |
| **Title** | SHARE-001 — Copy Link Encodes Full Cart Contents |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P0 |
| **Status** | Done |

## Description

**User Story:** As a customer, I want to copy a link that contains my exact cart contents, so the person I share it with sees the same items I do.

**Requirements:**

`?cart=PB-12345:2,WE-67890:1,WS-11111:3` `?cart=PB-12345,WE-67890,WS-11111:3` protection plans) are encoded as flags after the quantity using a pipe separator: `?cart=PB-12345:2|p,WE-67890:1|g` where `p` = has personalization, `g` = is gift, `w` = has protection plan (warranty). clients). If the encoded cart exceeds this limit: fallback is a placeholder that demonstrates the pattern.) device, settings) via the existing `s.*` parameter system.

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Fall back to the `?cartId=` pattern with a generated ID
- [x] Show a note in the UI: "Cart saved. Link valid for 30 days."
- [x] (Note: server-side storage is out of scope for the simulator — the cartId
- [x] A cart with 5 items generates a URL with all 5 SKUs and correct quantities
- [x] Opening the URL in a new tab reconstructs the exact same cart
- [x] URL is under 2,000 characters for typical carts (≤ 15 items)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- PB-12345
- WE-67890
- WS-11111

## Screenshots

![Default](../screenshots/shr-001-share-001-copy-link-encodes-full-cart-contents.png)
![Dark mode](../screenshots/shr-001-share-001-copy-link-encodes-full-cart-contents-dark.png)
![Mobile](../screenshots/shr-001-share-001-copy-link-encodes-full-cart-contents-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
