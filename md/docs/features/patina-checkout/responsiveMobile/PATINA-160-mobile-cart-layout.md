# PATINA-160: Mobile-Responsive Cart Layout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-160 |
| **Title** | Mobile-responsive cart layout (single column, stacked summary) |
| **Epic / Theme** | Responsive & Mobile |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Cart page renders as single column at mobile widths (375px+) with order summary stacked
below items instead of sidebar.

### Source Requirements
- REQ-MOBILE-001: Single-column layout at 375px+
- REQ-MOBILE-002: Order summary below items on mobile

## Acceptance Criteria

- [x] Single column layout at viewport < 768px (via `useMobileLayout()` context hook)
- [x] Order summary moves below cart items (not sidebar)
- [x] No horizontal overflow at any width
- [x] All item row elements stack vertically
- [x] Touch-friendly tap targets
- [x] Cart item images and text readable at 375px

## Dependencies

- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Cart summary
- [PATINA-038](../cartDisplay/PATINA-038-cart-item-row.md) — Cart item row

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `devicePreview` | string | `desktop` | Simulate mobile or tablet viewport inside a realistic device frame. Page content renders at the device width with forced mobile layout. |

## Copy Keys

| Key | Section |
|-----|--------|
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |
| `summary.freeShipping` | summary |
| `summary.regularPrice` | summary |
| `summary.yourSavings` | summary |
| `summary.shippingProcessing` | summary |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (Worst Case scenario) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Dark mode works independently of mobile layout — `isDark` and `isMobileLayout` are orthogonal properties.
- Both dark mode and mobile layout can be active simultaneously; components handle both conditions correctly.
- Dark mode CSS overrides (`.patina-dark`) apply globally regardless of viewport width.
- No mobile-specific dark palette — the warm charcoal palette works well on small screens.

## Mobile Notes

- `useMobileLayout()` hook returns `{ isMobileLayout, isTabletLayout }` — true when Device Preview is Mobile/Tablet or viewport <768px.
- `@container (max-width: 767px)` queries fire for both Device Preview (375px frame) and real mobile browsers.
- Key mobile overrides: `flex-direction: column`, `width: 100%`, `padding: 12px` (reduced from 24px), `gap: 12px` (from 16px+).
- Font sizes reduce ~1px on mobile: body goes from `text-sm` (14px) to 13px via container query.

## Technical Notes

- Triggered by `settings.devicePreview === 'mobile'` (375x812 iPhone frame)
- Mobile detection via `useMobileLayout()` context hook from `MobileLayoutContext.jsx` (migrated from `isMobilePreview` prop drilling in v0.9.99.67)
- Device preview renders content in a simulated device frame with notch/home indicator
- 18+ components consume `useMobileLayout()` for responsive behavior
- CSS `.mobile-layout` class system with `@container` queries (migrated from prop-based inline styles)
