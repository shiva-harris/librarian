# PATINA-046: Donation Item


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-046 |
| **Title** | Donation item with custom amount |
| **Epic / Theme** | Cart Item Types & Special Items |
| **Status** | **Done** — implemented in `CartItemRow.jsx` + `CartOrderSummary.jsx` |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Donations have a custom dollar amount, are not taxed, receive no discounts, and are
tracked separately from the product subtotal in the order summary.

### Source Requirements
- REQ-ITEM-006: Donations: custom amount, no tax, no discounts, tracked separately

## Acceptance Criteria

- [x] Donation amounts selectable from charity-specific preset amounts (not free-text input)
- [x] Donation excluded from product subtotal calculation (`productItems = items.filter(i => i.itemTypeId !== 'donation')`)
- [x] Shown as separate "Charitable Donation" line in `CartOrderSummary`
- [x] Brand-specific charity partner displayed (from `src/data/charities.js`)
- [x] `CharityLogoSVG` renders the charity logo in the cart row
- [x] Digital delivery (`isPhysical: false`, `sizeClass: 'digital'`)
- [x] `skipProtection: true`, `isDonation: true`
- [x] `donationPlacement` setting controls where donation widget appears: `'center'`, `'sidebar'`, or `'checkout'`

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `donationWidget` | boolean | `false` | Charity donation banner with brand-specific charities and selectable donation amounts. |
| `donationPlacement` | string | `center` | Where the donation widget appears: Center (main cart body), Sidebar (below order summary), or In Checkout (round-up nudge). |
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

See docs/reference/SCREEN-IDS.md for navigation.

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

- Charity data in `src/data/charities.js` (brand-specific charities with `amounts` array, `tagline`, `shortName`)
- Donation widget in CartOrderSummary sidebar: shows charity info with selectable amounts + "Change or remove" link
- `onAddDonation(amt)` and `onRemoveDonation()` callbacks

## Dark Mode / Font Scale

- Donation widget sidebar adapts: `DS.darkColors.surfaceBg` in dark mode, brand-tinted background in light
- Donation amount buttons: dark mode border `#3a3533`, light mode `#d1d5db`
- Font sizes use relative units — fontScale applies automatically
