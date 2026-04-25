# PATINA-138: Flyout Container


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-138 |
| **Title** | Flyout container: slide-in, blocking, non-dismissible |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Flyout slides in from the right side of the viewport, blocking checkout progression.
Cannot be dismissed without resolving all inventory issues.

### Source Requirements
- REQ-INV-002: Flyout slides in from right, blocking, non-dismissible

## Acceptance Criteria

- [x] Flyout slides in from right edge
- [x] Backdrop overlay blocks interaction with page behind
- [x] Cannot be dismissed (no X button, no click-outside, no Escape)
- [x] Header shows brand color bar and title
- [x] Scrollable body area
- [x] Footer with action buttons
- [x] Configurable width via `desktopWidth` setting
- [x] Smooth slide animation (CSS transition)

## Dependencies

- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) — DS tokens
- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) — Brand theming

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `desktopWidth` | number | `28` | Width of all flyout panels as % of viewport on desktop. |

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

- Components: `FlyoutContainer.jsx`, `Flyout.jsx`
- State: `useFlyoutState.js` (28 fields, useReducer)
- Logic: `useFlyoutLogic.js`
