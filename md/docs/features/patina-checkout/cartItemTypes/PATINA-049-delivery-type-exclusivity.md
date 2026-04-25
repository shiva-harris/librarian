# PATINA-049: Delivery Type Mutual Exclusivity


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-049 |
| **Title** | Delivery type mutual exclusivity enforcement |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — implemented in `eligibility.js` |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Enforce mutual exclusivity between delivery types and sale types. An item can only have
one delivery method (WG, Doorstep, BOPIS, or STS) and one sale type (onSale, clearance,
or outlet) at a time. White Glove Required items cannot be downgraded to doorstep.

### Source Requirements
- REQ-ITEM-011: Mutual exclusivity enforcement
- REQ-ITEM-009: White Glove Required items cannot be downgraded
- REQ-ITEM-010: White Glove Default items can optionally use doorstep

## Acceptance Criteria

- [x] Selecting one delivery type deselects others (`EXCLUSIVE_GROUPS.deliveryMethod: ['whiteGlove', 'doorstep', 'bopis', 'shipToStore']`)
- [x] Selecting one sale type deselects others (`EXCLUSIVE_GROUPS.saleType: ['onSale', 'clearance', 'outlet']`)
- [x] White Glove Required items (sofa, diningTable, bedFrame, dresser) locked to WG only (`deliveryEligibility: ['whiteglove']`)
- [x] White Glove Default items (accentChair, bookcase) can switch to doorstep (`deliveryEligibility: ['whiteglove', 'doorstep']`)
- [x] Promo eligibility: promoEligible and promoIneligible are mutually exclusive (`EXCLUSIVE_GROUPS.promoStatus`)
- [x] `getDisabledByExclusivity()` disables conflicting attributes in the UI

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry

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

- `EXCLUSIVE_GROUPS` in `eligibility.js` defines three mutually exclusive groups
- `getDisabledByExclusivity(activeAttributes)` returns a list of attributes that should be disabled based on current selections
- Default delivery computed by `getDefaultAttributes(itemTypeId, brandId)` — respects brand feature flags (e.g., brand must support whiteGlove)

## Dark Mode / Font Scale

- Logic-only module — no UI rendering. No dark mode or fontScale impact
