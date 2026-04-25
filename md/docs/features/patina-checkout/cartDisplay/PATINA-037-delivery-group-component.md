# PATINA-037: Delivery Group Component


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-037 |
| **Title** | Delivery group component with fixed display order |
| **Epic / Theme** | Cart Display & Delivery Grouping |
| **Status** | **Done** — implemented in `DeliveryGroup.jsx` + `deliveryTypes.js` |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Items in the cart are grouped by delivery type, displayed in a fixed order from fastest
to slowest: BOPIS, Ship to Store, Ship to Home, Perishable, Doorstep, White Glove,
Digital, Free Swatches, Backordered. Each group has a colored accent border, delivery
icon, label, and optional sublabel. Empty groups are hidden.

### Source Requirements
- REQ-GROUP-001: Fixed display order for delivery groups
- REQ-GROUP-002: Each group shows accent border, icon, label, delivery window
- REQ-GROUP-003: Empty groups are hidden

## Acceptance Criteria

- [x] 9 delivery group types defined in `DELIVERY_GROUP_TYPES`
- [x] Fixed display order in `DELIVERY_GROUP_ORDER`: bopis, shipToStore, shipToHome, perishable, doorstep, whiteGlove, digital, freeSwatch, backorder
- [x] Each group header: brand-colored left-border accent (3px), Lucide icon, type label, optional sublabel
- [x] Groups with no items are not rendered (filtered in `CartPage.jsx`)
- [x] Items within each group maintain their add order
- [x] Icons + accent bar are Patina embellishments — **hidden in Today** (`DS.isCurrentDesign`)
- [x] Optional `actionLink` in group header (e.g., "Order Swatches Only" for freeSwatch group)
- [x] Custom WhiteGlove icon component (28px) alongside standard Lucide icons (17px)

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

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
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |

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

- Component: `DeliveryGroup.jsx` in `src/components/cart-page/`
- Delivery type definitions in `src/data/deliveryTypes.js`
- Icons: Truck, Store, Building2, Mail, DoorOpen, Palette, Snowflake, Clock + custom WhiteGloveIcon
- Icon mapping: `ICON_MAP` object maps string names from `deliveryTypes.js` to React components

## Dark Mode / Font Scale

- Accent border: `#f5f0eb` (warm white) in dark mode for contrast; `brandColor` in light mode
- Icon color: `DS.darkColors.brandUi` (warm adapted brand color, e.g., `#b8a99a`) in dark mode
- Action link color: `DS.darkColors.brandUi` in dark mode
- Divider between items: uses `DS.patina.divider` token, adapted to `divide-*` class
- Font sizes use relative units — fontScale applies automatically
