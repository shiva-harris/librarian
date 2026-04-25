# PATINA-005: PB-Specific Styling Exceptions


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-005 |
| **Title** | PB-specific styling exceptions (image ratio, lilac links) |
| **Epic / Theme** | Brand Architecture |
| **Priority** | P2 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Pottery Barn has unique styling requirements that differ from all other brands: landscape
product image aspect ratio and an optional lilac-colored action link treatment. The lilac
color (`#9B7EB4`) is a Patina-originated design choice, not a production PB color -- it was
chosen because it complements PB's near-black palette. These exceptions must be
conditionally applied when the active brand is Pottery Barn.

### Source Requirements
- REQ-BRAND-008: Pottery Barn has unique styling: landscape product image aspect ratio, optional lilac action link color (Patina-originated)

## Acceptance Criteria

- [x] Product images on PB use landscape aspect ratio (wider than tall)
- [x] Action links (Remove, Save for Later, Edit) display in lilac when PB is active and setting enabled
- [x] Lilac link color is controlled by setting `pbLinkColor` with values `'current'` or `'lilac'`
- [x] No PB-specific styling leaks to other brands
- [x] Both image ratio and link color are conditionally applied, not hardcoded
- [x] Lilac links also applied in Furniture checkout sandbox (`FurnitureApp.jsx`)

## Dark Mode Considerations

- In dark mode, the lilac link color (`#9B7EB4`) remains readable on dark charcoal backgrounds (WCAG AA compliant)
- The `linkColor` prop is passed through to `CartItemRow.jsx` which applies it via inline styles

## Dependencies

- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) -- Brand theming engine

## Design Notes

- Lilac action links are a Patina-originated design choice (not production PB)
- The landscape image ratio affects cart item rows and product cards
- Lilac hover state darkens to a deeper shade for visual feedback

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `chatFurnitureCheckout` | boolean | `true` | Show the Design Specialist chat widget on the furniture checkout page. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |
| `coverageDisplay` | string | `inline` | Furniture Checkout only: how \ |

## Copy Keys

| Key | Section |
|-----|--------|
| `furniture.phoneLabel` | furniture |
| `furniture.phoneDescription` | furniture |
| `furniture.phonePlaceholder` | furniture |
| `furniture.phoneErrorTitle` | furniture |
| `furniture.phoneErrorMessage` | furniture |
| `furniture.phoneSubmit` | furniture |
| `furniture.smsHeading` | furniture |
| `furniture.reviewHeading` | furniture |
| `furniture.reviewSubheading` | furniture |
| `furniture.supportCopy` | furniture |
| `furniture.supportChat` | furniture |
| `furnitureConfirmation.thanksHeadline` | furnitureConfirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FURNITURE-CHECKOUT` | Furniture checkout (Patina, White Glove items) |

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

- Setting key: `pbLinkColor` with values `'current'` | `'lilac'` (default: `'current'`)
- `PB_LILAC` constant = `'#9B7EB4'` defined in App.jsx
- `isPbLilac` computed as `brandId === 'pottery-barn' && settings.pbLinkColor === 'lilac'`
- Passed as `linkColor` prop to `CartItemRow.jsx` and checkout components
- `CartItemRow.jsx` applies the color via inline style on action links with hover darkening
