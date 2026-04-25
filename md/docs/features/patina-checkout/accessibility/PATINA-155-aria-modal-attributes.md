# PATINA-155: ARIA Modal Attributes


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-155 |
| **Title** | ARIA modal attributes on all dialogs/flyouts |
| **Epic / Theme** | Accessibility |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

All modals and flyouts must have correct ARIA attributes: `role="dialog"`,
`aria-modal="true"`, descriptive `aria-label`. All icon-only buttons must have `aria-label`.

### Source Requirements
- REQ-A11Y-004: Modal ARIA attributes
- REQ-A11Y-005: aria-label on icon-only buttons

## Acceptance Criteria

- [x] All modals: `role="dialog"`, `aria-modal="true"` (61 total occurrences across 23 files)
- [x] Descriptive `aria-label` on each modal (e.g., "Address book", "Gift options")
- [x] All icon-only buttons have `aria-label` (close, cart, account, quantity +/-)
- [x] Flyout has `role="dialog"` with appropriate `aria-label` (FlyoutContainer.jsx)
- [x] Modal backdrop prevents background element interaction

## Dependencies

- [PATINA-153](../accessibility/PATINA-153-focus-trap-hook.md) — Focus trap hook

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `giftOptionsDisplay` | string | `button` | How gift options appear on checkout: Button (inline outlined button) or Card (dedicated gifting card between delivery and payment). |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.gift.heading` | modal |
| `modal.gift.isGiftLabel` | modal |
| `modal.gift.wrapLabel` | modal |
| `modal.gift.messageLabel` | modal |
| `modal.addressBook.heading` | modal |
| `modal.addressBook.search` | modal |
| `chrome.search` | chrome |
| `chrome.account` | chrome |
| `chrome.signedInAs` | chrome |
| `chrome.signOut` | chrome |
| `chrome.cart` | chrome |
| `chrome.favorites` | chrome |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-ADDR-LIST` | Address book modal (100 addresses) |
| `MODAL-PAY-DEFAULT` | Payment method selection modal |
| `MODAL-GIFT-ITEMS` | Gift options modal (message + wrap) |
| `MODAL-CHECKOUT-GATE` | Checkout sign-in gate: email entry |
| `MODAL-PERSONALIZATION` | Personalization / monogramming editor modal |
| `MODAL-GIFT-CARD` | Gift card detail editor modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Focus indicators use `outline: 2px solid #2563eb` (blue) which maintains visibility on both light and dark backgrounds.
- `.patina-dark .ring-gray-900` remaps ring color to warm off-white (#f5f0eb) for focus states on dark surfaces.
- All text contrast ratios maintained in dark mode — `getDarkBrandColor()` ensures CTA text meets WCAG AA 4.5:1 minimum.
- WCAG dark mode palette verified: primary #f5f0eb (13.2:1), secondary #d4ccc4 (8.5:1), muted #b8a99a (5.5:1) on #1a1714.

## Mobile Notes

- Skip link renders at `position: fixed top-0 left-0` on focus (WCAG 2.4.1), visible at both mobile and desktop widths.
- Focus indicators (2px solid blue) visible on all interactive elements at 375px and desktop.
- `@media (prefers-reduced-motion: reduce)` disables all animations system-wide.
- Touch targets meet WCAG 2.5.5 minimum 44×44px on mobile (buttons, checkboxes, radio inputs).

## Technical Notes

- ARIA attributes verified across: GiftCardModal, AddressBookModal, PersonalizationModal,
  GiftOptionsModal, LegalModal, PaymentMethodModal, CheckoutSignInGate, FlyoutContainer,
  EmailPreviewModal, Masthead, CartItemRow, and others
- Icon-only buttons (close X, cart icon, account icon, quantity +/-) all have `aria-label`
