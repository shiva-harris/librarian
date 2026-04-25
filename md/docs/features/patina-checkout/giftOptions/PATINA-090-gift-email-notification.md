# PATINA-090: Gift Email Notification


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-090 |
| **Title** | Gift email notification option |
| **Epic / Theme** | Gift Options |
| **Priority** | P2 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Option to send an email notification to the gift recipient. Includes email validation
and accessible error messaging.

### Source Requirements
- REQ-GIFT-005: Email notification option for gift recipient

## Acceptance Criteria

- [x] "Send Gift Notification Email" checkbox toggle (brand-colored)
- [x] Helper text: "Let the recipient know a gift is on the way"
- [x] Recipient email input appears when toggled on
- [x] Email validation: regex pattern `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`
- [x] Error states: "Please enter a valid email address" / "Email address is required"
- [x] Accessible: `aria-required`, `aria-invalid`, `aria-describedby` for error
- [x] Screen reader: `role="alert"` on error message
- [x] Email saved via `onSave({ sendEmail, emailAddress, ... })` callback

## Dark Mode

- Email input uses `DS.input.small` which inherits DS dark mode tokens.
- Checkbox uses `uiColor` fill (no dark-specific adaptation).

## Font Scale

- Email input and labels use `rem` — scale with `brand.fontScale`.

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
| `error.generic` | error |
| `error.serverCrash` | error |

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

- `sendEmail` and `emailAddress` are local state in `GiftOptionsModal.jsx`
- Validation runs on save, not on blur (prevents premature error display)
- Error clears on input change: `onChange` calls `setEmailError('')`
