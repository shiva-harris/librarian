# PATINA-003: Site Chrome Adaptation Per Brand


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-003 |
| **Title** | Site chrome adaptation: nav, footer, utility bar per brand |
| **Epic / Theme** | Brand Architecture |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Each brand's site chrome (utility bar, masthead, primary navigation, category navigation,
and footer) must update instantly when the active brand changes. Navigation categories,
sister brand links, and footer content are all brand-specific.

### Source Requirements
- REQ-BRAND-003: Brand switching updates all site chrome

## Acceptance Criteria

- [x] Utility bar shows correct sister brand links for the active brand
- [x] Masthead displays brand SVG logo, search bar, account icon, and cart icon
- [x] Primary nav shows brand-appropriate lifestyle links
- [x] Category nav shows brand-specific product categories
- [x] Footer renders brand-specific 5-column layout with correct links
- [x] All chrome elements re-render on brand switch without page reload
- [x] Navigation data is sourced from centralized per-brand config in `navigation.js`

## Dark Mode Considerations

- In dark mode (Patina only), site chrome backgrounds shift to warm charcoal (`DS.page.chromeBg`)
- Brand SVG logos are auto-inverted via CSS filter: `filter: invert(1) brightness(0.9) sepia(0.1)`
- Text and icon colors adapt through the `.patina-dark` CSS cascade

## Dependencies

- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) -- Brand theming engine

## Design Notes

- Sister brand links in utility bar link to other WSI brands
- Footer typically has 5 columns of links
- Dark mode logo inversion is handled via runtime CSS injection (DARK_MODE_CSS in App.jsx)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `chrome.search` | chrome |
| `chrome.account` | chrome |
| `chrome.signedInAs` | chrome |
| `chrome.signOut` | chrome |
| `chrome.cart` | chrome |
| `chrome.favorites` | chrome |
| `chrome.trackOrder` | chrome |
| `chrome.giftCards` | chrome |
| `chrome.recents` | chrome |
| `chrome.stores` | chrome |
| `chrome.recentlyViewed` | chrome |
| `chrome.promoFinancing` | chrome |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Brand logos invert via CSS filter (`invert(1) brightness(0.9) sepia(0.1)`) in `.patina-dark` to show light versions on dark backgrounds.
- Brand `primaryColor` is never used directly on dark surfaces — `getDarkBrandColor(brandId)` maps each brand to a warm complementary tone (PB #000000 → #d4c4a8 parchment, WS #111827 → #c9a96e burnished gold).
- SiteChrome applies `darkColors.pageBg` (#1a1714) and `darkColors.textPrimary` (#f5f0eb) from DS for the page wrapper.
- Masthead icon color switches from `text-gray-600` (light) to `#d4ccc4` (warm off-white) in dark mode for visibility.

## Mobile Notes

- Masthead switches to icon-only hamburger menu on mobile (375px) via `useMobileLayout()` context; full search bar hidden.
- Logo sizes use `clamp()` CSS (14px–28px) to scale responsively across viewports.
- Search bar hidden on mobile (`hidden md:block`); search icon shown instead.
- Sister brand links in UtilityBar stack or truncate on narrow viewports to prevent horizontal overflow.

## Technical Notes

- Navigation data lives in `src/data/navigation.js`
- Components: `UtilityBar.jsx`, `Masthead.jsx`, `PrimaryNav.jsx`, `CategoryNav.jsx`, `SiteFooter.jsx`
- All in `src/components/layout/`
- `SiteChrome.jsx` wraps all chrome components into a single page wrapper
