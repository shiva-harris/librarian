# GFT-015: REQ-GIFT-015: State Sync

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-015 |
| **Title** | REQ-GIFT-015: State Sync |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Checking the cart row checkbox calls `handleToggleGift(itemKey, isGift)` in App.jsx
- [x] Sets `item.attributes.isGift` on the cart item
- [x] Modal reads this state when opened — checkboxes reflect current cart state

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `item.attributes.isGift` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gft-015-req-gift-015-state-sync.png)
![Dark mode](../screenshots/gft-015-req-gift-015-state-sync-dark.png)
![Mobile](../screenshots/gft-015-req-gift-015-state-sync-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
