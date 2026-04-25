# PATINA-061: Product Recommendation Carousels


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-061 |
| **Title** | Product recommendation carousels |
| **Epic / Theme** | Empty Cart Experience |
| **Status** | **Done** — implemented in `ProductCarousel.jsx` |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Horizontal product carousels on the empty cart page showing products from the active
brand's catalog. Used for "Recently Viewed," "Trending Now," and "Recommendations" sections.

### Source Requirements
- REQ-EMPTY-004: Product recommendation carousels (Recently Viewed, Recommendations)

## Acceptance Criteria

- [x] Carousels with brand-specific products from brand catalog
- [x] Horizontal scrolling container
- [x] Product cards with image, name, price (sale price formatting)
- [x] Products sourced from active brand's catalog (`getCatalog(brandId)`)
- [x] Price scanline alignment: prices align on consistent horizontal baseline across cards
- [x] Sale label line always reserves height (`min-h-[16px]`) even when empty
- [x] Shimmer placeholder on images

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
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |
| `confirmation.printOrder` | confirmation |
| `confirmation.viewEmail` | confirmation |
| `confirmation.orderNumberLabel` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-EMPTY` | Empty cart landing page (no items) |
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |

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

- Component: `ProductCarousel.jsx` in `src/components/layout/`
- Cards use `flex flex-col` with `flex-grow` on the name so prices anchor to the bottom
- Also used on confirmation page ("You May Also Like")

## Dark Mode / Font Scale

- No explicit dark mode adaptation in ProductCarousel currently
- Font sizes use relative units — fontScale applies automatically
