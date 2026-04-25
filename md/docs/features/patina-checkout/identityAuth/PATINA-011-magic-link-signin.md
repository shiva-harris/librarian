# PATINA-011: Magic Link / Passwordless Sign-In


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-011 |
| **Title** | Magic link / passwordless sign-in |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Offer a passwordless sign-in option via magic link sent to the customer's email address.
This provides a faster, more secure alternative to traditional password entry.

### Source Requirements
- REQ-AUTH-005: Magic link (passwordless) sign-in as alternative to password entry

## Acceptance Criteria

- [x] "Email me a sign-in link" option on the sign-in form
- [x] Simulated magic link sends confirmation screen: "Check Your Email"
- [x] Magic link screen available from both SignInModal and CheckoutSignInGate
- [x] Fallback to password entry always available

## Dark Mode Considerations

- Magic link confirmation screen adapts to dark mode via modal tokens
- Email icon and confirmation text use dark mode text colors

## Dependencies

- [PATINA-009](../identityAuth/PATINA-009-checkout-signin-gate.md) -- Checkout sign-in gate

## Design Notes

- Magic link option appears as a secondary action in the forgot-password flow
- Success state shows a "Check Your Email" screen with the sent-to address
- This is a simulator -- no actual email is sent

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `carouselExpand` | boolean | `false` | Auto-widen flyout to 50vw on alternative item screens. |
| `modalDisplay` | string | `flyout` | Popup shows modals centered on screen. Flyout slides panels in from the side. |
| `showScreenIds` | boolean | `false` | Show screen ID debug badges on every screen for cross-referencing. |
| `magicLink` | boolean | `true` | Show the "Email me a sign-in link" passwordless option on sign-in screens. When off, only password and social sign-in are available. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |
| `splitScreen` | boolean | `false` | Side-by-side A/B comparison: Current Design on the left, your active styling mode on the right. Same cart, same brand — different experience. |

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
| `MODAL-CHECKOUT-GATE-MAGIC` | Checkout sign-in gate: magic link confirmation |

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

- `magicLink` screen state in both `SignInModal.jsx` and `CheckoutSignInGate.jsx`
- Screen ID badges: `MODAL-SIGNIN-MAGIC` and `MODAL-CHECKOUT-GATE-MAGIC`
