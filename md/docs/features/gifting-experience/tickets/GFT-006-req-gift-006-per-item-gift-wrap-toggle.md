# GFT-006: REQ-GIFT-006: Per-Item Gift Wrap Toggle

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-006 |
| **Title** | REQ-GIFT-006: Per-Item Gift Wrap Toggle |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Secondary checkbox: "Add gift wrap" — only visible when item's gift toggle is ON
- [x] Per-item pricing: `GIFT_WRAP_PRICE = $9.50` (from `src/utils/constants.js`)
- [x] State is local to the modal session, saved on confirm via `onSave` callback
- [x] Keyed by item identifier: `itemNum` (scenario items) or `productSku`/`id` (builder items)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

_Screenshots pending — run the feature screenshot script to generate._

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `src/utils/constants.js`
