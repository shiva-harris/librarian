# SHR-005: SHARE-005 — Cart Metadata Encoding

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-005 |
| **Title** | SHARE-005 — Cart Metadata Encoding |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer sharing a personalized cart, I want the recipient to see that items have personalization, gift wrapping, or protection plans, so the shared cart is a faithful representation of what I built.

**Requirements:**

the URL — only the flag. The recipient sees "Personalized" but not the specific details. (Full detail encoding would blow the URL length budget.) (personalization badge, gift ribbon, protection plan checkmark) even though the detailed configuration is not preserved.

**Acceptance Criteria:**

## Acceptance Criteria

- [x] `p` = item has personalization/monogramming
- [x] `g` = item is marked as a gift
- [x] `w` = item has a protection plan (warranty)
- [x] `s` = item has a sale price applied
- [x] A cart with a personalized item generates a URL with the `p` flag
- [x] Reconstructed cart shows the personalization badge on the item
- [x] URL remains compact (flags add at most 4–5 characters per item)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/shr-005-share-005-cart-metadata-encoding.png)
![Dark mode](../screenshots/shr-005-share-005-cart-metadata-encoding-dark.png)
![Mobile](../screenshots/shr-005-share-005-cart-metadata-encoding-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
