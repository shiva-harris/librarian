# GFT-020: REQ-GIFT-020: Wrap Count Propagation

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-020 |
| **Title** | REQ-GIFT-020: Wrap Count Propagation |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] `giftWrapCount` computed in App.jsx: `Object.values(giftData.giftWrap || {}).filter(Boolean).length`
- [x] Passed as prop: App.jsx → CartPage → CartOrderSummary
- [x] Used by order summary to show/hide gift wrap line item

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gft-020-req-gift-020-wrap-count-propagation.png)
![Dark mode](../screenshots/gft-020-req-gift-020-wrap-count-propagation-dark.png)
![Mobile](../screenshots/gft-020-req-gift-020-wrap-count-propagation-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
