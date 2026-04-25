# PATINA-012: Forgot Password Flow


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-012 |
| **Title** | Forgot password flow (verification code + magic link) |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Implement the forgot password recovery flow with two options: verification code sent to
email, or magic link for passwordless re-entry. Available from both the sign-in modal
and the checkout sign-in gate.

### Source Requirements
- REQ-AUTH-006: Forgot password flow: verification code or magic link

## Acceptance Criteria

- [x] "Forgot Password?" link on sign-in form
- [x] Email entry for password reset
- [x] Option 1: Verification code sent to email, code entry form, new password creation
- [x] Option 2: Magic link sent for immediate sign-in
- [x] Password requirements displayed during reset
- [x] Success confirmation with transition back to signed-in state

## Dark Mode Considerations

- All forgot-password screens adapt to dark mode via modal tokens
- Form inputs, buttons, and validation messages follow dark mode styling

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) -- Email/password sign-in

## Design Notes

- Recovery flow is inline within the modal (not a separate page) to maintain checkout context
- Progressive disclosure: forgot password -> choose method -> verify -> success

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `magicLink` | boolean | `true` | Show the "Email me a sign-in link" passwordless option on sign-in screens. When off, only password and social sign-in are available. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |
| `signin.heading` | signin |
| `signin.guest` | signin |
| `signin.createAccount` | signin |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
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

- Screens in SignInModal: `forgotPassword` -> `codeEntry` -> `newPassword` (or `magicLink`)
- Screens in CheckoutSignInGate: `forgotPassword` -> `codeEntry` -> `newPassword` | `magicLink`
- All screens are simulated (no actual email/code sent)
