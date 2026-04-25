# GFT-019: REQ-GIFT-019: Order Data Snapshot

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-019 |
| **Title** | REQ-GIFT-019: Order Data Snapshot |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] `giftData` included in `orderData` when "Place Order" is clicked
- [x] Included in both code paths: regular checkout and dev API `goToConfirmation()`
- [x] Snapshot is a shallow copy: `giftData: { ...giftData }`

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gft-019-req-gift-019-order-data-snapshot.png)
![Dark mode](../screenshots/gft-019-req-gift-019-order-data-snapshot-dark.png)
![Mobile](../screenshots/gft-019-req-gift-019-order-data-snapshot-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
