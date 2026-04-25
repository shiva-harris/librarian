# PATINA-089: Gift Message Textarea


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-089 |
| **Title** | Gift message textarea with character limit |
| **Epic / Theme** | Gift Options |
| **Priority** | P1 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Shared gift message textarea with 250 character limit. Message applies to all
gift-marked items in the order.

### Source Requirements
- REQ-GIFT-004: Shared gift message textarea (250 chars, text only)

## Acceptance Criteria

- [x] Textarea with `maxLength="250"` character limit
- [x] Live character counter: `{giftMessage.length}/250` (right-aligned below textarea)
- [x] 3-row textarea with placeholder "Your message here..."
- [x] Message shared across all gift-marked items
- [x] Saved via `onSave({ giftMessage, ... })` callback
- [x] Label: "Gift Message" with helper text "Add a personal note — included with all gift items"

## Dark Mode

- Textarea uses `DS.input.base` which adapts to dark mode via DS layer.

## Font Scale

- Textarea and labels use `rem` — scale with `brand.fontScale`.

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
| `gift.checkboxLabel` | gift |
| `gift.messageLabel` | gift |
| `gift.messagePlaceholder` | gift |
| `gift.wrapLabel` | gift |
| `gift.wrapPrice` | gift |
| `gift.receiptLabel` | gift |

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

- `giftMessage` is local state in `GiftOptionsModal.jsx`
- Uses `DS.input.base` for textarea styling (adapts per DS mode)
- Counter: `text-[11px] text-gray-500` right-aligned
