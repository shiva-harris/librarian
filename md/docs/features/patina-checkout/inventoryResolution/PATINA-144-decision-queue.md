# PATINA-144: Decision Queue and Atomic Cart Update


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-144 |
| **Title** | Decision queue and atomic cart update |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Decisions are queued during flyout interaction and applied atomically when the flyout
closes. Cart updates after flyout: items removed, swapped, or quantity adjusted.

### Source Requirements
- REQ-INV-012: Decisions queued and applied atomically on flyout close
- REQ-INV-013: Cart updates after flyout closes

## Acceptance Criteria

- [x] Each resolution action is queued (not applied immediately)
- [x] All decisions applied together when flyout closes
- [x] Removed items gone from cart
- [x] Swapped items replaced with selected alternative
- [x] Partial reserve adjusts quantity to available amount
- [x] Cart totals recalculated after all updates applied
- [x] Flyout cannot close until all items are resolved

## Dependencies

- [PATINA-142](../inventoryResolution/PATINA-142-resolution-actions.md) — Resolution actions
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

