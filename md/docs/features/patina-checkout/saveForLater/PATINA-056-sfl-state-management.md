# PATINA-056: Save for Later State Management


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-056 |
| **Title** | Save for Later state management (move to/from cart) |
| **Epic / Theme** | Save for Later |
| **Status** | **Done** — implemented in `App.jsx` (React state) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

State management for moving items between the active cart and Save for Later list.
SFL items are excluded from all cart calculations.

### Source Requirements
- REQ-SFL-001 through REQ-SFL-004, REQ-SFL-007

## Acceptance Criteria

- [x] Move item from cart to SFL preserving all attributes
- [x] Move item from SFL back to cart
- [x] Remove item from SFL permanently
- [x] SFL items excluded from subtotal, tax, shipping, and quantity count
- [ ] SFL persists across sessions via localStorage — **not implemented** (in-memory only, `useState` in App.jsx)
- [x] SFL state survives brand switches (React state persists across brand changes)

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Save for Later action link uses `isDark ? darkLinkColor : brand.primaryColor` for text color.
- Hover state adapts: link color brightens to `#a0d4ec` on hover in dark mode for interactive feedback.
- Saved items list inherits dark card surfaces (#242120) and warm text colors (#f5f0eb) from parent CartPage.

## Mobile Notes

- Save for Later action appears at bottom of item row; wraps to new line on mobile due to narrower gap.
- Saved items section uses full-width layout on mobile; items stack in single column.
- Touch target on save/unsave link meets 44px minimum tap area on mobile.

## Technical Notes

- SFL stored as `useState` array in `App.jsx`
- `onSaveForLater(itemKey)` removes from cart, pushes to SFL array
- `onMoveToCart(item)` removes from SFL, adds back to cart
- SFL items NOT persisted to localStorage — lost on page refresh

## Dark Mode / Font Scale

- State management only — no UI rendering. Dark mode and fontScale handled by display components
