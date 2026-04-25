# GFT-021: REQ-GIFT-021: Line Item Display

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-021 |
| **Title** | REQ-GIFT-021: Line Item Display |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Shown in CartOrderSummary when `giftWrapCount > 0`
- [x] Position: between Subtotal (and promo discount, if any) and Shipping
- [x] Format: "Gift Wrap (X Items)" on left, "$XX.XX" on right
- [x] Uses Gift icon (Lucide) consistent with other summary line icons

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gft-021-req-gift-021-line-item-display.png)
![Dark mode](../screenshots/gft-021-req-gift-021-line-item-display-dark.png)
![Mobile](../screenshots/gft-021-req-gift-021-line-item-display-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
