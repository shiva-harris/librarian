# PATINA-048: Personalized Item Row


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-048 |
| **Title** | Personalized item row with monogram details display |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — implemented in `CartItemRow.jsx` + `PersonalizationModal.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Personalized items display monogram/personalization details (text, design, thread color),
a per-unit surcharge, and added delivery time. An "Edit Design" link opens the
PersonalizationModal.

### Source Requirements
- REQ-ITEM-008: Personalized items: monogram details, surcharge, added delivery time

## Acceptance Criteria

- [x] Cart row shows personalization details box: text, design name, thread color swatch
- [x] Surcharge per item: `attributes.personalization.price` (from PersonalizationModal) or `attributes.monogramPrice` (legacy, default $17)
- [x] Surcharge included in line total: `lineTotal = (effectivePrice + personalizationPrice) * qty`
- [x] "Edit Design" link opens PersonalizationModal (`onEditPersonalization` callback)
- [x] 5 personalized item types: personalizedBlanket, personalizedBackpack, personalizedTowel, personalizedLuggage, personalizedGift
- [x] All personalized types: `personalizationRequired: true`, not BOPIS/STS eligible, parcel delivery

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry
- [PATINA-133](../personalization/PATINA-133-personalization-modal.md) — PersonalizationModal

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `detailsStyle` | string | `current` | Personalization and gift card detail boxes: Current (plain bordered) or Styled (brand-accented with logo font header and tinted background). |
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
| `MODAL-PERSONALIZATION` | Personalization / monogramming editor modal |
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

- PersonalizationModal is lazy-loaded
- Two personalization paths: new modal sets `attributes.personalization.price`; legacy monogram uses `attributes.monogramPrice` (default $17)
- Personalization details box styled with `detailsStyle` prop (plain or brand-accented)

## Dark Mode / Font Scale

- Personalization details box background: `#2e2a27` in dark mode, `#f5f5f5` in light
- Font sizes use relative units — fontScale applies automatically
