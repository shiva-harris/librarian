# PATINA-042: Item Type Registry


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-042 |
| **Title** | Item type registry with eligibility rules (40 types) |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — fully defined in `itemTypes.js` + `eligibility.js` |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Define 51 item types across 11 categories, each with delivery eligibility, gift wrap/monogram
eligibility, warranty eligibility, price range, and special flags. This registry drives all
downstream eligibility checks.

### Categories and Item Types

| Category | Items |
|----------|-------|
| Furniture (9) | sofa, diningTable, bedFrame, dresser, accentChair, bookcase, desk, deskChair, fileCabinet |
| Lighting (2) | lamp, chandelier |
| Decor (4) | rug, pillow, throwBlanket, vase |
| Tabletop (2) | dinnerwareSet, glasswareSet |
| Parcel/Small (3) | candle, pictureFrame, bathTowelSet |
| Kitchen (7) | cookwareSet, knifeSet, cuttingBoard, standMixer, blender, espressoMachine, foodProcessor |
| Hardware (1) | cabinetHardware |
| Outdoor (2) | outdoorGrill, planter |
| Food (1) | perishableFood |
| Personalized (5) | personalizedBlanket, personalizedBackpack, personalizedTowel, personalizedLuggage, personalizedGift |
| Special (4) | giftCard, physicalGiftCard, freeSwatch, donation |

### Source Requirements
- REQ-ITEM-001: Each item type defines delivery eligibility, gift/monogram eligibility, warranty, price range, and special flags
- REQ-ITEM-011: Mutual exclusivity enforcement

## Acceptance Criteria

- [x] 51 item types defined with all required attributes
- [x] Each type specifies: `sizeClass`, `deliveryEligibility`, `defaultDelivery`
- [x] Each type specifies: `giftWrapEligible`, `monogramEligible`, `bopisEligible`, `shipToStoreEligible`
- [x] Each type specifies: `warrantyEligible`, `priceRange`
- [x] Special flags: `cyodd`, `isDonation`, `isFree`, `skipQuantity`, `skipProtection`, `isPhysical`, `personalizationRequired`
- [x] Mutual exclusivity enforced via `EXCLUSIVE_GROUPS` in `eligibility.js`: delivery (WG|Doorstep|BOPIS|STS), sale type (onSale|clearance|outlet), promo status (promoEligible|promoIneligible)

## Dependencies

- None (foundational data)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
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

- Item type definitions in `src/data/itemTypes.js`
- Exports: `ITEM_TYPES`, `getItemType(id)`, `ITEM_TYPE_LIST`, `getTypesByCategory(cat)`, `CATEGORIES` (11 categories for ItemTypePicker grid)
- Eligibility helpers in `src/utils/eligibility.js`: `getEligibleAttributes()`, `getDefaultAttributes()`, `getDisabledByExclusivity()`
- 15 attribute types defined in `ATTRIBUTES` (onSale, clearance, outlet, finalSale, giftWrap, monogram, deliverySurcharge, specialShippingMessage, bopis, shipToStore, whiteGlove, doorstep, warrantyEligible, limitedTimeOffer, lowStock, promoEligible, promoIneligible)
- `WARRANTY_ELIGIBLE_TYPES` in CartItemRow dynamically built from `ITEM_TYPES` where `warrantyEligible: true`

## Dark Mode / Font Scale

- Data-only registry — no UI rendering. No dark mode or fontScale impact
