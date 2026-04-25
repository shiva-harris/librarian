# PATINA-082: Delivery Group Display on Checkout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-082 |
| **Title** | Delivery group display on checkout page |
| **Epic / Theme** | Delivery Display & Scheduling |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Items grouped by delivery type on the checkout page. Four delivery buckets: Parcel
(Ship to Home), Digital, Perishable, and White Glove. Each group shows estimated
delivery window. White Glove includes scheduling info with phone collection.

### Source Requirements
- REQ-DELIV-001: Items grouped by delivery type on checkout
- REQ-DELIV-002: Each group shows delivery window
- REQ-DELIV-004: White Glove scheduling info

## Acceptance Criteria

- [x] Four delivery groups: Parcel, Digital, Perishable, White Glove (order: parcel first)
- [x] Items sub-grouped by delivery date string within each bucket
- [x] Delivery window consolidation: items within 2 weeks share widest window (`consolidateDeliveryWindows`)
- [x] White Glove: brand-tinted scheduling banner + phone collection field
- [x] White Glove: delivery option radios (WG vs Doorstep) for eligible items
- [x] Perishable: CYODD calendar integration (see PATINA-083)
- [x] Brand-colored accent bar (3px left border) on Patina; omitted in Today
- [x] Delivery group icons from `DELIVERY_ICON_MAP` (Truck, WhiteGlove, Store, etc.)
- [x] `deliveryGroupStyle` setting: 'spacing', 'border', 'indent' (combinable array)
- [x] Today: stepped DGO — read-only when `checkoutStep > 2`
- [x] Multi-ship mode: items regrouped by address first, then by delivery type

## Dark Mode

- Accent borders switch to `#f5f0eb` (warm white) for contrast on dark backgrounds.
- Icons use `darkBrand.ui` color. Banner backgrounds adapt to warm charcoal.
- Today: gray backgrounds (`#f9fafb`) for scheduling banners.

## Font Scale

- Delivery headers (`text-lg font-bold`), date strings, and item details all use `rem`.

## Dependencies

- [PATINA-037](../cartDisplay/PATINA-037-delivery-group-component.md) — Delivery group component
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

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
| `delivery.whiteGloveLabel` | delivery |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `FLYOUT-MULTISHIP` | Multi-ship per-item address assignment flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- DeliveryDatePicker uses `isDark` flag: dark backgrounds for selected dates, warm borders for focus states.
- Delivery window urgency text uses `isDark` conditional: `text-amber-400` (dark) vs `text-amber-600` (light).
- Calendar modal uses `DS.modal.*` tokens which adapt via `.patina-dark` CSS overrides for backgrounds, borders, text.

## Mobile Notes

- Date picker calendar renders full-width modal on mobile; inline picker or popover on desktop.
- Calendar grid cells reduce from 56px to 44px on mobile to fit within 375px viewport.
- Delivery window text stacks vertically on mobile instead of horizontal on desktop.

## Technical Notes

- `groupCartItems()` in CheckoutPage.jsx — returns `[{ type, label, dateGroups }]`
- `groupCartItemsByAddress()` for multi-ship — adds address layer above delivery groups
- `renderDeliveryGroup()` function handles both top-level and nested (multi-ship) rendering
- Delivery type metadata from `DELIVERY_GROUP_TYPES` in `src/data/deliveryTypes.js`
