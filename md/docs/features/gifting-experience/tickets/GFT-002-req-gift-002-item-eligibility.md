# GFT-002: REQ-GIFT-002: Item Eligibility

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-002 |
| **Title** | REQ-GIFT-002: Item Eligibility |
| **Epic / Theme** | Gifting |
| **Priority** | P0 |
| **Status** | Done |

## Description

(`freeSwatch`), donations (`donation`), White Glove delivery items (`deliveryType === 'White Glove Delivery'` or `attributes.whiteGlove` or `deliveryGroupType === 'whiteGlove'`)

## Acceptance Criteria

- [x] **Eligible:** All regular products (parcel, doorstep delivery)
- [x] **Ineligible:** Gift cards (`giftCard`, `physicalGiftCard`), free swatches
- [x] Eligibility function: `isGiftEligible(item) = !isItemSpecial(item) && !isItemWhiteGlove(item)`
- [x] Mirrors the logic in `CartItemRow.jsx` for consistency

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `attributes.whiteGlove` |
| `CartItemRow.jsx` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gft-002-req-gift-002-item-eligibility.png)
![Dark mode](../screenshots/gft-002-req-gift-002-item-eligibility-dark.png)
![Mobile](../screenshots/gft-002-req-gift-002-item-eligibility-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `CartItemRow.jsx`
