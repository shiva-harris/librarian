# GCQ-005: GIFTCARD-005: Cart Item Creation

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GCQ-005 |
| **Title** | GIFTCARD-005: Cart Item Creation |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Each click creates a **new** cart item (additive, not one-at-a-time)
- [x] Multiple gift cards can be added to the same cart
- [x] Item shape matches existing gift card format:
- [x] `itemTypeId`: `'physicalGiftCard'` or `'giftCard'`
- [x] `productName`: `'{BrandName} Gift Card'` or `'{BrandName} eGift Card'`
- [x] `basePrice`: selected denomination
- [x] `attributes.giftCardDetails`: empty object (user edits via GiftCardModal)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `attributes.giftCardDetails` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gcq-005-giftcard-005-cart-item-creation.png)
![Dark mode](../screenshots/gcq-005-giftcard-005-cart-item-creation-dark.png)
![Mobile](../screenshots/gcq-005-giftcard-005-cart-item-creation-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
