# Scarcity and Urgency Badges

> Source ticket: PATINA-035

## Description

Display scarcity, urgency, and social proof badges on cart item rows. Three independent
badge types -- low-stock warnings, Limited Time Offer labels, and social proof text --
are driven by per-item attributes set in the Cart Builder's `AttributePanel`. All three
can be active simultaneously on the same item.

Badges appear in the delivery status bar area at the bottom of each cart item row, below
the delivery window and above the BOPIS opt-in link. They use amber/warm color tones
(never green, per brand guidelines).

## Requirements

1. **REQ-SCARCITY-001** -- Low stock badge: driven by `item.attributes.lowStock`.
   Options: "Only a few left", "Only 2 left", "Last one!", "Selling fast".
   Renders in error styling (red text via `DS.text.error` or `text-red-600 font-medium`).

2. **REQ-SCARCITY-002** -- Limited Time Offer label: driven by
   `item.attributes.limitedTimeOffer`. Options: "Ends Today", "Ends Tomorrow",
   "Last 48 Hours", "This Weekend Only". Renders as a Tag icon + amber text label
   in the sale/discount label area. When a sale price exists, the LTO text replaces
   the generic "Sale" label.

3. **REQ-SCARCITY-003** -- Social proof text: driven by `item.attributes.socialProof`.
   Free-text field (e.g., "47 bought this week", "120 people viewing this"). Renders
   in muted text styling (`DS.text.muted` or `text-gray-500`). Always positioned last
   in the badge stack so policy/urgency warnings take visual priority.

4. **REQ-SCARCITY-004** -- All three badge types are independent. An item can have
   low stock, an LTO label, and social proof text simultaneously.

5. **REQ-SCARCITY-005** -- Badges are configured per item via the Cart Builder's
   `AttributePanel`. `lowStock` and `limitedTimeOffer` are select-type attributes
   with predefined value options. `socialProof` is a free-text field.

6. **REQ-SCARCITY-006** -- Badge rendering order in the delivery bar area:
   1. Made-to-order cancellation warning (if applicable)
   2. Low stock warning
   3. Final sale warning (if applicable)
   4. Holiday urgency prompt (if `holidayMode` enabled)
   5. Monogram personalization warning (if applicable)
   6. Social proof text (always last)

7. **REQ-SCARCITY-007** -- Color constraints: badges use amber and red tones. Green
   is never used (per WSI brand guidelines). Low stock uses red (`text-red-600`).
   Holiday urgency uses amber (`text-amber-700`). Social proof uses muted gray.

8. **REQ-SCARCITY-008** -- LTO label interacts with the price display: when
   `limitedTimeOffer` is set and the item has a sale price, the LTO text (e.g.,
   "Ends Today") appears as the discount label instead of the generic "Sale" text.
   When the item also has a `clearance` attribute, "Clearance" takes precedence
   over the LTO text.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `holidayMode` | boolean | `false` | Enables holiday urgency prompt in the badge stack |
| `darkMode` | boolean | `false` | Dark mode toggle (affects badge text colors) |

No dedicated toggle for scarcity badges -- they render whenever the item attributes
are present.

## Copy Keys

No patina-specific copy keys for badges. The badge text comes directly from the item's
attribute values (set in Cart Builder). The holiday urgency prompt is hardcoded:
"Order before 9 PM ET today for fastest processing" (hidden for Rejuvenation brand).

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Filled cart page (badges visible on item rows) |
| `MODAL-CART-BUILDER` | Cart Builder overlay (attribute panel for setting badges) |

## Dark Mode Notes

- Badge text colors adapt via `isDark` conditional in CartItemRow:
  - Low stock: uses `DS.text.error` token (adapts for dark backgrounds).
  - Social proof: uses `DS.text.muted` token (warm muted on dark, gray on light).
  - Holiday urgency: uses `DS.text.urgency` token.
- LTO label in the price area inherits the sale-price styling path, which adapts
  per dark mode.

## Mobile Notes

- Badges render in the same delivery bar area on mobile. Text wraps naturally.
- No special mobile treatment -- the badge stack is vertical (`space-y-2.5`)
  and fits within the full-width item row.
- Font size is `text-xs` (12px) which remains legible at mobile scale.

## Technical Notes

- **Component**: Badges are inline in `CartItemRow.jsx`, rendered in the delivery
  status bar section (after the delivery window, before BOPIS opt-in).
- **Attribute source**: `item.attributes.lowStock`, `item.attributes.limitedTimeOffer`,
  `item.attributes.socialProof`. Set via `AttributePanel.jsx` in the Cart Builder.
- **Attribute definitions**: In `src/utils/eligibility.js` -- `lowStock` and
  `limitedTimeOffer` are always-available attributes (not category-gated).
- **LTO in price area**: The `limitedTimeOffer` value is used as the discount label
  text in the price rendering section, replacing "Sale" when present. The fallback
  chain is: `item.attributes.limitedTimeOffer || (item.attributes.clearance ? 'Clearance' : 'Sale')`.
- **Holiday urgency**: Conditional on `holidayMode` setting AND `!DS.isCurrentDesign`
  (hidden in Today mode) AND `brand.id !== 'rejuvenation'` (RJ doesn't carry
  holiday merchandise).
- **Rendering order**: The JSX order in CartItemRow matches the visual priority --
  policy warnings first (made-to-order, low stock, final sale), urgency second
  (holiday), personalization third (monogram), social proof last.
