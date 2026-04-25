# PATINA-041: Shimmer Image Loading Placeholder


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-041 |
| **Title** | Shimmer image loading placeholder |
| **Epic / Theme** | Cart Display & Delivery Grouping |
| **Status** | **Done** — implemented via CSS `.shimmer` class + `onLoad` fade-in |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Product images load with a shimmer/skeleton placeholder animation to prevent layout
shift (CLS) while images are loading.

### Source Requirements
- REQ-GROUP-007: Product images load with shimmer placeholder

## Acceptance Criteria

- [x] Placeholder matches the image dimensions to prevent layout shift (parent element has fixed dimensions)
- [x] Shimmer animation runs until image loads (CSS `.shimmer` class in `index.css`)
- [x] Smooth fade-in transition when image loads (`opacity: 0` initial, `opacity: 1` on `onLoad`)
- [ ] Shimmer respects `prefers-reduced-motion` (static gray placeholder instead) — **not verified**, may need explicit `@media (prefers-reduced-motion)` override
- [x] Works across: cart rows (`CartItemRow`), product cards (`ProductCarousel`, `ProductCard`), category grid (`CategoryGrid`), checkout page

## Dependencies

- [PATINA-025](../designSystem/PATINA-025-reduced-motion.md) — Reduced motion support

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

- DeliveryGroup accent bar switches color: `#f5f0eb` (warm white) in dark mode for contrast, `brandColor` in light mode.
- CartItemRow uses `getDarkBrandColor(brand?.id)` to adapt all brand-colored UI elements (prices, links, buttons) for dark backgrounds.
- Icons in delivery groups switch: `isDark ? '#f5f0eb' : brandColor` to maintain visibility while preserving brand identity.
- Dividers between items use `DS.patina.divider` token which adapts to warm dark border color (#3a3533) in dark mode.

## Mobile Notes

- Item image size: 250px on desktop, 80px on mobile via `@container` rules (`width: 80px !important`).
- Quantity stepper and action buttons stack vertically on mobile; details shift from 3-column to stacked layout.
- DeliveryGroup header icon hidden on mobile to save space; accent bar remains as visual separator.
- Item row gap reduces from 24px (desktop) to 12px (mobile) via `.checkout-item-row` container query.

## Technical Notes

- `.shimmer` CSS class defined in `src/styles/index.css` — creates a moving gradient highlight animation
- Images start with `style={{ opacity: 0, transition: 'opacity 0.3s ease' }}` and set `opacity: 1` in their `onLoad` handler
- Used in: `CartItemRow.jsx`, `CategoryGrid.jsx`, `ProductCarousel.jsx`, `ProductCard.jsx`, `productSvg.jsx`

## Dark Mode / Font Scale

- Shimmer animation is purely visual and does not require dark mode adaptation (grey gradient works in both modes)
- No font size impact
