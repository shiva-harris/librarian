# Requirements: Social Sign-In (Google, Apple)


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket** | PATINA-010 |
| **Status** | Implemented (v0.9.99.38) |
| **Components** | `CheckoutSignInGate.jsx`, `SignInModal.jsx` |
| **Epic** | Identity & Authentication |
| **Priority** | P1 |

---

## Overview

Social sign-in adds Google and Apple OAuth as alternative authentication methods alongside
traditional email/password on the checkout sign-in gate and sign-in modal. Customers can
choose "Continue with Google" or "Continue with Apple" to authenticate without entering
credentials manually.

In the app, this is a simulated flow: clicking a social button triggers a brief loading
animation (~1 second), then completes sign-in using the session persona's identity. No
actual OAuth redirect or token exchange occurs. The simulation demonstrates the UX pattern
and visual integration without requiring backend infrastructure.

---

## User Stories

### US-1: Social sign-in from checkout gate
**As a** customer checking out, **I want to** sign in with my Google or Apple account
**so that** I can authenticate quickly without remembering my store password.

### US-2: Social sign-in from sign-in modal
**As a** browsing customer, **I want to** sign in via social providers from the site
sign-in modal **so that** I can access my saved addresses and payment methods.

### US-3: Visual trust through platform branding
**As a** customer, **I want to** see the official Google and Apple logos on the sign-in
buttons **so that** I trust the authentication is handled by a familiar provider.

### US-4: Non-disruptive social option
**As a** customer who prefers email/password, **I want** social buttons to be clearly
separated from the email form **so that** I am not confused about which path to take.

---

## Acceptance Criteria

### AC-1: Button presence and placement
- Two social sign-in buttons appear on the initial gate/modal screen: "Continue with
  Google" and "Continue with Apple."
- Buttons are positioned below the email field and CONTINUE button, separated by a
  horizontal "OR" divider with centered text.
- Buttons are full-width within the gate/flyout panel.

### AC-2: Platform branding
- The Google button displays Google's four-color "G" logo (18px SVG) on the left with
  "Continue with Google" text on the right.
- The Apple button displays Apple's monochrome apple icon (18px SVG) on the left with
  "Continue with Apple" text on the right.
- Both buttons have a white/light background with a subtle border.
- Platform logos retain their standard branding regardless of the active WSI brand.

### AC-3: Simulated OAuth flow
- Clicking a social button initiates a simulated sign-in:
  1. The clicked button shows a spinning `Loader2` icon replacing the provider logo.
  2. Button text changes to "Signing in..." in a muted color.
  3. Both social buttons and the CONTINUE button become disabled during loading.
  4. After ~1 second, sign-in completes automatically.
- After completion, the gate/flyout closes and the user enters the signed-in checkout
  experience with saved addresses and payment methods.

### AC-4: Identity assignment
- Social sign-in uses the current session persona's identity.
- The signed-in email is a synthetic provider-specific address:
  `{firstname}.{lastname}@google.example.com` (Google) or
  `{firstname}.{lastname}@apple.example.com` (Apple).
- The persona's saved addresses, payment cards, and rewards tier carry over.

### AC-5: Mutual exclusion
- Only one authentication flow can be active at a time. While a social sign-in is loading,
  all other buttons (the other social button, CONTINUE, guest checkout) are disabled.
- While the email lookup is in progress, social buttons are disabled.

### AC-6: Social buttons are screen-specific
- Social buttons appear only on the initial gate screen (email entry).
- They do not appear on the password screen, forgot-password screen, magic link screen,
  or any subsequent screen in the sign-in flow.
- Navigating back to the initial screen restores social button visibility.

### AC-7: Close and cancel behavior
- Closing the gate/flyout during a social sign-in loading state cancels the sign-in.
  The user remains signed out on the cart page.
- Reopening the gate after cancellation shows a fresh initial screen with no stale state.

### AC-8: Styling mode support
- Social buttons render in Patina styling modes.
- Today uses a different inline form layout and does not display social buttons.

### AC-9: Dark mode adaptation
- In Patina dark mode, button borders and text adapt to dark surfaces.
- The Google logo retains its four-color branding on dark backgrounds.
- The Apple logo uses `currentColor` to adapt to the dark mode text color.
- The "OR" divider text and line use muted dark-mode colors with sufficient contrast.

### AC-10: Brand and fontScale compatibility
- Social buttons render identically across all 9 WSI brands. The gate header uses the
  brand's UI color, but social buttons maintain platform-standard styling.
- On fontScale brands (e.g., Mark and Graham at 1.22x), button text and layout scale
  proportionally without overflow or clipping.

---

## Integration Points

| Integration | Description |
|-------------|-------------|
| `CheckoutSignInGate.jsx` | Social buttons on the checkout sign-in gate (flyout and modal display modes) |
| `SignInModal.jsx` | Social buttons on the site-wide sign-in modal |
| `App.jsx` | `setIsSignedIn(true)` and persona state updates on social sign-in completion |
| Session persona | Social sign-in reads the current persona for name, email domain synthesis, and saved data |
| Control Panel | Styling Mode toggle determines whether social buttons appear (Patina only) |
| Dark mode | CSS injection layer adapts button styling for dark surfaces |

---

## Simulated vs Production Behavior

| Aspect | Patina (simulated) | Production (real) |
|--------|-------------------|-------------------|
| OAuth redirect | None -- instant success after ~1s animation | Browser redirects to provider's consent screen |
| Token exchange | None | Server exchanges auth code for access/refresh tokens |
| Account linking | Uses session persona identity | Links or creates account from provider profile data |
| Error handling | Always succeeds -- no failure states | Handles denied consent, network errors, account conflicts |
| Email source | Synthetic (`@google.example.com`) | Real email from provider profile |
| Session persistence | In-memory React state (lost on reload) | Server-side session with refresh tokens |
| Consent screen | None | Provider shows app permissions and data access |

---

## Dependencies

- **PATINA-009** (Checkout sign-in gate) -- the gate must exist before social buttons can be added
- Session persona system -- provides identity data for the simulated sign-in
- Lucide React `Loader2` icon -- used for the loading spinner animation
