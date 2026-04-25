# PATINA-039: Delivery Status Bar


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-039 |
| **Title** | Delivery status bar with stock/date/social proof |
| **Epic / Theme** | Cart Display & Delivery Grouping |
| **Status** | **Done** — implemented as part of `CartItemRow.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Per-item delivery status bar showing stock status badge, estimated delivery date/window,
and optional social proof text. Rendered as a full-width grey background bar below the
3-column item layout.

### Source Requirements
- REQ-GROUP-006: Delivery status bar per item

## Acceptance Criteria

- [x] Status bar appears below item details in cart row (full-width grey bg)
- [x] Shows stock status badge (text + background from `DELIVERY_GROUP_TYPES` metadata)
- [x] Shows estimated delivery date/window (generated from `daysOutMin/Max` + `windowMin/Max`)
- [x] Social proof text ("47 bought this week") shown for eligible items
- [x] Adapts to item's delivery type: BOPIS = "Ready Today", Digital = "Instant", Perishable = CYODD, etc.
- [x] Hidden for eGift cards (`showDeliveryBar = !isGiftCard`)
- [x] Inline ZIP code editor: "Ship to 94110" with pencil icon to edit
- [x] Surcharge line shown for doorstep ($49) and white glove ($149) groups

## Dependencies

- [PATINA-038](../cartDisplay/PATINA-038-cart-item-row.md) — Cart item row

## Dark Mode / Font Scale

- Delivery bar background adapts in dark mode
- Badge colors use neutral `gray-100`/`gray-700` palette (works in both modes)
- Font sizes use relative units — fontScale applies automatically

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
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `furniture.phoneLabel` | furniture |
| `furniture.phoneDescription` | furniture |
| `furniture.phonePlaceholder` | furniture |
| `furniture.phoneErrorTitle` | furniture |
| `furniture.phoneErrorMessage` | furniture |
| `furniture.phoneSubmit` | furniture |
| `furniture.smsHeading` | furniture |
| `furniture.reviewHeading` | furniture |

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

