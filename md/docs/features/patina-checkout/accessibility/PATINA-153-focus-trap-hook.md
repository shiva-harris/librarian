# PATINA-153: Focus Trap Hook


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-153 |
| **Title** | Focus trap hook (reusable) |
| **Epic / Theme** | Accessibility |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Reusable focus trap hook for modals and flyouts. Tab/Shift+Tab cycles within the
trap. Focus restores to trigger element on close. Escape key closes the container.

### Source Requirements
- REQ-A11Y-002: Focus trap in all modals and flyouts
- REQ-A11Y-003: Escape key closes modals and flyouts

## Acceptance Criteria

- [x] Tab cycles through focusable elements within the trap
- [x] Shift+Tab cycles backwards
- [x] Focus does not escape the trap
- [x] Focus moves to first focusable element on open
- [x] Focus restores to trigger element on close
- [x] Escape key triggers close callback
- [x] Hook is reusable across all modals and flyouts

## Dependencies

- None (foundational utility)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `personalization.heading` | personalization |
| `personalization.editButton` | personalization |
| `personalization.applyButton` | personalization |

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

- Hook: `src/hooks/useFocusTrap.js`
- FOCUSABLE selector: `a[href], button:not(:disabled), textarea, input, select, [tabindex]:not([tabindex="-1"])`
- Saves `document.activeElement` on mount, restores on unmount
- Used in 7 components: AddressBookModal, GiftCardModal, GiftOptionsModal,
  PaymentMethodModal, CheckoutSignInGate, FlyoutContainer, PersonalizationModal, LegalModal
