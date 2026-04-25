# PATINA-010: Social Sign-In (Google, Apple)


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-010 |
| **Title** | Social sign-in integration (Google, Apple) |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Add Google and Apple OAuth sign-in as alternatives to email/password authentication.
Social sign-in buttons appear on the sign-in gate, sign-in modal, and sign-in banner.

### Source Requirements
- REQ-AUTH-004: Social sign-in: Google and Apple OAuth

## Acceptance Criteria

- [x] "Sign in with Google" button with Google branding
- [x] "Sign in with Apple" button with Apple branding
- [x] Simulated OAuth flow transitions to signed-in state with full capabilities
- [x] Social buttons appear on sign-in gate (`CheckoutSignInGate.jsx`)
- [x] Social buttons appear on sign-in modal (`SignInModal.jsx`)
- [x] "OR" divider separates social buttons from email/password form

## Dark Mode Considerations

- Social sign-in buttons maintain their platform branding in dark mode (Google retains white bg, Apple retains black/white scheme)
- The "OR" divider text adapts to dark mode text colors

## Dependencies

- [PATINA-009](../identityAuth/PATINA-009-checkout-signin-gate.md) -- Checkout sign-in gate

## Design Notes

- Social buttons follow platform branding guidelines (Google brand colors, Apple black/white)
- Buttons appear below the email/password form with an "OR" divider
- This is a simulator -- actual OAuth flow is simulated (instant sign-in on click)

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

