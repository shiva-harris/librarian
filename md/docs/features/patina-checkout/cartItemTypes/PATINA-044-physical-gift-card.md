# PATINA-044: Physical Gift Card Item Row


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-044 |
| **Title** | Physical gift card item row |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — implemented in `CartItemRow.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Physical gift cards are shipped denomination SKUs ($25-$500) that ship like regular products.
They have their own cart row variant with a physical card SVG image.

### Source Requirements
- REQ-ITEM-003: Physical Gift Card: fixed denomination SKUs, ships like regular product
- REQ-ITEM-004: Physical = fixed SKUs

## Acceptance Criteria

- [x] Physical gift card routed to standard delivery (`deliveryEligibility: ['standard']`, `isPhysical: true`)
- [x] Price range: $25-$500 (`priceRange: [25, 500]`)
- [x] Ships like a regular parcel item
- [x] No protection plan available (`skipProtection: true`, `warrantyEligible: false`)
- [x] Quantity stepper shown (`skipQuantity: false`)
- [x] Gift wrap eligible (`giftWrapEligible: true`)
- [x] BOPIS eligible (`bopisEligible: true`)
- [x] GiftCardSVG renders with `type="physical"` variant

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry

## Dark Mode / Font Scale

- Inherits dark mode styling from CartItemRow
- Font sizes use relative units — fontScale applies automatically

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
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

