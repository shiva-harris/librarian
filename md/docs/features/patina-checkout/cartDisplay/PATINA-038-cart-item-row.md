# PATINA-038: Cart Item Row Layout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-038 |
| **Title** | Cart item row layout (image, details, price, actions) |
| **Epic / Theme** | Cart Display & Delivery Grouping |
| **Status** | **Done** — implemented in `CartItemRow.jsx` |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Each cart item displays as a row with: product image, product name, SKU, color/size
attributes, quantity stepper, unit price, line total, and action links. Row layout
supports all 51 item types including special items (gift cards, swatches, donations).

### Source Requirements
- REQ-GROUP-005: Item row displays image, name, SKU, quantity, price, total, actions

## Acceptance Criteria

- [x] Product image (with shimmer placeholder during load)
- [x] Product name, SKU, and variant attributes (color, size)
- [x] Quantity stepper (see PATINA-027) — hidden for free swatches
- [x] Unit price with sale/clearance formatting (strikethrough original + red sale price)
- [x] Line total (`text-lg font-bold`) and unit price (`text-sm font-medium`, "each" for qty > 1)
- [x] Action links: Remove (with inline confirm), Save for Later, Edit (gift cards, personalization)
- [x] Protection plan checkbox for eligible items (see PATINA-033)
- [x] Gift indicator checkbox for eligible items (see PATINA-030)
- [x] Personalization details box (design name, text, color swatch, surcharge)
- [x] Special item variants: eGift card (To/From/Date), physical gift card, swatch ("Free"), donation (charity logo)
- [x] Delivery status bar with stock badge, delivery window, social proof
- [x] White Glove / Doorstep eligibility callout below delivery bar
- [x] BOPIS store info with "Change Store" and "Switch to Shipping" actions
- [x] Holiday Mode urgency copy with shipping deadline
- [x] Sale mode LTO labels
- [x] Registry badge/ribbon mode
- [x] Inline ZIP code editor
- [x] Optional `linkColor` and `linkWeight` props (e.g., PB lilac `#9B7EB4`)
- [x] Mobile preview layout via `isMobilePreview` prop

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management
- [PATINA-037](../cartDisplay/PATINA-037-delivery-group-component.md) — Delivery group component

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `holidayMode` | boolean | `false` | Holiday urgency messaging with delivery cutoff deadlines and a hard last-date (e.g. Christmas). |
| `saleMode` | boolean | `false` | Promotional sale banners and sale-specific delivery messaging. No hard deadline. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `detailsStyle` | string | `current` | Personalization and gift card detail boxes: Current (plain bordered) or Styled (brand-accented with logo font header and tinted background). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.protection.heading` | modal |
| `modal.protection.whatsCovered` | modal |
| `modal.protection.whatsNotCovered` | modal |
| `modal.protection.howToClaim` | modal |
| `modal.protection.addButton` | modal |
| `modal.allstate.heading` | modal |
| `modal.allstate.addProtection` | modal |
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `giftGiver.occasion.wedding` | giftGiver |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |
| `CART-SALE-MODE` | Cart with Sale Mode promotional banner |
| `CART-HOLIDAY-MODE` | Cart with Holiday Mode urgency banner |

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

- Component: `CartItemRow.jsx` in `src/components/cart-page/`
- One of the most complex components — 20+ visual axes
- Layout: 3-column flex `[Image 250px] [Details flex-1] [Price 140px min]` + full-width delivery bar
- `detailsStyle` prop: `'current'` (plain borders) or `'styled'` (brand-accented left-border boxes)
- Uses `getDarkBrandColor()` from `ds.js` for dark mode brand color adaptation

## Dark Mode / Font Scale

- Full dark mode support via `isDark` / `getDarkBrandColor(brand.id)`:
  - `adaptedUiColor`: warm brand color for dark backgrounds (e.g., PB uses warm taupe instead of near-black)
  - `adaptedCtaColor`: CTA button color adapted for dark mode
  - PB lilac `linkColor` brightened to `#c9a8e8` in dark mode
  - Delivery bar, protection plan row, personalization box all have dark-mode background colors
- Font sizes use relative units throughout — `brand.fontScale` on `<html>` root applies globally
- No `text-[Xpx]` allowed — all sizes in rem
