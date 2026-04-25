# Empty Cart State -- UAT Test Plan

> Source tickets: PATINA-059, PATINA-060, PATINA-061, PATINA-062
> Components: `CartPage.jsx`, `CategoryGrid.jsx`, `ProductCarousel.jsx`

## Prerequisites

- Start with no items in cart (fresh page load or remove all items).
- Styling mode: Patina (default).
- User signed out (guest mode).

---

## Happy Path

### TC-EMPTY-001: Empty cart messaging

1. Navigate to the cart page with zero items.
2. **Verify**: heading displays "Your cart is empty" (or patina-adapted equivalent).
3. **Verify**: "Start Shopping" CTA button is visible and styled with the brand's CTA color.
4. **Verify**: "Track Your Order" link is visible.

### TC-EMPTY-002: Sign-in banner

1. View the empty cart page while signed out.
2. **Verify**: `SignInBanner` component is visible with sign-in and create-account options.
3. Sign in via the banner.
4. **Verify**: banner disappears after sign-in.

### TC-EMPTY-003: Category grid renders

1. View the empty cart page.
2. **Verify**: "Shop by Category" section is visible with category tiles.
3. **Verify**: tiles have real product photos (not just SVG fallbacks).
4. **Verify**: each tile has a text label with gradient overlay for readability.
5. **Verify**: max 12 categories shown.
6. **Verify**: no "New" or sale-category entries appear in the grid.

### TC-EMPTY-004: Product carousels render

1. View the empty cart page.
2. **Verify**: "Recently Viewed" carousel is visible with product cards.
3. **Verify**: "Trending Now" or "Recommendations" carousel is visible.
4. **Verify**: each card shows product image, name, and price.
5. **Verify**: prices align on a consistent horizontal scanline across all visible cards.

### TC-EMPTY-005: SFL section on empty cart

1. Add 3 items to cart, then save all 3 for later.
2. **Verify**: empty cart message appears (zero active items).
3. **Verify**: "Saved for Later (3 Items)" section is visible below the carousels.
4. **Verify**: "Move to Cart" and "Remove" actions work from the empty cart state.

### TC-EMPTY-006: Transition to filled cart

1. From the empty cart page, use Cart Builder to add items.
2. **Verify**: page switches to the filled cart view immediately.
3. **Verify**: empty cart sections (category grid, carousels) are replaced by
   delivery groups and order summary.

---

## Category Grid

### TC-EMPTY-010: Brand-specific categories

1. Switch to Pottery Barn. View empty cart.
2. **Verify**: categories reflect PB product lines (furniture, bedding, decor, etc.).
3. Switch to Williams-Sonoma.
4. **Verify**: categories reflect WS product lines (kitchen, cookware, tabletop, etc.).
5. Switch to West Elm.
6. **Verify**: categories reflect WE product lines (modern furniture, lighting, rugs, etc.).

### TC-EMPTY-011: Category grid responsive layout

1. View empty cart on desktop viewport (1440px).
2. **Verify**: grid displays in 4 columns.
3. Switch to mobile viewport (375px) via Device Preview.
4. **Verify**: grid switches to 2 columns.
5. **Verify**: no horizontal overflow or broken tiles.

### TC-EMPTY-012: Category tile hover effects

1. Hover over a category tile on desktop.
2. **Verify**: subtle translate + scale animation on the image.
3. **Verify**: tile remains within its grid cell (no overflow).

### TC-EMPTY-013: Image fallback

1. If a category lacks a mapped photo in `CATEGORY_IMAGE_MAP`:
2. **Verify**: SVG fallback renders via `CategorySVG` (not a broken image).

---

## Product Carousels

### TC-EMPTY-020: Carousel horizontal scroll

1. View empty cart with a brand that has 8+ catalog products.
2. **Verify**: carousel shows a row of product cards.
3. Scroll horizontally (or swipe on touch).
4. **Verify**: additional cards are revealed.
5. **Verify**: scrollbar is hidden for a clean appearance.

### TC-EMPTY-021: Sale price formatting

1. View a carousel where some products have sale prices.
2. **Verify**: original price is struck through, sale price displayed in red/amber.
3. **Verify**: sale label line reserves height even on non-sale items (price alignment).

### TC-EMPTY-022: Shimmer loading state

1. Load the empty cart page on a slow connection (or observe initial render).
2. **Verify**: product images show a shimmer placeholder (`bg-gray-200 animate-pulse`)
   before the real image loads.

---

## Edge Cases

### TC-EMPTY-030: Empty cart with no SFL items

1. Navigate to cart with zero active items and zero SFL items.
2. **Verify**: SFL section does not render.
3. **Verify**: category grid and carousels still display.

### TC-EMPTY-031: All items removed (transition from filled)

1. Load a cart with 2 items.
2. Remove both items (one at a time, letting undo bar expire).
3. **Verify**: page transitions to empty cart state after the last item is removed.
4. **Verify**: all empty cart sections render (heading, CTA, categories, carousels).

### TC-EMPTY-032: Brand switch on empty cart

1. View empty cart in Pottery Barn.
2. Switch to Mark and Graham via Control Panel.
3. **Verify**: category grid updates to MG categories.
4. **Verify**: product carousels update to MG products.
5. **Verify**: CTA button uses MG brand color.

---

## Dark Mode

### TC-EMPTY-040: Empty cart in dark mode

1. Enable dark mode (Ctrl+Shift+M) in Patina.
2. Navigate to empty cart.
3. **Verify**: page background is dark (`#1a1714` range).
4. **Verify**: heading text is light and readable.
5. **Verify**: "Start Shopping" CTA uses `adaptedCtaColor` (not invisible on dark bg).
6. **Verify**: category grid tiles are visible with readable text overlays.
7. **Verify**: product carousel cards have dark backgrounds with light text.

---

## Mobile

### TC-EMPTY-050: Empty cart mobile layout

1. Enable Device Preview (mobile, 375px).
2. Navigate to empty cart.
3. **Verify**: all content stacks in a single column.
4. **Verify**: "Start Shopping" CTA is full-width.
5. **Verify**: category grid is 2 columns (not 4).
6. **Verify**: product carousels scroll horizontally without visible scrollbar.
7. **Verify**: no horizontal overflow on the page.

---

## Brand Variants

### TC-EMPTY-060: Empty cart across all 8 active brands

For each brand (PB, WS, WE, PBK, PBT, MG, RJ, GR):

1. Switch to the brand.
2. Navigate to empty cart.
3. **Verify**: brand logo in masthead.
4. **Verify**: CTA button uses the brand's primary/CTA color.
5. **Verify**: category grid shows brand-appropriate categories.
6. **Verify**: product carousel shows products from the brand's catalog.
