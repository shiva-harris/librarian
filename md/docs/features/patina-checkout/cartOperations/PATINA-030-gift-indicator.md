# PATINA-030: Gift Indicator Checkbox


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-030 |
| **Title** | Gift indicator checkbox per item |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `CartItemRow.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

"This is a gift" checkbox on eligible cart items. Not available on special items
(gift cards, swatches, donations) or White Glove delivery items. When checked,
gift options become available at checkout.

### Source Requirements
- REQ-CART-008: "This is a gift" checkbox on eligible items

## Acceptance Criteria

- [x] Checkbox appears on gift-eligible items in cart (below action links)
- [x] Ineligible items (`isSpecialItem || isWhiteGlove`) have no checkbox
- [x] Checking toggles `item.attributes.isGift` via `onToggleGift` callback
- [x] Brand-colored checkbox when checked (uses `brandAccent` / `adaptedUiColor` in dark mode)
- [x] State persists when navigating between cart and checkout (attribute stored on item)

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management
- [PATINA-002](../brandArchitecture/PATINA-002-brand-feature-flags.md) — Brand feature flags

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

- Eligibility: `isGiftEligible = !isSpecialItem && !isWhiteGlove`
- `isSpecialItem` covers: eGift card, physical gift card, free swatch, donation

## Dark Mode / Font Scale

- Checkbox fill color uses `adaptedUiColor` (dark-mode-aware brand color) when checked
- Unchecked checkbox border: `#7a726b` in dark mode, `border-gray-300` in light mode
- Font sizes use relative units — fontScale applies automatically
