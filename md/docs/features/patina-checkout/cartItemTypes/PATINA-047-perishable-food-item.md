# PATINA-047: Perishable Food Item


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-047 |
| **Title** | Perishable food item with CYODD flag |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — implemented in `itemTypes.js` + `CartItemRow.jsx` + `DeliveryDatePicker.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Perishable food items have CYODD (Choose Your Own Delivery Date) calendar selection.
They appear in their own Perishable delivery group with a Snowflake icon.

### Source Requirements
- REQ-ITEM-007: Perishable Foods: WS-only, non-returnable, CYODD eligible

## Acceptance Criteria

- [x] Available in Cart Builder regardless of brand (item type is defined globally)
- [x] Appears in Perishable delivery group with Snowflake icon
- [x] `specialFlags: ['perishable', 'expeditedOnly']` on the item type
- [x] `cyodd: true` enables Choose Your Own Delivery Date calendar flow
- [x] Perishable delivery group sublabel: "Scheduled Delivery -- Choose Your Date"
- [x] `isCYODD: true` on the delivery type enables `DeliveryDatePicker` component
- [x] Route-filtered calendar picker for delivery date selection (`deliveryRoutes.js`)
- [x] Not BOPIS eligible, not ship-to-store eligible
- [x] Not warranty eligible

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry
- [PATINA-002](../brandArchitecture/PATINA-002-brand-feature-flags.md) — Brand feature flags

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
| `giftGiver.occasion.wedding` | giftGiver |
| `giftGiver.occasion.baby` | giftGiver |
| `giftGiver.occasion.housewarming` | giftGiver |
| `giftGiver.occasion.birthday` | giftGiver |
| `giftGiver.occasion.retirement` | giftGiver |
| `giftGiver.occasion.graduation` | giftGiver |
| `giftGiver.occasion.anniversary` | giftGiver |
| `giftGiver.progress.wedding` | giftGiver |
| `giftGiver.progress.baby` | giftGiver |
| `giftGiver.progress.housewarming` | giftGiver |
| `giftGiver.progress.birthday` | giftGiver |
| `giftGiver.progress.retirement` | giftGiver |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |
| `MODAL-CART-BUILDER` | Cart builder overlay (Quick Start + Custom mode) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CartItemRow adapts colors for all 15+ item types: product price, sale price, strikethrough, and urgency text all use `isDark` conditional.
- Gift card items use conditional background: `isDark ? '#2e2a27' : '#f0f0f0'` for the special item card.
- Warning labels (made-to-order, final sale) use amber/orange borders visible on both light and dark backgrounds.
- Personalized item design preview box uses warm dark background (#2e2a27) in dark mode.

## Mobile Notes

- Item name font scales: 14px desktop → 13px mobile via `.checkout-item-name` font-size override.
- Item images constrain to 80×80px on mobile vs 250×250px desktop via container queries.
- SKU label hidden on mobile; item description details stack vertically instead of horizontal layout.
- All item type badges (gift card, perishable, personalized) resize proportionally on narrow viewports.

## Technical Notes

- Item type: `perishableFood` with `category: 'food'`, `sizeClass: 'medium'`
- Delivery routes in `src/data/deliveryRoutes.js` filter available dates by route schedule
- `DeliveryDatePicker.jsx` in `src/components/checkout/` renders the inline calendar

## Dark Mode / Font Scale

- Inherits dark mode styling from CartItemRow and delivery group
- Font sizes use relative units — fontScale applies automatically
