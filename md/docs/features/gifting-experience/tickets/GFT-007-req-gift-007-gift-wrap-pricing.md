# GFT-007: REQ-GIFT-007: Gift Wrap Pricing

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-007 |
| **Title** | REQ-GIFT-007: Gift Wrap Pricing |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] `GIFT_WRAP_PRICE = 9.50` — centralized in `src/utils/constants.js`
- [x] Per-item surcharge (not per-order)
- [x] Total displayed in modal footer: count of wrapped items x $9.50
- [x] Taxable in California (included in SF tax base on confirmation page)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gft-007-req-gift-007-gift-wrap-pricing.png)
![Dark mode](../screenshots/gft-007-req-gift-007-gift-wrap-pricing-dark.png)
![Mobile](../screenshots/gft-007-req-gift-007-gift-wrap-pricing-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `src/utils/constants.js`
