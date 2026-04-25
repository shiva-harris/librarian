# PATINA-088: Gift Wrap Pricing and Eligibility


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-088 |
| **Title** | Gift wrap pricing ($9.50/item) and eligibility enforcement |
| **Epic / Theme** | Gift Options |
| **Priority** | P1 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Gift wrap fee of $9.50 per item, applied only to eligible items. Eligibility determined
by item type — special items and White Glove items are excluded.

### Source Requirements
- REQ-GIFT-003: Gift wrap toggle per item ($9.50 each)
- REQ-GIFT-006: Ineligible items: gift cards, swatches, donations, WG furniture

## Acceptance Criteria

- [x] $9.50 per wrapped item (`GIFT_WRAP_PRICE = 9.50`)
- [x] Only gift-eligible items can be wrapped (must pass `isGiftEligible()`)
- [x] Wrap toggle only appears after "This is a gift" is checked
- [x] Unchecking gift auto-unchecks wrap
- [x] Ineligible item types:
  - `giftCard`, `physicalGiftCard` — gift cards
  - `freeSwatch` — swatches
  - `donation` — donations
  - White Glove delivery items (any delivery method)
- [x] Wrap total displayed in modal footer

## Dark Mode

- No direct dark mode impact (pricing is logic-only; UI inherits modal dark mode).

## Font Scale

- Price display uses `rem` — scales with `brand.fontScale`.

## Dependencies

- [PATINA-087](../giftOptions/PATINA-087-gift-options-modal.md) — Gift options modal

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `giftOptionsDisplay` | string | `button` | How gift options appear on checkout: Button (inline outlined button) or Card (dedicated gifting card between delivery and payment). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.gift.heading` | modal |
| `modal.gift.isGiftLabel` | modal |
| `modal.gift.wrapLabel` | modal |
| `modal.gift.messageLabel` | modal |
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `furniture.phoneLabel` | furniture |
| `furniture.phoneDescription` | furniture |
| `furniture.phonePlaceholder` | furniture |
| `furniture.phoneErrorTitle` | furniture |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-GIFT-ITEMS` | Gift options modal (message + wrap) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- GiftOptionsModal uses `isDark` flag for dark backgrounds on textarea and input fields.
- Gift wrapping option tiles adapt via `getDarkBrandColor()` for brand-colored selections in dark mode.
- Message preview background: `isDark ? '#2e2a27' : 'white'` to match card surface hierarchy.
- Greeting card image borders use `isDark` conditional: `#3a3533` (dark) vs `#e5e7eb` (light).

## Mobile Notes

- Gift options modal renders full-screen on mobile with `slideInUp`; centered overlay on desktop.
- Gift message textarea expands to fill viewport width on mobile.
- Gift wrapping options grid: single-column on mobile, 2-column on desktop.

## Technical Notes

- `GIFT_WRAP_PRICE = 9.50` constant in `GiftOptionsModal.jsx`
- `isItemSpecial()`: checks giftCard, physicalGiftCard, freeSwatch, donation
- `isItemWhiteGlove()`: checks deliveryType string, attributes.whiteGlove, deliveryGroupType
- `giftWrapTotal = giftWrapCount * GIFT_WRAP_PRICE`
