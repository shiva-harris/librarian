# PATINA-045: Free Swatch Item Row


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-045 |
| **Title** | Free swatch item row and swatch-only checkout flow |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — implemented in `CartItemRow.jsx` + `CartPage.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Free swatches display as $0/"FREE", have static quantity text (no stepper), their own
delivery group with an "Order Swatches Only" action link, and support swatch-only checkout.

### Source Requirements
- REQ-ITEM-005: Free Swatches: $0 displayed as "FREE", own delivery group, swatch-only checkout

## Acceptance Criteria

- [x] Price displays as "FREE" (not $0.00) — `isFree: true` in item type definition
- [x] Swatches appear in Free Swatches delivery group (`freeSwatch` in `DELIVERY_GROUP_TYPES`)
- [x] Static quantity text "Quantity: X" instead of stepper (`showQtyStepper = !isFreeSwatch`)
- [x] "Order Swatches Only" action link in the delivery group header (`actionLink` on freeSwatch type)
- [x] Swatch-only checkout flow via `onSwatchCheckout` callback
- [x] `removeItemsByType('freeSwatch')` used in swatch checkout to separate swatch items

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry
- [PATINA-037](../cartDisplay/PATINA-037-delivery-group-component.md) — Delivery group component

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

- Item type: `freeSwatch` with `isFree: true`, `skipProtection: true`
- `deliveryEligibility: ['standard']`, `isPhysical: true`
- Not eligible for: BOPIS, ship-to-store, gift wrap, monogram
- Delivery group: `freeSwatch` with Palette icon

## Dark Mode / Font Scale

- Inherits dark mode styling from CartItemRow
- Font sizes use relative units — fontScale applies automatically
