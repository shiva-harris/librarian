# PATINA-040: Delivery Consolidation Logic


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-040 |
| **Title** | Delivery consolidation logic (14-day window merge) |
| **Epic / Theme** | Cart Display & Delivery Grouping |
| **Status** | **Not implemented** — requirement defined, not built |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Ship to Home and White Glove items with delivery windows within 14 days of each other
may be merged into a single delivery group for display purposes, reducing visual
complexity for the customer.

### Source Requirements
- REQ-GROUP-004: Delivery consolidation within 14-day window

## Current State (v0.9.99.38)

Delivery consolidation is not implemented. Items are always grouped by their exact
delivery type (`deliveryGroupType` field) and displayed in the fixed order defined in
`DELIVERY_GROUP_ORDER`. There is a `src/utils/delivery.js` utility file for delivery
date parsing and window consolidation, but the CartPage does not invoke any merge logic.

## Acceptance Criteria

- [ ] Consolidation evaluates delivery windows across Ship to Home and White Glove groups — **not implemented**
- [ ] Groups within 14-day window are visually merged — **not implemented**
- [ ] Merged group shows combined delivery window (earliest to latest) — **not implemented**
- [ ] Individual item delivery dates still shown per item — N/A
- [ ] Consolidation is optional and does not affect actual shipping — N/A

## Dependencies

- [PATINA-037](../cartDisplay/PATINA-037-delivery-group-component.md) — Delivery group component

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |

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

See docs/reference/SCREEN-IDS.md for navigation.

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

