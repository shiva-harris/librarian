# PATINA-034: BOPIS Store Picker Flyout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-034 |
| **Title** | BOPIS store picker flyout with ZIP search |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `StorePickerFlyout.jsx` (lazy-loaded) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

"Switch to In-Store Pickup" option on eligible items opens a store picker flyout with
ZIP code search, store list with distance, and mile-radius filtering.

### Source Requirements
- REQ-CART-014: BOPIS store switching with store picker flyout

## Acceptance Criteria

- [x] "Switch to In-Store Pickup" link on BOPIS-eligible items
- [x] Store picker flyout slides in from right (420px wide, full-height; 100vw on mobile)
- [x] ZIP code search field (5-digit validation) with results updating
- [x] Mile-radius filter buttons: 10, 25, 50, 100 miles
- [x] Store list shows: name, address, distance from ZIP
- [ ] Inventory availability indicator per store — **not implemented** (stores listed without stock status)
- [x] Selecting a store switches item to BOPIS delivery via `onSelectStore(itemId, store)`
- [x] Only brands with BOPIS feature flag enabled show this option
- [x] Product info (image + name) shown at top of flyout
- [x] Escape key closes the flyout
- [x] Backdrop overlay (click to close)

## Dependencies

- [PATINA-002](../brandArchitecture/PATINA-002-brand-feature-flags.md) — Brand feature flags
- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.store.heading` | modal |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CartPage passes `DS` and `isDark` to all child components (CartItemRow, DeliveryGroup, CartOrderSummary).
- Brand color adaptation happens inline: `isDark ? darkBrand?.ui : brand?.primaryColor` for buttons, icons, and borders.
- Dark mode flyouts use `DS.darkColors.surfaceBg` (#242120) background and `#3a3533` borders.
- Quantity stepper restyled in dark mode via `.patina-dark .qty-stepper` CSS rules (dark backgrounds, warm borders).

## Mobile Notes

- CartPage uses `useMobileLayout()` hook to detect mobile/tablet and conditionally adjust layout.
- Item list stacks vertically on mobile; order summary moves below items via `flex-col` and `order:` CSS.
- Flyout width is dynamic: `w-[90vw]` on mobile vs `w-[480px]` on desktop.
- `isMobileLayout` passed through prop chain to DeliveryGroup, CartItemRow, CartOrderSummary for JS-level layout decisions.

## Technical Notes

- Store data in `src/data/stores.js` (SF Bay Area locations)
- Lazy-loaded component: `StorePickerFlyout.jsx`
- Store helpers: `getStoresForBrand()`, `sortStoresByDistance()`, `filterByRadius()`
- Default ZIP: `94102`
- ScreenID: `FLYOUT-STORE-PICKER`

## Dark Mode / Font Scale

- Flyout uses DS modal token `DS?.modal?.flyoutContainer` for container styling
- Brand color applied via `brand.uiColor || brand.primaryColor`
- Font sizes use relative units — fontScale applies automatically
