# PATINA-142: Resolution Actions


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-142 |
| **Title** | Resolution actions (remove, swap, keep, reserve partial) |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Per-item resolution actions based on availability state:
- NLA: Remove or Swap for alternative
- Backorder: Keep with revised date, Swap, or Remove
- Partial: Reserve available qty, Swap, or Remove

### Source Requirements
- REQ-INV-005: NLA resolution options
- REQ-INV-006: Backorder resolution options
- REQ-INV-007: Partial resolution options

## Acceptance Criteria

- [x] NLA items: "Remove" and "Swap" buttons
- [x] Backorder items: "Keep", "Swap", and "Remove" buttons
- [x] Partial items: "Reserve X" (available qty), "Swap", and "Remove" buttons
- [x] Each action queued (not applied immediately)
- [x] Footer buttons adapt to current item's availability state
- [x] CTA priority controlled by `ctaPriority` setting

## Dependencies

- [PATINA-141](../inventoryResolution/PATINA-141-item-detail-screen.md) — Item detail screen

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `ctaPriority` | string | `current` | Current keeps original order. Reversed promotes fastest-exit action. |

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

- Component: `FlyoutFooter.jsx`
