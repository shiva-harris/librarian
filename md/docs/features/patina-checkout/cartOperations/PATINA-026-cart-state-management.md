# PATINA-026: Cart State Management


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-026 |
| **Title** | Cart state management (add, remove, update, quantity) |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — fully implemented in `useCart` hook |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Core cart state management with methods for adding, removing, updating, and querying cart
items. Each item gets a unique timestamped ID (epoch-base36 prefix + incrementing counter).
Cart reflects current selling prices (no price lock).

### Source Requirements
- REQ-CART-001: Add items with unique IDs, quantities, and attributes
- REQ-CART-007: Real-time total recalculation on any change
- REQ-CART-010: Cart always reflects current selling price

## Acceptance Criteria

- [x] `addItem(item)` adds item with unique timestamped ID (`cart-{base36Epoch}-{n}`)
- [x] `removeItem(id)` removes item by ID
- [x] `updateItem(id, updates)` shallow merges updates
- [x] `updateAttributes(id, attrs)` deep merges attribute changes
- [x] `setQuantity(id, qty)` clamps between 1 and **10** (not 99)
- [x] `clearCart()` empties all items
- [x] `loadCart(items)` bulk replaces cart contents
- [x] `setItems(itemsOrUpdater)` — replaces array or accepts functional updater `(prev => next)`
- [x] Cart totals recalculate on every change (computed in `CartOrderSummary` and `CartPage`)
- [x] Prices reflect current selling price, not carted price

## Dependencies

- None (foundational)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |
| `signin.heading` | signin |
| `signin.guest` | signin |
| `signin.createAccount` | signin |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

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

- Implemented as `useCart` hook in `src/hooks/useCart.js` using `useReducer`
- 10 reducer actions: `ADD_ITEM`, `REMOVE_ITEM`, `UPDATE_ITEM`, `UPDATE_ATTRIBUTES`, `SET_QUANTITY`, `STRIP_PROTECTION_PLANS`, `REMOVE_BY_TYPE`, `CLEAR_CART`, `LOAD_CART`, `SET_ITEMS`
- Additional methods: `stripProtectionPlans()` (B2B sign-in), `removeItemsByType(typeId)` (swatch checkout)
- ID collision prevention: `Date.now().toString(36)` prefix ensures IDs stay unique even when restoring a previous cart

## Dark Mode / Font Scale

- Cart state management is data-only — no UI rendering. Dark mode and fontScale have no direct impact on this hook
- Downstream consumers (CartItemRow, CartOrderSummary) handle dark mode adaptation via `DS.isDark` and `getDarkBrandColor()`
