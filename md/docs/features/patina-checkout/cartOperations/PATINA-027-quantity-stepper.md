# PATINA-027: Quantity Stepper with Limits


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-027 |
| **Title** | Quantity stepper with limits (1-10) and real-time total update |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `CartItemRow.jsx` |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Per-item quantity stepper with increment/decrement buttons. Min 1, max **10** per SKU.
Buttons disable at limits. Total updates in real time on every change.

### Source Requirements
- REQ-CART-003: Quantity stepper: min 1, max 10 per SKU, disabled at limits

## Acceptance Criteria

- [x] Stepper shows current quantity with +/- buttons (Minus/Plus Lucide icons)
- [x] Minus button disabled at quantity 1
- [x] Plus button disabled at quantity 10
- [x] Quantity changes trigger immediate total recalculation
- [ ] Direct numeric input allowed with validation — **not implemented** (buttons only)
- [x] Free swatches: no stepper shown (static "Quantity: X" text instead)
- [x] Gift cards: stepper shown (users buy multiples at different denominations)
- [x] Donations: stepper shown

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Design Notes

- Stepper renders as a bordered inline-flex row: `[- ] qty [+]`
- `aria-label` on increment/decrement buttons for screen readers
- Quantity clamped in `useCart.js` reducer: `Math.max(1, Math.min(10, qty))`

## Dark Mode / Font Scale

- Stepper border adapts in dark mode via `isDark` conditional styling (`#7a726b` border in dark, `border-gray-300` in light)
- Font sizes use relative units — fontScale on `<html>` root applies automatically

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `giftCard.heading` | giftCard |
| `giftCard.description` | giftCard |
| `giftCard.physical` | giftCard |
| `giftCard.egift` | giftCard |
| `giftCard.addedConfirm` | giftCard |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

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

