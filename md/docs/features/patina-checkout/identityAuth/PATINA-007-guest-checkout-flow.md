# PATINA-007: Guest Checkout Flow


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-007 |
| **Title** | Guest checkout flow with inline forms |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Enable guest users to complete checkout without creating an account. Guest checkout uses
inline address and payment forms directly on the checkout page, rather than modal-based
selection from saved data.

### Source Requirements
- REQ-AUTH-001: Guest checkout with inline address and payment forms
- REQ-CHKOUT-005: Guest vs signed-in layout: inline forms for guest

## Acceptance Criteria

- [x] Guest users see inline address form (`InlineAddressForm.jsx`) on the checkout page
- [x] Guest users see inline payment form (`InlinePaymentForm.jsx`) on the checkout page
- [x] No sign-in required to complete an order
- [x] Guest orders generate a confirmation with order number
- [x] Guest users can optionally create an account on the confirmation page (PATINA-017)
- [x] Cart totals and checkout flow work identically for guest and signed-in users
- [x] `inlineForSignedIn` setting allows signed-in users to also use inline forms

## Dark Mode Considerations

- Inline form inputs adapt to dark mode via DS form tokens and DARK_MODE_CSS cascade
- Patina inline inputs use bottom-border underline style, which shifts to warm dark borders in dark mode
- Form labels and placeholder text adapt to warm gray tones

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) -- Checkout layout
- [PATINA-067](../shippingAddress/PATINA-067-inline-address-form.md) -- Inline address form
- [PATINA-073](../paymentMethod/PATINA-073-inline-payment-form.md) -- Inline payment form

## Design Notes

- Inline forms appear directly in the checkout page sections (not in modals)
- The layout is visually simpler for guests -- no "Change" buttons or saved data cards
- Guest address book is not available (no saved addresses)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `inlineForSignedIn` | boolean | `false` | Allow signed-in users to use inline address and payment forms instead of selecting from saved entries. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.addressBook.heading` | modal |
| `modal.addressBook.search` | modal |
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |
| `confirmation.printOrder` | confirmation |
| `confirmation.viewEmail` | confirmation |
| `confirmation.orderNumberLabel` | confirmation |
| `confirmation.emailReceiptLabel` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |
| `MODAL-ADDR-LIST` | Address book modal (100 addresses) |
| `MODAL-CHECKOUT-GATE` | Checkout sign-in gate: email entry |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Sign-in modal checks `DS.isDark` to apply warm dark palette to inputs (background #1e1b18, text #f5f0eb), buttons, and backgrounds.
- Login CTA uses `getDarkBrandColor()` for button color — maintains WCAG AA 4.5:1 contrast on dark surfaces.
- Text inputs get dark background via `.patina-dark input { background-color: #1e1b18; border-color: #3a3533; color: #f5f0eb }` CSS override.
- Error states use amber/orange (#d97706) which meets contrast requirements on both light and dark backgrounds.

## Mobile Notes

- Sign-in gate stacks vertically on mobile via `@container (max-width: 767px)` — social buttons and form fields go full-width.
- Sign-in modal renders full-screen on mobile with `slideInUp` animation from bottom; centered overlay on desktop.
- All form fields reflow to single column at 375px — no side-by-side inputs.
- Touch targets on sign-in buttons meet WCAG 2.5.5 minimum 44×44px.

## Technical Notes

- `guestEmail` state in App.jsx tracks whether user is in guest checkout (set by CheckoutSignInGate)
- `useInlineForms` computed as `!!guestEmail || (isSignedIn && settings.inlineForSignedIn)`
- `guestAddress` and `guestPayment` state objects store inline form data
- `isGuestOrder` flag set on order data for confirmation page to show account creation option
