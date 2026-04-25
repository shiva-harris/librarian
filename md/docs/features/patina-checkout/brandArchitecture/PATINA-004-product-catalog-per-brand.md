# PATINA-004: Product Catalog Per Brand


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-004 |
| **Title** | Product catalog per brand with SKU resolution |
| **Epic / Theme** | Brand Architecture |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Each brand has its own product catalog with unique SKUs, product names, prices, and images.
When a cart is built or a brand is switched, products must resolve from the active brand's
catalog. The system must provide `getCatalog(brandId)` and `getRandomProduct(brandId, itemTypeId)`
APIs.

### Source Requirements
- REQ-BRAND-001: Each brand has its own product catalog
- REQ-BRAND-003: Brand switching updates product catalog

## Acceptance Criteria

- [x] Each of the 9 brands has a dedicated product catalog file in `src/data/products/`
- [x] `getCatalog(brandId)` returns the full product list for a brand
- [x] `getRandomProduct(brandId, itemTypeId)` returns a product with name, SKU, price, and image
- [x] Cart items re-resolve to the new brand's catalog on brand switch
- [x] Product images reference registered keys in `src/data/productImages.js` (~16,665 images)
- [x] All 51 item types have coverage across active brand catalogs
- [x] All catalog prices audited for realism across 9 brands

## Dependencies

- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) -- Brand theming engine

## Design Notes

- Product images are real photos from production catalogs (~16,000 on disk)
- Image registry maps descriptive keys to URLs
- Price realism is enforced -- all prices match real WSI product price ranges

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `giftGiver.occasion.wedding` | giftGiver |
| `giftGiver.occasion.baby` | giftGiver |
| `giftGiver.occasion.housewarming` | giftGiver |
| `giftGiver.occasion.birthday` | giftGiver |
| `giftGiver.occasion.retirement` | giftGiver |
| `giftGiver.occasion.graduation` | giftGiver |
| `giftGiver.occasion.anniversary` | giftGiver |
| `giftGiver.progress.wedding` | giftGiver |
| `giftGiver.progress.baby` | giftGiver |
| `giftGiver.progress.housewarming` | giftGiver |
| `giftGiver.progress.birthday` | giftGiver |
| `giftGiver.progress.retirement` | giftGiver |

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

- Catalog files in `src/data/products/` (one per brand): `pottery-barn.js`, `williams-sonoma.js`, `west-elm.js`, `pottery-barn-kids.js`, `pottery-barn-teen.js`, `mark-and-graham.js`, `rejuvenation.js`, `green-row.js`, `dormify.js`
- Registry in `src/data/products/index.js` exports `getCatalog()` and `getRandomProduct()`
- Image keys in `src/data/productImages.js`
- 8 brands are active; Dormify is defined but excluded from `BRAND_IDS`
