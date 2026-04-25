# PATINA-036: Order Total Ceiling Validation


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-036 |
| **Title** | Order total ceiling validation ($99,999) |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `App.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Enforce a maximum order total of $99,999. Exceeding this amount triggers an error at
cart-to-checkout transition.

### Source Requirements
- REQ-CART-004: Max 99 unique SKUs per cart
- REQ-CART-005: Order total ceiling: max $99,999

## Acceptance Criteria

- [ ] Cart prevents adding more than 99 unique SKUs with error message — **not enforced** (no SKU count cap in code)
- [x] "Proceed to Checkout" blocked when order total exceeds $99,999
- [x] Error message displayed above checkout CTA (`checkoutError` prop on `CartOrderSummary`)
- [x] Validation occurs on cart-to-checkout transition (gated in `App.jsx`)
- [x] Customer can reduce quantities or remove items to proceed
- [x] Error clears automatically when cart items change (items reduced below ceiling)

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `error.generic` | error |
| `error.serverCrash` | error |
| `error.serverCrashDesc` | error |
| `error.retryButton` | error |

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

- `ORDER_CEILING = 99999` constant in `App.jsx` (line ~1584)
- Error shown via `AlertTriangle` icon + red banner in `CartOrderSummary`
- Error state: `checkoutError` in `App.jsx`, cleared when `cartItems` change

## Dark Mode / Font Scale

- Error banner uses `bg-red-50 border border-red-200 text-red-800` — may need dark mode adaptation
- Font sizes use relative units — fontScale applies automatically
