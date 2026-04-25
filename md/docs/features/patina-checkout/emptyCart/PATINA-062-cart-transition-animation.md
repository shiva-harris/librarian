# PATINA-062: Empty/Filled Cart Transition Animation


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-062 |
| **Title** | Empty/filled cart transition animation |
| **Epic / Theme** | Empty Cart Experience |
| **Status** | **Not implemented** — instant switch, no animation |
| **Priority** | P3 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Animated transition between empty and filled cart states when the first item is added
or the last item is removed.

### Source Requirements
- REQ-EMPTY-005: Animated transition between empty and filled cart states

## Current State (v0.9.99.38)

The transition between empty and filled cart states is an instant conditional render
in `CartPage.jsx` (`items.length === 0` check). There is no crossfade, slide, or
animation between the two states. This is a P3 nice-to-have.

## Acceptance Criteria

- [ ] Smooth crossfade or slide transition between empty and filled states — **not implemented**
- [ ] Animation respects `prefers-reduced-motion` (instant switch when active) — N/A
- [ ] No layout shift during transition — N/A (instant switch)
- [ ] Works in both directions (empty-to-filled and filled-to-empty) — **not implemented**

## Dependencies

- [PATINA-059](../emptyCart/PATINA-059-empty-cart-layout.md) — Empty cart layout
- [PATINA-025](../designSystem/PATINA-025-reduced-motion.md) — Reduced motion

## Setting Keys

No dedicated setting keys for this ticket.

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

- Empty cart page background inherits from SiteChrome: `isDark ? darkColors.pageBg : '#ffffff'`.
- Category grid cards use `isDark` conditional for backgrounds (#242120) and text colors (#f5f0eb).
- Product carousel adapts via ProductCarousel component which checks `DS.isDark` for card backgrounds and text.
- "Continue Shopping" CTA uses `adaptedCtaColor` from `getDarkBrandColor()` for dark mode button visibility.

## Mobile Notes

- Category grid switches from multi-column to single-column on mobile: `grid-template-columns: 1fr !important`.
- Product carousel images constrain to ~150–200px height on mobile vs 250px desktop.
- Horizontal scroll on carousels managed with `overflow-x: hidden` and `.hide-scrollbar` for clean mobile experience.
- "Continue Shopping" CTA button goes full-width on mobile.

