# Site Chrome

> PATINA-003

## Description

Site chrome is the persistent navigation and branding frame that wraps every page in Patina:
UtilityBar, Masthead, PrimaryNav, CategoryNav at the top, and SiteFooter at the bottom.
Together these six components create the illusion that the user is inside a real WSI brand
website, not a standalone prototype. Every element is brand-aware, dark-mode-aware, and
mobile-responsive.

The chrome matches real production PB/WS/WE layouts at pixel parity where possible. Sister
brand links, category navigation, search bar, account icons, and footer columns all update
dynamically when the active brand changes.

## Requirements

### SiteChrome Wrapper (Layout Orchestrator)

1. `SiteChrome.jsx` assembles the full page wrapper: UtilityBar > Masthead > PrimaryNav >
   CategoryNav > `{children}` > ProductCarousel(s) > SiteFooter.
2. All navigation chrome is hidden when printing (`.no-print` class) -- the confirmation
   page header provides sufficient context for printed receipts.
3. A WCAG 2.1 skip-link (`<a href="#main-content">Skip to main content</a>`) is rendered
   before all navigation for keyboard users.
4. `suppressCarousels` prop allows pages to control their own carousel rendering (e.g.,
   empty cart page needs custom ordering with category grid between carousels).
5. Background color adapts to dark mode via `DS.darkColors.pageBg` and to special patinas
   (Nice City uses translucent backgrounds for gradient visibility).

### UtilityBar

6. Dark bar at the very top of the page with sister brand links (left) and promo text (right).
7. Background uses the brand's `uiColor` in light mode, `#1a1714` in dark mode.
8. Sister brand links sourced from `SISTER_BRANDS` in `navigation.js`.
9. Right side shows promo financing text and "My Store & Events" link (hidden below `lg` breakpoint).
10. Returns `null` on mobile viewports -- too many links for narrow widths.

### Masthead

11. Three-zone layout: search bar (left) | brand logo (center) | utility icons + cart (right).
12. Brand logo loaded from `public/images/logos/{brand}.svg` via the `logoSvg` path in `brands.js`.
13. Cart icon shows item count badge when `cartItemCount > 0`.
14. Account icon opens the sign-in modal (when not signed in) or shows a signed-in dropdown
    with the user's name and a Sign Out option.
15. In dark mode, icons switch from `text-gray-600` to `text-[#d4ccc4]` for visibility.
16. On mobile: hamburger + search icon (left) | logo (center) | account + cart (right).
17. Hamburger menu overlay includes: X close + brand logo, utility icon row (Favorites,
    Recently Viewed, Track Order, Stores), and vertical category list with chevrons.
18. Hamburger menu closes on Escape key and auto-closes when viewport crosses `md` breakpoint.

### PrimaryNav

19. Centered horizontal row of lifestyle/editorial links below the Masthead.
20. Font weight 300 (light), 14px, no bottom border -- visual boundary comes from CategoryNav.
21. Links sourced from `LIFESTYLE_NAV` in `navigation.js`.
22. Returns `null` on mobile -- collapses into the Masthead hamburger menu.
23. Border color adapts to dark mode: `#3a3533` (dark) vs `rgb(195, 191, 186)` (light).

### CategoryNav

24. Brand-specific product category navigation bar below PrimaryNav.
25. Categories sourced from `BRAND_CATEGORIES[brandId]` in `navigation.js` -- each brand has
    its own set of categories.
26. "Sale" category renders in red (`text-red-600`) with `font-medium`.
27. Horizontal scroll with hidden scrollbar for brands with many categories.
28. Returns `null` on mobile -- categories move into the Masthead hamburger drawer.
29. Border color adapts to dark mode.

### SiteFooter

30. Five-column grid: Customer Service, Credit Card, Design Services, About Us, Email Signup.
31. Footer columns sourced from `getFooterColumns(brandName)` in `navigation.js`.
32. Social icons row: Instagram, Facebook, YouTube, Pinterest, TikTok.
33. Legal bar at the bottom with Terms & Privacy links (trigger `onShowLegal` callback).
34. Grid collapses to 2 columns on mobile viewports.
35. Email signup CTA button uses `adaptedCtaColor` for brand-appropriate styling.
36. In dark mode, CTA uses `DS.darkColors.brandCta` to avoid invisible near-black buttons.

### Product Carousels

37. "You May Also Like" and "Recently Viewed" carousels render below page content and above
    the footer (unless `suppressCarousels` is true).
38. "Recently Viewed" heading uses `getPatinaCopy(DS, 'cart.recentlyViewedHeading')` for
    patina-aware copy.

## Setting Keys

No dedicated settings -- site chrome is always on. Brand selection (`brandId`) controls
which brand's navigation, logo, categories, and footer appear.

## Copy Keys

| Key | Component | Purpose |
|-----|-----------|---------|
| `cart.recentlyViewedHeading` | SiteChrome | Patina-aware heading for Recently Viewed carousel |

## Screen IDs

No dedicated screen IDs for chrome components. Chrome is present on every page, not a
navigable destination.

## Dark Mode Notes

- UtilityBar: background switches to `#1a1714`.
- Masthead: icons switch to warm light tones (`#d4ccc4` / `#f5f0eb`). Logo SVGs are
  inverted via CSS filter in `darkModeCss.js`.
- PrimaryNav / CategoryNav: border colors adapt. Text inherits from dark mode cascade.
- SiteFooter: CTA button uses `getDarkBrandColor()` to avoid invisible near-black buttons.
- SiteChrome wrapper: background set via `DS.darkColors.pageBg` inline style.

## Mobile Notes

- UtilityBar, PrimaryNav, CategoryNav all return `null` when `isMobileLayout` is true.
- Masthead switches to hamburger + compact icons layout.
- SiteFooter grid collapses from 5 to 2 columns.
- All components use `useMobileLayout()` hook for JS-level awareness.

## Technical Notes

- **Source files**: `src/components/layout/SiteChrome.jsx`, `Masthead.jsx`, `UtilityBar.jsx`,
  `PrimaryNav.jsx`, `CategoryNav.jsx`, `SiteFooter.jsx`
- **Navigation data**: `src/data/navigation.js` (SISTER_BRANDS, LIFESTYLE_NAV, BRAND_CATEGORIES,
  getFooterColumns)
- **Brand logos**: `public/images/logos/{brand-id}.svg`
- All chrome components receive `DS` prop for dark mode and patina styling.
- All chrome components receive `brand` prop for brand-aware rendering.
- SignInBanner lives inside `CartPage`'s left column, not in SiteChrome -- matches real PB layout.
