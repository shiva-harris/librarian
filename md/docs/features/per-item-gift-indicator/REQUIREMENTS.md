# Per-Item Gift Indicator — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

"This is a gift" checkbox on individual cart item rows. Marks eligible items as gifts so
gift options (wrapping, messaging) become available at checkout. Ineligible items (gift
cards, swatches, donations, White Glove delivery) never show the checkbox.

Consolidates PATINA-030.

## Requirements

1. **REQ-GI-001**: Gift indicator checkbox appears on every gift-eligible item in the
   cart, positioned below the action links row (Save for Later, Remove).
2. **REQ-GI-002**: Eligibility rule: `isGiftEligible = !isSpecialItem && !isWhiteGlove`.
   Special items: eGift card, physical gift card, free swatch, donation.
3. **REQ-GI-003**: Checking the checkbox sets `item.attributes.isGift = true` via the
   `onToggleGift` callback. State persists across cart/checkout navigation.
4. **REQ-GI-004**: Checkbox fill uses the active brand color when checked
   (`brandAccent` in light mode, `adaptedUiColor` in dark mode).
5. **REQ-GI-005**: Unchecked checkbox border: `border-gray-300` in light mode,
   `#7a726b` in dark mode.
6. **REQ-GI-006**: Ineligible items render no checkbox at all (hidden, not disabled).

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `giftOptionsDisplay` | string | `button` | Controls how gift options surface on checkout: `button` or `card`. |
| `darkMode` | boolean | `false` | Dark mode toggle. |

## Copy Keys

| Key | Section |
|-----|---------|
| `gift.checkboxLabel` | gift |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items |

## Dark Mode Notes

- Checkbox fill color uses `adaptedUiColor` (dark-mode-aware brand color) when checked.
- Unchecked border shifts from `border-gray-300` to `#7a726b` for visibility on dark
  surfaces.
- All font sizes use relative units, so `fontScale` applies automatically.

## Mobile Notes

- Checkbox and label render at full width within the cart item row on mobile.
- Touch target meets WCAG 2.5.5 minimum 44x44px.
- No layout changes between mobile and desktop for this element.

## Technical Notes

- Implemented inline in `src/components/cart-page/CartItemRow.jsx`.
- `isSpecialItem` covers: eGift card, physical gift card, free swatch, donation.
- `isWhiteGlove` checks: `deliveryType` string, `attributes.whiteGlove`,
  `deliveryGroupType`.
- The gift state is an attribute on the cart item object, not a separate data structure.
  This means it travels with the item through delivery grouping and checkout rendering.
