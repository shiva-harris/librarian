# PATINA-143: Alternative Product Recommendation Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-143 |
| **Title** | Alternative product recommendation engine |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Engine to recommend alternative products for unavailable items. Criteria: same category,
in stock, same or earlier delivery window.

### Source Requirements
- REQ-INV-009: Alternative criteria: same category, in stock, same or earlier delivery

## Acceptance Criteria

- [x] Alternatives sourced from same product category
- [x] All alternatives must be in stock
- [x] Delivery window same as or faster than original item
- [x] Alternatives keyed by item number for deterministic results
- [x] Multiple alternatives per item (3-6 typical)
- [x] Product cards show: image, name, price, delivery estimate

## Dependencies

- [PATINA-004](../brandArchitecture/PATINA-004-product-catalog-per-brand.md) — Product catalog

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- FlyoutContainer uses `isDark` conditional: `bg-[#1e1b18] border-[#4a4543]` in dark mode vs `bg-white`.
- Alternative product cards adapt with dark backgrounds and warm light text on dark surfaces.
- Selection button uses `adaptedCtaColor` from `getDarkBrandColor()` for dark mode consistency.
- Flyout footer disabled buttons: `isDark ? '#3a3533' : '#d1d5db'` backgrounds.

## Mobile Notes

- Flyout renders at `w-[90vw]` on mobile with `slideInUp` animation from bottom; `w-[480px]` with `slideInRight` on desktop.
- Alternative product grid single-column on mobile vs 2-column on desktop.
- Flyout height responsive: `max-height: calc(100vh - 100px)` on mobile to account for touch controls.
- Action buttons stack vertically on mobile for adequate touch target sizing.

## Technical Notes

- Alternatives data in `src/data/alternatives.js`
- Product card component: `ProductCard.jsx`
