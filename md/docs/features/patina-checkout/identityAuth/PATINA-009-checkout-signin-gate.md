# PATINA-009: Checkout Sign-In Gate


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-009 |
| **Title** | Checkout sign-in gate (email lookup, sign-in, or continue as guest) |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

When a guest user proceeds to checkout, present a sign-in gate: email entry, account
lookup, then either sign-in form or continue-as-guest option. This is the primary
conversion point for guest-to-signed-in transitions.

### Source Requirements
- REQ-AUTH-003: Sign-in gate at checkout: email entry, account lookup, sign-in or continue as guest

## Acceptance Criteria

- [x] Gate appears between cart and checkout page for guest users
- [x] Email field with validation and "Continue" button
- [x] If account found: show password field + "Sign In" button
- [x] If no account: option to "Continue as Guest" or "Create Account"
- [x] "Forgot Password" link available from password step
- [x] Successful sign-in loads address book and saved payments
- [x] Guest continuation proceeds directly to checkout with inline forms
- [x] Social sign-in options (Google, Apple) available on the gate
- [x] Magic link / passwordless option available

## Dark Mode Considerations

- Gate modal adapts to dark mode via `DS.modal.*` tokens
- All form inputs and buttons follow dark mode styling
- Social sign-in buttons maintain platform branding

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) -- Email/password sign-in

## Design Notes

- Gate is a centered overlay/modal, not a full page
- Progressive disclosure: email first, then password or guest option
- Includes social sign-in divider ("OR") with Google and Apple buttons

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `magicLink` | boolean | `true` | Show the "Email me a sign-in link" passwordless option on sign-in screens. When off, only password and social sign-in are available. |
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
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |
| `address.bookHeading` | address |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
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

- Component: `CheckoutSignInGate.jsx` in `src/components/checkout/`
- Lazy-loaded via `lazyRetry()` in App.jsx
- Screens: emailEntry -> accountFound -> forgotPassword -> codeEntry -> newPassword | magicLink
- Sets `guestEmail` state in App.jsx when user continues as guest
- Sets `isSignedIn` + `signedInUser` when user signs in successfully
