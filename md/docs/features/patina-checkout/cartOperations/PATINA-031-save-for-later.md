# PATINA-031: Save for Later Functionality


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-031 |
| **Title** | Save for Later functionality |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `CartPage.jsx` + `App.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Allow customers to move items from the active cart to a Save for Later list and back.
SFL items are not included in cart totals, quantity counts, or shipping calculations.

### Source Requirements
- REQ-CART-009: Mark item for Save for Later
- REQ-SFL-001 through REQ-SFL-007: Full SFL requirements

## Acceptance Criteria

- [x] "Save for Later" action link on each cart item
- [x] Item moves from active cart to SFL list
- [x] "Move to Cart" action on SFL items
- [x] "Remove" action on SFL items (permanent)
- [x] SFL items excluded from cart totals, shipping, and tax
- [ ] SFL persists across sessions (localStorage) — **not currently persisted** (in-memory only)
- [x] SFL section visible on empty cart page
- [x] "Save for Later" also available on the undo bar after removal

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `savedForLaterDisplay` | string | `rows` | How saved-for-later items render on the empty cart page: Rows (full listing) or Cards (horizontal carousel). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `cart.heading` | cart |
| `cart.emptyMessage` | cart |
| `cart.startShopping` | cart |
| `cart.trackOrder` | cart |
| `cart.continueShopping` | cart |
| `cart.trendingHeading` | cart |
| `cart.recentlyViewedHeading` | cart |
| `cart.shoppingCartHeading` | cart |
| `cart.savedForLaterHeading` | cart |
| `cart.moveToCart` | cart |
| `cart.removeItem` | cart |
| `cart.shareButton` | cart |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-EMPTY` | Empty cart landing page (no items) |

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

- SFL state managed in `App.jsx` via `useState` (array of saved items)
- Display modes: rows or card carousel (setting: `savedForLaterDisplay`)
- SFL items are NOT stored in localStorage in the current implementation — they live in React state only

## Dark Mode / Font Scale

- SFL section styling inherits from CartPage's dark mode wrapper
- Font sizes use relative units — fontScale applies automatically
