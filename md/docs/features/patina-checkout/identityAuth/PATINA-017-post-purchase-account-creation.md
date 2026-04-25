# PATINA-017: Post-Purchase Account Creation


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-017 |
| **Title** | Post-purchase account creation |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P2 |
| **Status** | Implemented (v0.9.99.38) |

## Description

After a guest completes an order, offer account creation on the confirmation page.
The guest's email is pre-filled; they only need to set a password. On success, the
section auto-collapses with a confirmation message.

### Source Requirements
- REQ-AUTH-012: Post-purchase account creation on the confirmation page

## Acceptance Criteria

- [x] Account creation section appears on confirmation page for guest orders (`isGuestOrder` flag)
- [x] Email pre-filled from checkout
- [x] Password field with requirements display
- [x] Success: section shows "Account created" confirmation (state transitions from `idle` -> `creating` -> `created`)
- [x] Section is part of the confirmation page layout (not a separate modal)

## Dark Mode Considerations

- Account creation form on confirmation page adapts to dark mode via CSS cascade
- Form inputs, buttons, and success messages use dark mode styling
- Password requirements text uses dark mode muted colors

## Dependencies

- [PATINA-108](../confirmationPage/PATINA-108-confirmation-layout.md) -- Confirmation page

## Design Notes

- Appears in columns 2-4 of the confirmation page layout (alongside order details)
- Print button and account creation section are visually balanced
- Should feel optional, not pushy

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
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
| `confirmation.printButton` | confirmation |
| `confirmation.emailPreviewButton` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |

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

- `accountState` state in `ConfirmationPage.jsx`: `'idle'` | `'creating'` | `'created'`
- `onCreateAccount` callback passed from App.jsx sets global `isSignedIn` state
- `handleCreateAccount` in ConfirmationPage triggers the simulated account creation flow
- Guest detection via `isGuestOrder` property on order data
