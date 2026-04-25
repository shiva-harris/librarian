# PATINA-146: Bulk Actions


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-146 |
| **Title** | Bulk actions (Remove All, Keep All) |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

"Remove All" and "Keep All" buttons on group summary screens for batch resolution
of multiple items at once.

### Source Requirements
- REQ-INV-008: Bulk actions on group summary

## Acceptance Criteria

- [x] "Remove All" removes all items in the current group
- [x] "Keep All" keeps all backorder items with revised dates
- [x] Bulk action queues individual decisions for each item
- [x] Toast confirms bulk action with count
- [x] Flyout advances to next group or closes if all resolved

## Dependencies

- [PATINA-140](../inventoryResolution/PATINA-140-group-summary-screen.md) — Group summary
- [PATINA-144](../inventoryResolution/PATINA-144-decision-queue.md) — Decision queue

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- FlyoutContainer uses `isDark` conditional: `bg-[#1e1b18] border-[#4a4543]` in dark mode vs `bg-white`.
- Alternative product cards adapt with dark backgrounds and warm light text on dark surfaces.
- Selection button uses `adaptedCtaColor` from `getDarkBrandColor()` for dark mode consistency.
- Flyout footer disabled buttons: `isDark ? '#3a3533' : '#d1d5db'` backgrounds.

## Mobile Notes

- Flyout renders at `w-[90vw]` on mobile with `slideInUp` animation from bottom; `w-[480px]` with `slideInRight` on desktop.
- Alternative product grid single-column on mobile vs 2-column on desktop.
- Flyout height responsive: `max-height: calc(100vh - 100px)` on mobile to account for touch controls.
- Action buttons stack vertically on mobile for adequate touch target sizing.

