# PGC-001: Promo Code — Sidebar Only

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PGC-001 |
| **Title** | Promo Code — Sidebar Only |
| **Epic / Theme** | Promotions |
| **Priority** | P0 |
| **Status** | Done |

## Description

"+ Add Gift Cards or Reward Certificates"

## Acceptance Criteria

- [x] **Location:** Order Summary sidebar on both Patina Checkout and Patina Furniture Checkout
- [x] **UI:** Collapsible `<details>` with "Have a promo code?" label + Tag icon
- [x] **When applied:** Shows the PromoTicketSVG or text label inline in the sidebar totals
- [x] **Remove:** X button next to the applied promo in the totals area
- [x] **No promo link in the main column** — the "+ Add Gift Cards..." link becomes just
- [x] **Cart page:** Already has promo in CartOrderSummary sidebar — no change needed there

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pgc-001-promo-code-sidebar-only.png)
![Dark mode](../screenshots/pgc-001-promo-code-sidebar-only-dark.png)
![Mobile](../screenshots/pgc-001-promo-code-sidebar-only-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
