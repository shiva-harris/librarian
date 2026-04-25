# PATINA-029: Cart Persistence


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-029 |
| **Title** | Cart persistence (30-day cookie/localStorage) |
| **Epic / Theme** | Cart Operations |
| **Status** | **Not implemented** — requirement defined, not built |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Cart contents persist across browser sessions for 30 days. The timer resets on each
visit. Uses localStorage or cookies for guest users and server-side storage for
signed-in users.

### Source Requirements
- REQ-CART-006: Cart persistence: 30 days, timer resets on visit

## Current State (v0.9.99.38)

Cart state lives in React memory (`useReducer` in `useCart.js`) and is **not** persisted
to localStorage or any storage backend. A previous version (v0.9.99.0) auto-saved/restored
all state to localStorage, but this was intentionally removed. Cart contents are lost on
page refresh.

URL deep-link params (`?scenario=nla`, `?preset=...`, `?brand=...`) restore presentation
state but not arbitrary cart contents.

## Acceptance Criteria

- [ ] Cart items survive browser close and reopen — **not implemented**
- [ ] 30-day expiry with timer reset on each visit — **not implemented**
- [ ] Guest: localStorage or cookie-based persistence — **not implemented**
- [ ] Signed-in: server-side cart storage — **not implemented** (no backend)
- [ ] Expired carts are silently cleared — **not applicable**
- [ ] Cart integrity validated on restore (prices updated to current) — **not applicable**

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

- CartPage passes `DS` and `isDark` to all child components (CartItemRow, DeliveryGroup, CartOrderSummary).
- Brand color adaptation happens inline: `isDark ? darkBrand?.ui : brand?.primaryColor` for buttons, icons, and borders.
- Dark mode flyouts use `DS.darkColors.surfaceBg` (#242120) background and `#3a3533` borders.
- Quantity stepper restyled in dark mode via `.patina-dark .qty-stepper` CSS rules (dark backgrounds, warm borders).

## Mobile Notes

- CartPage uses `useMobileLayout()` hook to detect mobile/tablet and conditionally adjust layout.
- Item list stacks vertically on mobile; order summary moves below items via `flex-col` and `order:` CSS.
- Flyout width is dynamic: `w-[90vw]` on mobile vs `w-[480px]` on desktop.
- `isMobileLayout` passed through prop chain to DeliveryGroup, CartItemRow, CartOrderSummary for JS-level layout decisions.

