# MG-003: MG-003: Cart Item Link

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MG-003 |
| **Title** | MG-003: Cart Item Link |
| **Epic / Theme** | Furniture & White Glove |
| **Priority** | P0 |
| **Status** | Done |

## Description

`measureGuide` setting is enabled AND item type is in `MEASURE_GUIDE_TYPES`

## Acceptance Criteria

- [x] Link text: "Make Sure It Fits" (Polished) or "Measure Guide" (Today)
- [x] Appears in the action links row of `CartItemRow`, after "Save for Later"
- [x] Separated by pipe `|` divider consistent with other action links
- [x] Only visible when `!DS.isCurrentDesign` (hidden in Today mode by default) AND
- [x] Uses the DS text link styling (`DS.text.link`)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `DS.text.link` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mg-003-mg-003-cart-item-link.png)
![Dark mode](../screenshots/mg-003-mg-003-cart-item-link-dark.png)
![Mobile](../screenshots/mg-003-mg-003-cart-item-link-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
