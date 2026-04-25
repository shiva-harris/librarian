# PATINA-145: Toast Confirmation System


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-145 |
| **Title** | Toast confirmation system |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Toast notification after each resolution action (auto-dismiss 5s) confirming what
was done: "Item removed", "Swapped for [alternative]", "Keeping with revised date."

### Source Requirements
- REQ-INV-011: Toast confirmation after each resolution

## Acceptance Criteria

- [x] Toast appears after each resolution action
- [x] Auto-dismiss after 5 seconds
- [x] Message describes the action taken
- [x] Toast positioned within flyout (not on main page)
- [x] Stacking: multiple toasts stack vertically

## Dependencies

- [PATINA-142](../inventoryResolution/PATINA-142-resolution-actions.md) — Resolution actions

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

- Component: `ConfirmationToasts.jsx`
