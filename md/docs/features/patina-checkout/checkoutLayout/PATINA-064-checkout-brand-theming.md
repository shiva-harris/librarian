# PATINA-064: Checkout Section Ordering and Brand Theming


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-064 |
| **Title** | Section ordering and brand theming |
| **Epic / Theme** | Checkout Layout & Navigation |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Checkout page adapts to the active brand: accent strip below header, brand-colored
delivery group separators, and brand-tinted informational banners.

### Source Requirements
- REQ-CHKOUT-003: Brand-aware theming on checkout

## Acceptance Criteria

- [x] Brand accent strip below checkout header
- [x] Delivery group separators use brand color (3px left border with `brandColor`)
- [x] Informational banners use brand-tinted backgrounds (`brandTint()`)
- [x] All brand colors produce readable text (via `getTextColor()`)
- [x] Checkout theming updates on brand switch
- [x] PB lilac link color system: action links use `linkColor` prop (lilac #9B7EB4) with hover darkening to `#7B5E9E`
- [x] CTA button uses `brand.ctaColor` (falls back to `brand.primaryColor`)

## Dark Mode

- Delivery group accent borders switch to `#f5f0eb` (warm white) in dark mode for contrast.
- Delivery group icons use `darkBrand.ui` color (from `getDarkBrandColor()`).
- Brand-tinted banners (WG scheduling, perishable CYODD) adapt with warm charcoal gradients.
- PB lilac brightens to `#c9a8e8` in dark mode; hover darkens to `#c4a8e0`.
- Standard link color changes from `LINK_COLOR` (#11618c) to warm sky `#7db8d4`.
- CTA buttons use `DS.darkColors.brandCta` for visibility on dark backgrounds.

## Font Scale

- Delivery group headers (`text-lg font-bold`) scale with `rem` and `brand.fontScale`.

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout
- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) — Brand theming

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `delivery.whiteGloveLabel` | delivery |
| `delivery.whiteGloveSublabel` | delivery |
| `delivery.shipToHomeLabel` | delivery |
| `delivery.shipToHomeSublabel` | delivery |
| `delivery.doorstepLabel` | delivery |
| `delivery.doorstepSublabel` | delivery |
| `delivery.perishableLabel` | delivery |
| `delivery.perishableSublabel` | delivery |
| `delivery.digitalLabel` | delivery |
| `delivery.digitalSublabel` | delivery |
| `delivery.bopisLabel` | delivery |
| `delivery.bopisSublabel` | delivery |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CheckoutPage computes `adaptedBrandColor`, `adaptedCtaColor`, `adaptedLinkColor` via `getDarkBrandColor()` for all child components.
- Section cards use `DS.card.base` which remaps to dark backgrounds (#242120) in `.patina-dark` CSS.
- Progress step circles use `isDark` flag for dark mode colors (white borders on dark backgrounds).
- Alert/info boxes switch: `border-sky-700/60 bg-sky-950/30` (dark) vs `border-sky-200 bg-sky-50/30` (light).

## Mobile Notes

- Sidebar order summary moves below main content on mobile via `order:` CSS properties.
- Main content and sidebar both become `width: 100% !important` on mobile (vs `flex-1` / `300px` on desktop).
- Sidebar sticky positioning removed on mobile: `.checkout-sidebar-sticky { position: static !important }`.
- Section padding reduces from `p-6` to `p-4` on mobile throughout checkout.

