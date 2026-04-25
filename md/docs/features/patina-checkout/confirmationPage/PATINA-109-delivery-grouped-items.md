# PATINA-109: Delivery-Grouped Item Display


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-109 |
| **Title** | Delivery-grouped item display with dates |
| **Epic / Theme** | Confirmation Page |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Items on confirmation page grouped by delivery type with estimated delivery dates,
matching the grouping used on cart and checkout pages.

### Source Requirements
- REQ-CONF-003: Items grouped by delivery type with dates
- REQ-CONF-011: Rush shipping displayed as "Next-Day Rush Shipping"

## Status: Implemented

## Acceptance Criteria

- [x] Items grouped by delivery type using `DELIVERY_GROUP_ORDER` from `deliveryTypes.js`
- [x] Each group shows delivery type icon (from `DELIVERY_ICON_MAP`) and estimated dates
- [x] Delivery windows consolidated within 2 weeks for shipToHome and whiteGlove types
- [x] Rush shipping label and surcharge displayed when applicable
- [x] Item details: image (ProductImage), name, quantity, unit price, line total
- [x] Sale price shown in red with original price struck through
- [x] BOPIS groups show store name in header

## Dependencies

- [PATINA-108](../confirmationPage/PATINA-108-confirmation-layout.md) — Confirmation layout
- [PATINA-037](../cartDisplay/PATINA-037-delivery-group-component.md) — Delivery groups

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `rushShippingToggle` | boolean | `true` | Show rush/next-day shipping option. When off, shipping speed section is hidden entirely. |

## Copy Keys

| Key | Section |
|-----|--------|
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |
| `confirmation.printOrder` | confirmation |
| `confirmation.viewEmail` | confirmation |
| `confirmation.orderNumberLabel` | confirmation |
| `confirmation.emailReceiptLabel` | confirmation |
| `confirmation.printButton` | confirmation |
| `confirmation.emailPreviewButton` | confirmation |
| `confirmation.conciergeHeading` | confirmation |
| `confirmation.conciergeMessage` | confirmation |
| `confirmation.shippingDetailsHeading` | confirmation |
| `delivery.whiteGloveLabel` | delivery |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- ConfirmationPage uses `isDark` and `getDarkBrandColor()` for all dark styling throughout the page.
- Checkmark animation adapts: white (#f5f0eb) check on dark background (#242120) with warm ring animation.
- Order detail cards use `DS.card.base` + `isDark` conditional backgrounds (#2e2a27 dark, white light).
- Order number and key info use `isDark ? 'text-[#f5f0eb]' : 'text-gray-900'` for text hierarchy.

## Mobile Notes

- ConfirmationPage uses `useMobileLayout()` to adjust layout and hide desktop-only elements.
- Checkmark animation hidden on mobile (saves vertical space); shown on desktop only via `isMobileLayout` conditional.
- Order items list stacks full-width on mobile: `width: 100% !important`, `flex: none !important`.
- Item details shift from 3-column to stacked layout on mobile via container query overrides.

## Technical Notes

- `normalizeItem()` in ConfirmationPage.jsx handles both scenario and cart-builder item shapes
- `groupByDelivery()` groups items and consolidates delivery windows
- `CONSOLIDATION_TYPES = ['shipToHome', 'whiteGlove']` for window merging
