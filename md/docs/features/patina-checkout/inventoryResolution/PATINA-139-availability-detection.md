# PATINA-139: Availability State Detection and Grouping


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-139 |
| **Title** | Availability state detection and grouping (NLA, backorder, partial) |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Detect three availability states requiring resolution: NLA (no stock, no PO), Backorder
(PO exists, delayed), Partial (reduced qty). Group items by state for flyout display.

### Source Requirements
- REQ-INV-001: Three availability states

## Acceptance Criteria

- [x] NLA: item has no stock and no purchase order
- [x] Backorder: item has a purchase order but delivery is significantly delayed
- [x] Partial: item has reduced stock (less than requested quantity available)
- [x] Items grouped by state in flyout: NLA first, then partial, then backorder
- [x] Detection triggers flyout eligibility

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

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

## Technical Notes

- Availability data on cart items via `availability` field
- Pre-built scenarios in `src/data/scenarios.js` populate test data
