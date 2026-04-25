# PATINA-060: Category Grid Component


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-060 |
| **Title** | Category grid component (brand-aware) |
| **Epic / Theme** | Empty Cart Experience |
| **Status** | **Done** — implemented in `CategoryGrid.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

"Shop by Category" grid with brand-specific category tiles and real photos. Displayed
on the empty cart page to help customers start shopping.

### Source Requirements
- REQ-EMPTY-003: Shop by Category grid with brand-specific tiles and real photos

## Acceptance Criteria

- [x] Grid of category tiles with real product photos (or SVG fallback via `CategorySVG`)
- [x] Categories are brand-specific — reads `BRAND_CATEGORIES[brandId]` from `navigation.js`
- [x] Tiles are decorative (button with `aria-label`, no actual navigation)
- [x] Responsive layout: 2-column on mobile, 4-column on desktop (`grid-cols-2 md:grid-cols-4`)
- [x] Mobile preview mode forces 2-column grid (`isMobilePreview` prop)
- [x] Real category photos via `CATEGORY_IMAGE_MAP` in `emptyCartData.js`
- [x] Shimmer placeholder while images load
- [x] Gradient overlay for text readability over photos
- [x] Max 12 categories shown (filtered: "New" and sale entries excluded)
- [x] Hover effects: subtle translate + scale on image

## Dependencies

- [PATINA-059](../emptyCart/PATINA-059-empty-cart-layout.md) — Empty cart layout
- [PATINA-004](../brandArchitecture/PATINA-004-product-catalog-per-brand.md) — Product catalog

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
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

- Empty cart page background inherits from SiteChrome: `isDark ? darkColors.pageBg : '#ffffff'`.
- Category grid cards use `isDark` conditional for backgrounds (#242120) and text colors (#f5f0eb).
- Product carousel adapts via ProductCarousel component which checks `DS.isDark` for card backgrounds and text.
- "Continue Shopping" CTA uses `adaptedCtaColor` from `getDarkBrandColor()` for dark mode button visibility.

## Mobile Notes

- Category grid switches from multi-column to single-column on mobile: `grid-template-columns: 1fr !important`.
- Product carousel images constrain to ~150–200px height on mobile vs 250px desktop.
- Horizontal scroll on carousels managed with `overflow-x: hidden` and `.hide-scrollbar` for clean mobile experience.
- "Continue Shopping" CTA button goes full-width on mobile.

## Technical Notes

- Component: `CategoryGrid.jsx` in `src/components/cart-page/`
- Category images mapped in `CATEGORY_IMAGE_MAP` from `emptyCartData.js` to `productImages.js` keys
- SVG fallback: `CategorySVG` from `productSvg.jsx` when no photo available

## Dark Mode / Font Scale

- No dark mode adaptation currently — category tiles use gradient-over-photo pattern that works in both modes
- Font sizes use relative units — fontScale applies automatically
