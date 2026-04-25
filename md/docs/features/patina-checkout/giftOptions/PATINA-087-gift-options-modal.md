# PATINA-087: Gift Options Modal


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-087 |
| **Title** | Gift options modal with per-item controls |
| **Epic / Theme** | Gift Options |
| **Priority** | P1 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Modal showing all gift-eligible items with per-item "This is a gift" checkbox, gift wrap
toggle ($9.50/item), shared gift message textarea, and email notification option.
Ineligible items noted separately with categorized reasons.

### Source Requirements
- REQ-GIFT-001 through REQ-GIFT-008

## Acceptance Criteria

- [x] Modal lists gift-eligible items with 60x60 product thumbnails
- [x] Per-item "This is a gift" checkbox (brand-colored when checked)
- [x] Per-item gift wrap toggle ($9.50 each) — only appears when item is gift-marked
- [x] Shared gift message textarea (250 character limit with live counter)
- [x] Email notification toggle with recipient email input and validation
- [x] Ineligible items listed separately with categorized reasons:
  - Gift cards, swatches, donations, White Glove/furniture delivery
- [x] Footer: count of gift-marked items + wrap total (e.g., "3 items marked as gifts · $28.50 gift wrap")
- [x] CANCEL and SAVE GIFT OPTIONS buttons
- [x] Focus trap and Escape key dismiss (WCAG 2.1)

## Dark Mode

- Modal container uses `DS.modal.container` which adapts to dark mode.
- Brand-colored checkboxes use `uiColor` (no dark-specific adaptation on checkbox fill).

## Font Scale

- All text uses `rem` — scales with `brand.fontScale`.

## Dependencies

- [PATINA-030](../cartOperations/PATINA-030-gift-indicator.md) — Gift indicator
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `carouselExpand` | boolean | `false` | Auto-widen flyout to 50vw on alternative item screens. |
| `modalDisplay` | string | `flyout` | Popup shows modals centered on screen. Flyout slides panels in from the side. |
| `showScreenIds` | boolean | `false` | Show screen ID debug badges on every screen for cross-referencing. |
| `giftOptionsDisplay` | string | `button` | How gift options appear on checkout: Button (inline outlined button) or Card (dedicated gifting card between delivery and payment). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |
| `splitScreen` | boolean | `false` | Side-by-side A/B comparison: Current Design on the left, your active styling mode on the right. Same cart, same brand — different experience. |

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

- Component: `GiftOptionsModal.jsx`
- Props: `cartItems`, `brand`, `onToggleGift`, `onClose`, `onSave`, `DS`
- Eligibility: `isGiftEligible()` = `!isItemSpecial() && !isItemWhiteGlove()`
- `GIFT_WRAP_PRICE = 9.50` (hardcoded constant)
- Gift wrap state local to modal, saved on confirm via `onSave({ giftMessage, sendEmail, emailAddress, giftWrap })`
- Screen ID: `MODAL-GIFT-ITEMS`
