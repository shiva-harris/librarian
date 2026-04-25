# PATINA-141: Item Detail Screen with Alternatives


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-141 |
| **Title** | Item detail screen with alternatives |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Single item view showing the unavailable item with its product details and an alternatives
panel (carousel, stacked list, or grid layout).

### Source Requirements
- REQ-INV-004: Item detail screen with alternatives carousel
- REQ-INV-010: Alternatives displayed as carousel, stacked, or grid

## Acceptance Criteria

- [x] Full product details: image, name, SKU, original price, status
- [x] Alternatives panel below or beside the item
- [x] Three display modes: carousel, stacked list, grid
- [x] Each alternative shows: image, name, price, delivery window
- [x] "Select" action on each alternative
- [x] Layout controlled by `suggestionLayout` setting

## Dependencies

- [PATINA-138](../inventoryResolution/PATINA-138-flyout-container.md) — Flyout container
- [PATINA-143](../inventoryResolution/PATINA-143-alternative-engine.md) — Alternative engine

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `suggestionLayout` | string | `stacked` | Carousel: horizontal scroll. Stacked: vertical list. Grid: responsive grid. |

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

- Components: `ItemDetailScreen.jsx`, `AlternativesPanel.jsx`
