# PATINA-140: Group Summary Screen


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-140 |
| **Title** | Group summary screen |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

All unavailable items listed as a group summary: NLA items, then partial, then backorder.
Bulk actions: "Remove All" and "Keep All."

### Source Requirements
- REQ-INV-003: Group summary screen
- REQ-INV-008: Bulk actions

## Acceptance Criteria

- [x] All NLA items listed with product image, name, and status
- [x] Partial items listed with available vs requested quantity
- [x] Backorder items listed with revised delivery date
- [x] "Remove All" bulk action
- [x] "Keep All" bulk action (for backorder items)
- [x] Click individual item to navigate to detail screen

## Dependencies

- [PATINA-138](../inventoryResolution/PATINA-138-flyout-container.md) — Flyout container
- [PATINA-139](../inventoryResolution/PATINA-139-availability-detection.md) — Availability detection

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `delivery.whiteGloveLabel` | delivery |
| `delivery.whiteGloveSublabel` | delivery |
| `delivery.shipToHomeLabel` | delivery |
| `delivery.shipToHomeSublabel` | delivery |
| `delivery.doorstepLabel` | delivery |
| `delivery.doorstepSublabel` | delivery |
| `delivery.perishableLabel` | delivery |
| `delivery.perishableSublabel` | delivery |
| `delivery.digitalLabel` | delivery |
| `delivery.digitalSublabel` | delivery |
| `delivery.bopisLabel` | delivery |
| `delivery.bopisSublabel` | delivery |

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

## Technical Notes

- Component: `GroupSummaryScreen.jsx`
