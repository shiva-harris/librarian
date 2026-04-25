# PATINA-006: Holiday Content Participation Rules


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-006 |
| **Title** | Holiday content participation rules per brand |
| **Epic / Theme** | Brand Architecture |
| **Priority** | P2 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Holiday-themed content (banners, urgency messaging, delivery cutoff dates) is
assortment-driven, meaning not all brands participate in all holidays. Company-wide sale
events include all brands including Rejuvenation. The system must support per-brand
holiday participation flags.

### Source Requirements
- REQ-BRAND-006: Holiday-themed content is assortment-driven
- REQ-BRAND-007: Company-wide sale events include all brands including Rejuvenation

## Acceptance Criteria

- [x] `holidayMode` setting enables seasonal banners and urgency messaging
- [x] `saleMode` setting enables promotional sale banners across all brands
- [x] Holiday delivery cutoff messaging adapts per brand
- [x] Sale mode banners are brand-agnostic (all brands show them)
- [x] Both settings are boolean toggles in the Control Panel

## Dark Mode Considerations

- Holiday/sale banners adapt to dark mode via the `.patina-dark` CSS cascade
- Amber/promotional colors shift to warm bumblebee yellows in dark mode (`#ffe566`, `#ffe033`)
- Red urgency colors shift to brighter reds (`#f87171`, `#fca5a5`) for readability on dark surfaces

## Dependencies

- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) -- Brand theming engine

## Design Notes

- Holiday mode adds urgency badges and delivery cutoff banners
- Sale mode adds promotional banners across all brands

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `holidayMode` | boolean | `false` | Holiday urgency messaging with delivery cutoff deadlines and a hard last-date (e.g. Christmas). |
| `saleMode` | boolean | `false` | Promotional sale banners and sale-specific delivery messaging. No hard deadline. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `sale.headline` | sale |
| `sale.promoCode` | sale |
| `holiday.shippingDeadlines` | holiday |
| `holiday.orderBy` | holiday |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (Worst Case scenario) |
| `CART-SALE-MODE` | Cart with Sale Mode promotional banner |
| `CART-HOLIDAY-MODE` | Cart with Holiday Mode urgency banner |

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

- Settings: `holidayMode` (bool, default false), `saleMode` (bool, default false)
- Both controlled from the Control Panel under Cart Page settings
