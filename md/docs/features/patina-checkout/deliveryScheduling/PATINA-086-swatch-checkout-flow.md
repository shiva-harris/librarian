# PATINA-086: Free Swatch Checkout Flow


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-086 |
| **Title** | Free swatch checkout flow (no payment, $0 order) |
| **Epic / Theme** | Delivery Display & Scheduling |
| **Priority** | P1 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Separate checkout flow for swatch-only orders: no payment section, $0 total, shortened
processing animation, and "REQUEST FREE SWATCHES" CTA text.

### Source Requirements
- REQ-DELIV-010: Free swatch checkout

## Acceptance Criteria

- [x] `swatchCheckoutMode` prop triggers special checkout flow
- [x] Only swatch items shown (filtered from `allItems`)
- [x] Payment section hidden (`display: none`)
- [x] CTA text: "REQUEST FREE SWATCHES" (not "PLACE YOUR ORDER")
- [x] Shortened processing animation (600ms vs 1500ms)
- [x] No card validation or decline simulation
- [x] Gift options, promo code sections hidden in swatch mode
- [x] Mixed cart (swatches + products): normal checkout, swatches appear as $0 items

## Dark Mode

- Swatch checkout inherits the same dark mode styling as regular checkout.

## Font Scale

- CTA button and section text use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-045](../cartItemTypes/PATINA-045-free-swatch-item.md) — Free swatch item
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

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
| `gift.checkboxLabel` | gift |
| `gift.messageLabel` | gift |
| `gift.messagePlaceholder` | gift |
| `gift.wrapLabel` | gift |
| `gift.wrapPrice` | gift |
| `gift.receiptLabel` | gift |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `MODAL-GIFT-ITEMS` | Gift options modal (message + wrap) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- DeliveryDatePicker uses `isDark` flag: dark backgrounds for selected dates, warm borders for focus states.
- Delivery window urgency text uses `isDark` conditional: `text-amber-400` (dark) vs `text-amber-600` (light).
- Calendar modal uses `DS.modal.*` tokens which adapt via `.patina-dark` CSS overrides for backgrounds, borders, text.

## Mobile Notes

- Date picker calendar renders full-width modal on mobile; inline picker or popover on desktop.
- Calendar grid cells reduce from 56px to 44px on mobile to fit within 375px viewport.
- Delivery window text stacks vertically on mobile instead of horizontal on desktop.

## Technical Notes

- `swatchCheckoutMode` prop on CheckoutPage (set by App.jsx based on cart contents)
- Item filtering: `allItems.filter(i => i.itemTypeId === 'freeSwatch' || i.deliveryGroupType === 'freeSwatch')`
- Fast path in `handlePlaceOrderWithValidation()`: skips card auth, uses 600ms delay
- Multiple sections gated with `!swatchCheckoutMode` or `style={{ display: 'none' }}`
