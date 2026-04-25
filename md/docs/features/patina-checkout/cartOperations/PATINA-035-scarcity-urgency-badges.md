# PATINA-035: Scarcity/Urgency Badges


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-035 |
| **Title** | Scarcity/urgency badges (low stock, LTO, social proof) |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `CartItemRow.jsx` via item attributes |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Display scarcity and urgency badges on cart items: low-stock messages, "Limited Time Offer"
urgency labels, and social proof text. These are driven by item attributes set in the Cart
Builder's `AttributePanel`.

### Source Requirements
- REQ-CART-015: Scarcity badges: "Only X left" and "Selling fast"
- REQ-CART-016: Limited Time Offer urgency badge
- REQ-CART-017: Social proof text: "Over X people recently added this"

## Acceptance Criteria

- [x] Low stock messages from `attributes.lowStock` (options: "Only a few left", "Only 2 left", "Last one!", "Selling fast")
- [x] "Limited Time Offer" label from `attributes.limitedTimeOffer` (options: "Ends Today", "Ends Tomorrow", "Last 48 Hours", "This Weekend Only")
- [x] Social proof text: "47 bought this week" style messaging
- [x] Badges appear in the delivery status bar area of the cart item row
- [x] LTO label renders as a Tag icon + amber text label above the price or in sale label area
- [x] Badges use amber/warm colors, never green (per brand guidelines)
- [x] Attributes configurable per item via Cart Builder `AttributePanel`

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `cart.heading` | cart |
| `cart.emptyMessage` | cart |
| `cart.startShopping` | cart |
| `cart.trackOrder` | cart |
| `cart.continueShopping` | cart |
| `cart.trendingHeading` | cart |
| `cart.recentlyViewedHeading` | cart |
| `cart.shoppingCartHeading` | cart |
| `cart.savedForLaterHeading` | cart |
| `cart.moveToCart` | cart |
| `cart.removeItem` | cart |
| `cart.shareButton` | cart |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-CART-BUILDER` | Cart builder overlay (Quick Start + Custom mode) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CartPage passes `DS` and `isDark` to all child components (CartItemRow, DeliveryGroup, CartOrderSummary).
- Brand color adaptation happens inline: `isDark ? darkBrand?.ui : brand?.primaryColor` for buttons, icons, and borders.
- Dark mode flyouts use `DS.darkColors.surfaceBg` (#242120) background and `#3a3533` borders.
- Quantity stepper restyled in dark mode via `.patina-dark .qty-stepper` CSS rules (dark backgrounds, warm borders).

## Mobile Notes

- CartPage uses `useMobileLayout()` hook to detect mobile/tablet and conditionally adjust layout.
- Item list stacks vertically on mobile; order summary moves below items via `flex-col` and `order:` CSS.
- Flyout width is dynamic: `w-[90vw]` on mobile vs `w-[480px]` on desktop.
- `isMobileLayout` passed through prop chain to DeliveryGroup, CartItemRow, CartOrderSummary for JS-level layout decisions.

## Technical Notes

- Attribute definitions in `src/utils/eligibility.js`: `lowStock` and `limitedTimeOffer` are always-available attributes
- Both are select-type attributes with predefined value options
- `lowStock` and `limitedTimeOffer` are independent — both can be active on the same item

## Dark Mode / Font Scale

- Badge/label colors adapt via `isDark` conditional styling in CartItemRow
- Font sizes use relative units — fontScale applies automatically
