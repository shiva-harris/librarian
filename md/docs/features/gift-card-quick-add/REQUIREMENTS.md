# Quick Add Gift Card — Requirements


> Created: 2026-03-25 | Last updated: 2026-03-29 | v1.0.7.5

## Overview

A cart page module that lets users add a gift card to their cart in one click.
Modeled after the donation widget: a bordered panel with preset denominations,
a type toggle, and configurable placement. After adding, users edit card details
(recipient, message, delivery date) via the existing GiftCardModal.

## User Story

As a shopper on the cart page, I want to quickly add a gift card to my order
without navigating to the Cart Builder, so I can include a gift card as an
impulse add-on during checkout.

## Requirements

### GIFTCARD-001: Widget Toggle
- New setting `giftCardWidget` (boolean, default `false`)
- When enabled, renders the Quick Add Gift Card module on the cart page
- When disabled, no gift card module is visible

### GIFTCARD-002: Placement Setting
- New setting `giftCardPlacement` (`'center'` | `'sidebar'`, default `'center'`)
- **Center**: renders in the main cart content area, below delivery groups
  (same position as `donationPlacement: 'center'`)
- **Sidebar**: renders in the order summary sidebar, below the promo code section
  (same position as `donationPlacement: 'sidebar'`)

### GIFTCARD-003: Card Type Toggle
- Two options: **Gift Card** (physical) and **eGift Card** (digital)
- Displayed as a segmented tab control within the widget
- Default selection: Gift Card (physical)
- Selection is transient UI state (resets on page reload)

### GIFTCARD-004: Denomination Presets
- Four preset buttons: **$25**, **$50**, **$100**, **$200**
- Clicking a denomination immediately adds the card to the cart
- No custom amount input in the widget — custom amounts available through
  Cart Builder or by editing the card after adding

### GIFTCARD-005: Cart Item Creation
- Each click creates a **new** cart item (additive, not one-at-a-time)
- Multiple gift cards can be added to the same cart
- Item shape matches existing gift card format:
  - `itemTypeId`: `'physicalGiftCard'` or `'giftCard'`
  - `productName`: `'{BrandName} Gift Card'` or `'{BrandName} eGift Card'`
  - `basePrice`: selected denomination
  - `attributes.giftCardDetails`: empty object (user edits via GiftCardModal)

### GIFTCARD-006: Post-Add Editing
- After adding, the gift card appears in the cart as a standard `CartItemRow`
- The "Edit" link on the cart item opens the existing `GiftCardModal`
- Physical cards: edit To, From, printed message
- eGift cards: edit To, From, recipient email, gift message, delivery date

### GIFTCARD-007: Brand Awareness
- Widget displays a `GiftCardSVG` preview matching the current brand
- Product name includes the current brand name
- Brand color used for active tab highlight and button hover states

### GIFTCARD-008: Visual Design
- Center placement: horizontal layout with card preview left, controls right
- Sidebar placement: compact vertical layout, no card preview
- Both placements: bordered module consistent with donation widget styling
- Follows DS token system for borders, backgrounds, typography

### GIFTCARD-009: Dark Mode Support
- Adapts to `DS.isDark` for text colors, borders, backgrounds
- Works in Patina dark mode and all always-dark Atelier patinas

### GIFTCARD-010: Atelier Copy Support
- All user-facing text goes through `getPatinaCopy()` with fallbacks
- 5 copy keys: `giftCard.heading`, `giftCard.description`,
  `giftCard.physical`, `giftCard.egift`, `giftCard.addedConfirm`
- Each Atelier patina gets tone-matched values

### GIFTCARD-011: Mobile Responsiveness
- At 375px viewport, widget stacks vertically
- Denomination buttons wrap to 2×2 grid if needed
- No horizontal overflow

### GIFTCARD-012: Control Panel Integration
- Toggle (`SwitchRow`) in Gifting section (Gift Options sub-group)
- Placement selector (`ToggleRow`, center/sidebar) visible only when widget is on
- Follows existing donation widget control placement

### GIFTCARD-013: Screen ID
- Registered as `CART-GIFT-CARD-WIDGET` in `screenIds.js`
- Setup function enables the toggle

## Out of Scope

- Custom denomination input (use Cart Builder for custom amounts)
- Checkout placement (unlike donation, adding gift cards during checkout is unusual)
- Quantity selector in widget (each click = 1 card; add more by clicking again)
- Gift card balance checking (this is a simulator)

## Dependencies

- `GiftCardSVG` — `src/utils/productSvg.jsx`
- `GiftCardModal` — `src/components/checkout/GiftCardModal.jsx`
- `getPatinaCopy` — `src/data/patinaCopy.js`
- `useCart.addItem` — `src/hooks/useCart.js`
- Donation widget pattern — `CartPage.jsx`, `CartOrderSummary.jsx`

---

## Related Documentation

| Doc | Covers |
|-----|--------|
| [Gifting Experience — Requirements](../gifting-experience/REQUIREMENTS.md) | End-to-end gift flow: mark items, wrap, message, order summary, confirmation |
| [Gifting Experience — UAT](../gifting-experience/UAT.md) | 80 test cases for the gift options flow |
| [Gift Giver Experience — Requirements](../gift-giver-experience/REQUIREMENTS.md) | Occasion-aware registry shopping with persona banners |
| [Promo & Gift Card Redesign](../promo-gift-card-redesign/REQUIREMENTS.md) | Gift card / reward cert payment in checkout (separate from adding GC products) |
