# Gift Options Modal — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

Full-screen modal for managing gift options across all eligible cart items. Surfaces
per-item "This is a gift" checkboxes, per-item gift wrap toggles ($9.50 each), a shared
gift message textarea (250 characters), and an optional email notification to the
recipient. Ineligible items (gift cards, swatches, donations, White Glove furniture) are
listed separately with categorized exclusion reasons.

Consolidates PATINA-087, PATINA-088, PATINA-089, and PATINA-090 into a single feature
document.

## Requirements

1. **REQ-GOM-001**: Modal lists all gift-eligible items with 60x60 product thumbnails,
   item name, and current price.
2. **REQ-GOM-002**: Each eligible item has a "This is a gift" checkbox. When checked, the
   checkbox fill uses the active brand color (`uiColor` / `adaptedUiColor` in dark mode).
3. **REQ-GOM-003**: Gift wrap toggle ($9.50/item) appears per item only after "This is a
   gift" is checked. Unchecking "This is a gift" auto-unchecks the wrap toggle.
4. **REQ-GOM-004**: Gift wrap price is a constant: `GIFT_WRAP_PRICE = 9.50`.
5. **REQ-GOM-005**: Shared gift message textarea with `maxLength="250"`, live character
   counter (`{length}/250`), 3 rows, placeholder "Your message here...". Message applies
   to all gift-marked items.
6. **REQ-GOM-006**: "Send Gift Notification Email" checkbox toggle with helper text "Let
   the recipient know a gift is on the way". When enabled, a recipient email input appears
   with validation (`/^[^\s@]+@[^\s@]+\.[^\s@]+$/`).
7. **REQ-GOM-007**: Email validation errors display inline: "Please enter a valid email
   address" / "Email address is required". Error uses `role="alert"`, `aria-required`,
   `aria-invalid`, and `aria-describedby` for screen readers.
8. **REQ-GOM-008**: Ineligible items listed in a separate section with categorized reasons:
   gift cards, swatches, donations, White Glove/furniture delivery.
9. **REQ-GOM-009**: Modal footer shows count of gift-marked items and wrap total (e.g.,
   "3 items marked as gifts . $28.50 gift wrap").
10. **REQ-GOM-010**: CANCEL and SAVE GIFT OPTIONS buttons in footer. Save triggers
    `onSave({ giftMessage, sendEmail, emailAddress, giftWrap })`.
11. **REQ-GOM-011**: Focus trap (`useFocusTrap`) and Escape key dismiss (WCAG 2.1).
12. **REQ-GOM-012**: Eligibility determined by `isGiftEligible()`:
    `!isItemSpecial() && !isItemWhiteGlove()`. Special items: `giftCard`,
    `physicalGiftCard`, `freeSwatch`, `donation`.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `giftOptionsDisplay` | string | `button` | How gift options appear on checkout: `button` (inline outlined) or `card` (dedicated gifting card). |
| `darkMode` | boolean | `false` | Dark mode toggle for Patina and Galleria. |
| `modalDisplay` | string | `flyout` | `popup` centers modals; `flyout` slides from the side. |

## Copy Keys

| Key | Section |
|-----|---------|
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

## Dark Mode Notes

- Modal container uses `DS.modal.container` which adapts automatically.
- Textarea and email input backgrounds: `isDark ? '#2e2a27' : 'white'`.
- Gift wrapping option tiles adapt via `getDarkBrandColor()` for brand-colored selections.
- Greeting card image borders: `isDark ? '#3a3533' : '#e5e7eb'`.

## Mobile Notes

- Renders full-screen on mobile with `slideInUp` animation; centered overlay on desktop.
- Gift message textarea expands to full viewport width.
- Gift wrapping options grid: single-column on mobile, 2-column on desktop.

## Technical Notes

- Component: `src/components/checkout/GiftOptionsModal.jsx` (lazy-loaded).
- Props: `cartItems`, `brand`, `onToggleGift`, `onClose`, `onSave`, `DS`.
- `giftMessage`, `sendEmail`, `emailAddress` are local state, saved on confirm.
- Email validation runs on save (not on blur) to prevent premature error display.
  Error clears on input change via `setEmailError('')`.
- `isItemSpecial()` checks: giftCard, physicalGiftCard, freeSwatch, donation.
- `isItemWhiteGlove()` checks: deliveryType string, `attributes.whiteGlove`,
  `deliveryGroupType`.
