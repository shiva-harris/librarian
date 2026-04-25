# PATINA-001: Brand Theming Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-001 |
| **Title** | Brand theming engine: color, typography, logo, favicon per brand |
| **Epic / Theme** | Brand Architecture |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Build the core brand theming engine that drives visual identity across the entire checkout
experience for all 9 WSI brands. Each brand must have its own primary color, CTA color,
font family, SVG wordmark logo, and favicon. The engine must expose a `getBrand(id)` API
that returns the full brand configuration object with resolved `uiColor` and `ctaColor`.

### Brand Definitions

| Brand | ID | Primary Color | CTA Color | UI Font | Logo Font |
|-------|----|---------------|-----------|---------|-----------|
| Pottery Barn | `pottery-barn` | `#000000` | `#990000` (crimson) | Montserrat | Playfair Display |
| Williams Sonoma | `williams-sonoma` | `#111827` | `#af1a31` (WS red) | Roboto | Cormorant Garamond |
| West Elm | `west-elm` | `#212121` | (= primary) | DM Sans | DM Sans |
| Pottery Barn Kids | `pottery-barn-kids` | `#7B9EB8` | (= primary) | Nunito Sans | Nunito Sans |
| Pottery Barn Teen | `pottery-barn-teen` | `#2d4a2d` | (= primary) | Nunito Sans | Nunito Sans |
| Mark & Graham | `mark-and-graham` | `#2C1654` | (= primary) | Jost | Playfair Display |
| Rejuvenation | `rejuvenation` | `#5C6B73` | (= primary) | Raleway | Raleway |
| Green Row | `green-row` | `#454545` | (= primary) | Libre Franklin | Libre Franklin |
| Dormify | `dormify` | `#FF6B6B` | (= primary) | Montserrat | Montserrat |

### Font Scale

Mark & Graham defines `fontScale: 1.22` (its core demographic skews 60+ and Jost renders
denser than other brand fonts). This is applied at the `<html>` root element via `useEffect`
in App.jsx, so all rem-based Tailwind utilities scale proportionally. No fixed pixel font
sizes are allowed anywhere in the codebase.

### Dark Mode Brand Adaptation

Dark mode (Patina-exclusive) adapts brand colors for dark backgrounds via
`getDarkBrandColor(brandId)` in `ds.js`. Each brand gets a warm complementary tone:

| Brand | Light Color | Dark UI Color | Dark CTA Color |
|-------|-------------|---------------|----------------|
| PB | `#000000` | `#d4c4a8` (parchment) | `#cc4444` (lifted crimson) |
| WS | `#111827` | `#c9a96e` (burnished gold) | `#d4384e` (lifted red) |
| PBK | `#7B9EB8` | `#a8c8de` (soft sky) | `#a8c8de` |
| PBT | `#2d4a2d` | `#8fb896` (sage) | `#8fb896` |
| WE | `#212121` | `#b8a99a` (sandstone) | `#b8a99a` |
| MG | `#2C1654` | `#a78bca` (wisteria) | `#6b3fa0` (amethyst) |
| RJ | `#5C6B73` | `#95aab3` (pale slate) | `#95aab3` |
| GR | `#454545` | `#a09484` (driftwood) | `#a09484` |
| DM | `#FF6B6B` | `#FF6B6B` (unchanged) | `#FF6B6B` |

### Source Requirements
- REQ-BRAND-001: Each brand has its own primary color, typography, logo, and favicon
- REQ-BRAND-003: Brand switching updates all site chrome

## Acceptance Criteria

- [x] `getBrand(brandId)` returns complete config: `primaryColor`, `uiColor`, `ctaColor`, `font`, `logoFont`, `logoSvg`, `favicon`
- [x] `uiColor` defaults to `primaryColor` when not explicitly set
- [x] `ctaColor` defaults to `primaryColor` when not explicitly set (PB and WS have explicit overrides)
- [x] SVG logos stored in `public/images/logos/`, favicons in `public/images/favicons/`
- [x] Font families loaded via Google Fonts `<link>` tags in `index.html` (7 families for 9 brands)
- [x] Brand switching updates document title, favicon, and body font
- [x] All 9 brands have valid, distinct configurations (8 active, Dormify defined but not yet active)
- [x] No hardcoded brand colors outside the brand config -- all consumers use `getBrand()`
- [x] `fontScale` property supported (MG = 1.22), applied at `<html>` root via useEffect
- [x] Dark mode brand adaptation via `getDarkBrandColor()` with warm complementary tones
- [x] `BRAND_IDS` export excludes Dormify (not yet active)
- [x] `brandSupports(brandId, feature)` helper for feature flag checks

## Dependencies

- None (foundational)

## Design Notes

- Brand colors are used for buttons, headers, accent bars, and flyout title bars
- Components reference `brand.uiColor` for chrome elements, `brand.ctaColor` for CTA buttons
- Text on brand-colored backgrounds must auto-detect white vs dark text (see PATINA-023)
- In dark mode, components use `DS.darkColors.brandUi` and `DS.darkColors.brandCta` instead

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

- Brand config lives in `src/data/brands.js`
- Logo SVGs are optimized real brand wordmarks in `public/images/logos/`
- DS is passed as a prop (no context provider) -- keeps dependency explicit
- `createDS(mode, { darkMode, brandId })` receives brand ID for dark mode color adaptation
- Font scale useEffect in App.jsx sets `document.documentElement.style.fontSize`
