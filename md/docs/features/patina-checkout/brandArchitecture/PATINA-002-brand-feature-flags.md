# PATINA-002: Brand Feature Flag System


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-002 |
| **Title** | Brand feature flag system (BOPIS, WG, Gift Wrap, Monogram, Perishable) |
| **Epic / Theme** | Brand Architecture |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Implement per-brand feature flags that control which checkout capabilities are available
for each brand. Not all brands support all features (e.g., Mark & Graham has no BOPIS,
Rejuvenation has no Gift Wrap). These flags must be enforced throughout the cart, checkout,
and item eligibility systems.

### Feature Matrix

| Feature | PB | WS | WE | PBK | PBT | MG | RJ | GR | DM |
|---------|----|----|----|----|-----|----|----|----|----|
| BOPIS | Y | Y | Y | Y | Y | N | Y | N | N |
| Ship to Store | Y | Y | Y | Y | Y | N | Y | N | N |
| White Glove | Y | Y | Y | Y | Y | N | Y | Y | N |
| Gift Wrap | Y | Y | Y | Y | Y | Y | N | Y | Y |
| Monogram | Y | Y | N | Y | Y | Y | N | N | Y |
| Perishable/CYODD | N | Y | N | N | N | N | N | N | N |

### Source Requirements
- REQ-BRAND-004: Feature flags per brand control availability of checkout features

## Acceptance Criteria

- [x] Brand config includes boolean `features` object with flags for each feature
- [x] Cart builder respects feature flags (cannot add BOPIS item for Mark & Graham)
- [x] Item eligibility checks reference brand flags before allowing feature toggles
- [x] UI elements for disabled features are hidden (not disabled) for the active brand
- [x] `brandSupports(brandId, feature)` helper function in `brands.js` for flag checks
- [x] Eligibility helpers in `src/utils/eligibility.js` check brand flags for delivery methods and monogram

## Dependencies

- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) -- Brand theming engine

## Design Notes

- Features that are disabled for a brand should never appear in the UI -- not even as grayed-out options
- The absence of a feature should feel natural, not like something is missing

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
| `furniture.phoneLabel` | furniture |
| `furniture.phoneDescription` | furniture |
| `furniture.phonePlaceholder` | furniture |
| `furniture.phoneErrorTitle` | furniture |
| `furniture.phoneErrorMessage` | furniture |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |
| `MODAL-CART-BUILDER` | Cart builder overlay (Quick Start + Custom mode) |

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

- Flags are part of the brand config object in `src/data/brands.js` under a `features` key
- `brandSupports(brandId, feature)` exported from `brands.js` wraps the lookup
- Eligibility helpers in `src/utils/eligibility.js` cross-reference brand flags with item type eligibility
- Feature flags also gate which categories appear in brand `categories` arrays
