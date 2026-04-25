# PATINA-043: eGift Card Item Row


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-043 |
| **Title** | eGift card item row with detail editor modal |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — implemented in `CartItemRow.jsx` + `GiftCardModal.jsx` |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

eGift cards are digital delivery items with editable To/From/Message/Date fields. They
have a $25 minimum and $500 maximum denomination. No protection plan available. The detail
editor opens in a modal.

### Source Requirements
- REQ-ITEM-002: eGift Card: digital delivery, editable details, no protection plan
- REQ-ITEM-004: eGift = $25 min, $500 max

## Acceptance Criteria

- [x] eGift card appears in Digital delivery group (`deliveryEligibility: []`, `sizeClass: 'digital'`)
- [x] Cart row shows To, From, Message, and Delivery Date when `giftCardDetails` attribute is set
- [x] "Edit" link opens GiftCardModal for detail editing (`onEditGiftCard` callback)
- [x] Amount: $25 minimum, $500 maximum (defined in `priceRange: [25, 500]`)
- [x] No protection plan checkbox (`skipProtection: true`, `warrantyEligible: false`)
- [x] No delivery status bar shown (`showDeliveryBar = !isGiftCard`)
- [x] `skipQuantity: true` — quantity controls hidden (eGift cards are always qty 1)
- [x] GiftCardSVG component renders branded card image

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry
- [PATINA-038](../cartDisplay/PATINA-038-cart-item-row.md) — Cart item row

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
| `MODAL-GIFT-CARD` | Gift card detail editor modal |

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

- Modal: `GiftCardModal.jsx` (lazy-loaded)
- `isGiftCard` detection: `item.itemTypeId === 'giftCard'`
- SVG card image rendered via `GiftCardSVG` component with `type="egift"`

## Dark Mode / Font Scale

- GiftCardSVG and card details inherit dark mode from CartItemRow's `isDark` styling
- Font sizes use relative units — fontScale applies automatically
