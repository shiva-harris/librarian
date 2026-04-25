# PATINA-057: SFL Display Component


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-057 |
| **Title** | SFL display component (carousel + list modes) |
| **Epic / Theme** | Save for Later |
| **Status** | **Done** — implemented in `CartPage.jsx` (inline rendering) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Display Save for Later items in two modes: horizontal card carousel or full-width list
rows. Visible on both the filled cart page and empty cart page.

### Source Requirements
- REQ-SFL-005: Display as horizontal card carousel or full-width list rows

## Acceptance Criteria

- [x] Card carousel mode with horizontal scrolling
- [x] List row mode matching cart item row layout
- [x] Toggle between modes via `savedForLaterDisplay` setting (`'rows'` | `'cards'`)
- [x] Each item shows: image, name, price, "Move to Cart" and "Remove" actions
- [x] SFL section visible on empty cart page

## Dependencies

- [PATINA-056](../saveForLater/PATINA-056-sfl-state-management.md) — SFL state management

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

- Save for Later action link uses `isDark ? darkLinkColor : brand.primaryColor` for text color.
- Hover state adapts: link color brightens to `#a0d4ec` on hover in dark mode for interactive feedback.
- Saved items list inherits dark card surfaces (#242120) and warm text colors (#f5f0eb) from parent CartPage.

## Mobile Notes

- Save for Later action appears at bottom of item row; wraps to new line on mobile due to narrower gap.
- Saved items section uses full-width layout on mobile; items stack in single column.
- Touch target on save/unsave link meets 44px minimum tap area on mobile.

## Technical Notes

- SFL rendering is inline in `CartPage.jsx` (not a standalone component)
- Setting: `savedForLaterDisplay` controlled from ControlPanel

## Dark Mode / Font Scale

- SFL section inherits dark mode from CartPage's `.patina-dark` wrapper
- Font sizes use relative units — fontScale applies automatically
