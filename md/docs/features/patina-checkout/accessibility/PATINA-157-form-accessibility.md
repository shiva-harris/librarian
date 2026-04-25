# PATINA-157: Form Accessibility Audit


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-157 |
| **Title** | Form accessibility audit (labels, aria-invalid, aria-required) |
| **Epic / Theme** | Accessibility |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Partially Implemented

## Description

Audit and ensure all form fields have explicit `<label>`, `aria-invalid` on error,
`aria-describedby` for error messages, `aria-required` on required fields, and
`aria-expanded` on collapsible toggles.

### Source Requirements
- REQ-A11Y-012: Explicit labels with htmlFor/id
- REQ-A11Y-013: aria-expanded on accordions
- REQ-A11Y-014: aria-invalid + aria-describedby on errors
- REQ-A11Y-015: aria-required on required fields

## Acceptance Criteria

- [x] All form fields have explicit `<label>` with matching `htmlFor`/`id` — _implemented in checkout forms_
- [x] Required fields have `aria-required="true"` — _used in InlineAddressForm, InlinePaymentForm_
- [x] Error state fields have `aria-invalid="true"` and `aria-describedby` pointing to error text
- [x] Accordion toggles have `aria-expanded="true/false"` — _used in ControlPanel, CheckoutPage_
- [ ] No form relies solely on placeholder text for identification — _some forms use placeholder-only_

## Dependencies

- None (audit of existing forms)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `error.generic` | error |
| `error.serverCrash` | error |
| `error.serverCrashDesc` | error |
| `error.retryButton` | error |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-GIFT-ITEMS` | Gift options modal (message + wrap) |
| `MODAL-CHECKOUT-GATE` | Checkout sign-in gate: email entry |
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

- 34 total ARIA form attribute occurrences across 9 files
- `aria-invalid` + `aria-describedby` used in: GiftCardModal, CheckoutPage, InlinePaymentForm,
  InlineAddressForm, GiftOptionsModal
- `aria-required` used in: InlineAddressForm, InlinePaymentForm, GiftCardModal
- `aria-expanded` used in: ControlPanel (accordion sections), CheckoutSignInGate
- Some smaller forms (promo code input, ZIP input) rely on placeholder text
