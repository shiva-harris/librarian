# Empty Cart State

> Source tickets: PATINA-059, PATINA-060, PATINA-061, PATINA-062

## Description

When the cart has zero active items, the page transforms into a shopping discovery
experience: empty cart messaging with a "Start Shopping" CTA, a sign-in banner, a
brand-specific category grid ("Shop by Category"), product recommendation carousels
("Recently Viewed" and "Trending Now"), and the Save for Later section (when SFL items
exist). The empty cart is wrapped in full site chrome (UtilityBar, Masthead, PrimaryNav,
CategoryNav, SiteFooter) so it functions as a soft landing page.

The transition between empty and filled states is currently an instant conditional
render -- no crossfade or animation. This is a documented P3 nice-to-have (PATINA-062).

## Requirements

1. **REQ-EMPTY-001** -- "Your cart is empty" heading with brand-appropriate messaging.
   Copy adapts per patina via `getPatinaCopy(DS, 'cart.emptyMessage')`.
2. **REQ-EMPTY-002** -- "Start Shopping" / "Continue Shopping" CTA button linking to
   the brand's homepage (simulated). Copy key: `cart.startShopping`.
3. **REQ-EMPTY-003** -- Sign-in banner via `SignInBanner` component with sign-in and
   create-account options. Hidden when user is already signed in.
4. **REQ-EMPTY-004** -- "Shop by Category" grid via `CategoryGrid` component:
   - Categories are brand-specific, sourced from `BRAND_CATEGORIES[brandId]` in
     `navigation.js`.
   - Real category photos via `CATEGORY_IMAGE_MAP` in `emptyCartData.js`, mapped
     to `productImages.js` keys.
   - SVG fallback via `CategorySVG` from `productSvg.jsx` when no photo is available.
   - Max 12 categories shown. "New" and sale entries are filtered out.
   - Hover effects: subtle translate + scale on image.
   - Gradient overlay on each tile for text readability.
   - Responsive: 2 columns on mobile, 4 columns on desktop.
5. **REQ-EMPTY-005** -- Product recommendation carousels via `ProductCarousel`:
   - "Recently Viewed" and "Trending Now" / "Recommendations" sections.
   - Products sourced from the active brand's catalog (`getCatalog(brandId)`).
   - Product cards show image, name, price (with sale formatting).
   - Price scanline alignment: prices align on a consistent horizontal baseline
     across cards (`flex flex-col` + `flex-grow` on name, `min-h-[16px]` on sale
     label line).
   - Shimmer placeholder while images load.
6. **REQ-EMPTY-006** -- Save for Later section visible below the carousels when SFL
   items exist. Display mode controlled by `savedForLaterDisplay` setting.
7. **REQ-EMPTY-007** -- "Track Your Order" link in the empty cart header area.
   Copy key: `cart.trackOrder`.
8. **REQ-EMPTY-008** -- Two-column layout on desktop (main content + sidebar area),
   single-column stack on mobile.
9. **REQ-EMPTY-009** (P3, not implemented) -- Animated transition between empty and
   filled cart states. Currently instant conditional render. Future: crossfade or slide
   respecting `prefers-reduced-motion`.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `savedForLaterDisplay` | string | `'rows'` | SFL display mode on empty cart: `'rows'` or `'cards'` |
| `darkMode` | boolean | `false` | Dark mode toggle |

## Copy Keys

| Key | Used In |
|-----|---------|
| `cart.heading` | Page heading |
| `cart.emptyMessage` | Empty cart body text |
| `cart.startShopping` | Primary CTA button |
| `cart.trackOrder` | Track order link |
| `cart.continueShopping` | Continue shopping link |
| `cart.trendingHeading` | "Trending Now" carousel heading |
| `cart.recentlyViewedHeading` | "Recently Viewed" carousel heading |
| `cart.shoppingCartHeading` | Cart section heading |
| `cart.savedForLaterHeading` | SFL section heading |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-EMPTY` | Empty cart landing page |

## Dark Mode Notes

- Page background inherits from SiteChrome: `isDark ? darkColors.pageBg : '#ffffff'`.
- Category grid cards use `isDark` conditional for backgrounds (`#242120`) and text
  (`#f5f0eb`). The gradient-over-photo pattern works in both modes.
- Product carousel card backgrounds and text adapt via `DS.isDark`.
- "Start Shopping" CTA uses `adaptedCtaColor` from `getDarkBrandColor()` so the
  button stays visible on dark surfaces.

## Mobile Notes

- Category grid switches to single-column on mobile via
  `grid-template-columns: 1fr !important` in `.mobile-layout`.
- Product carousel images constrain to ~150-200px height on mobile vs 250px desktop.
- Horizontal scroll on carousels uses `overflow-x: hidden` with `.hide-scrollbar`.
- "Start Shopping" CTA button goes full-width on mobile.
- All content stacks vertically in a single column.

## Technical Notes

- **Component**: Empty cart branch is inline in `CartPage.jsx`
  (`items.length === 0` conditional).
- **CategoryGrid.jsx**: Standalone component in `src/components/cart-page/`.
  Reads `BRAND_CATEGORIES` from `navigation.js`, maps to images via
  `CATEGORY_IMAGE_MAP` from `emptyCartData.js`.
- **ProductCarousel.jsx**: Standalone component in `src/components/layout/`.
  Reused on the empty cart page and confirmation page ("You May Also Like").
- **Transition**: No animation between empty/filled states. Instant conditional
  render in `CartPage.jsx`.
- **Category limit**: Hard cap at 12 tiles. Excludes categories containing "New"
  or sale-related entries.
- **Image loading**: Shimmer placeholder via `bg-gray-200 animate-pulse` while
  product and category images load.
