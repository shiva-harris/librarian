# Requirements: Passkey Authentication (WebAuthn)


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket** | TBD |
| **Status** | Not yet implemented -- planned |
| **Components** | `CheckoutSignInGate.jsx`, `SignInModal.jsx` |
| **Epic** | Identity & Authentication |
| **Priority** | P2 |

---

## Overview

Passkey authentication allows customers to sign in using device biometrics (Face ID,
Touch ID, Windows Hello) or hardware security keys instead of passwords. Built on the
WebAuthn/FIDO2 standard, passkeys are phishing-resistant, eliminate password fatigue,
and are increasingly expected on premium e-commerce sites.

For the app, the implementation is a simulation: a "Sign in with Passkey" button triggers
a fake biometric verification animation, then completes sign-in using a random session
persona. No actual WebAuthn API calls are made. The simulation demonstrates the UX
pattern -- button placement, biometric prompt, success transition -- so stakeholders can
evaluate the experience alongside existing email/password and social sign-in flows.

---

## User Stories

### US-1: Passkey sign-in from checkout gate
**As a** returning customer, **I want to** sign in with my fingerprint or face
**so that** I can check out in seconds without typing a password.

### US-2: Passkey sign-in from sign-in modal
**As a** browsing customer, **I want to** authenticate via passkey from the site sign-in
modal **so that** I can access my account instantly.

### US-3: Biometric prompt familiarity
**As a** customer, **I want to** see a recognizable biometric prompt (fingerprint/face
scan animation) **so that** I understand the system is verifying my identity securely.

### US-4: Passkey as primary option
**As a** returning customer who has registered a passkey, **I want** the passkey option to
be prominent **so that** I can use my fastest sign-in method without scrolling past other
options.

---

## Acceptance Criteria

### AC-1: Button presence and placement
- A "Sign in with Passkey" button appears on the initial gate/modal screen alongside
  email/password and social sign-in options.
- The button uses a passkey/fingerprint icon (Lucide `Fingerprint` or `KeyRound`) on the
  left with "Sign in with Passkey" text on the right.
- Placement: below the social sign-in buttons, separated by spacing or a subtle divider.
  The visual hierarchy is: email/password (primary) > social (secondary) > passkey
  (tertiary), though passkey may be promoted to primary in future iterations.

### AC-2: Simulated biometric prompt
- Clicking the passkey button triggers a simulated biometric verification overlay:
  1. A centered modal or inline panel appears with a fingerprint icon (or Face ID icon
     on appropriate contexts).
  2. The icon animates: a scanning/pulsing effect suggesting biometric capture in progress.
  3. Text reads "Verifying your identity..." during the animation.
  4. After ~1.5-2 seconds, the animation transitions to a success state (checkmark).
  5. The overlay dismisses and sign-in completes.
- The animation should feel native and secure -- not cartoonish. Reference Apple's Face ID
  and Google's fingerprint prompt styling for tone.

### AC-3: Identity assignment
- On successful passkey verification, the user is signed in as a randomly selected persona
  from the persona pool (simulating that the device recognized a registered user).
- The signed-in persona's full profile loads: saved addresses, payment cards, rewards tier.

### AC-4: Mutual exclusion with other auth flows
- While the passkey verification animation is active, all other authentication options
  (email CONTINUE, social buttons, guest checkout) are disabled.
- While any other auth flow is in progress, the passkey button is disabled.

### AC-5: Cancel and dismiss
- The biometric prompt overlay includes a "Cancel" link or the user can close the
  gate/flyout to abort verification.
- Cancelling returns to the initial gate screen with no stale state.

### AC-6: Styling mode support
- The passkey button renders in Patina styling modes.
- Today uses a different layout and does not display the passkey button.
- 
- In Patina mode, sharp edges and warm neutrals.

### AC-7: Dark mode adaptation
- The biometric prompt overlay adapts to the Patina dark palette.
- The fingerprint/key icon uses appropriate contrast colors on dark surfaces.

### AC-8: Control Panel toggle
- A new setting `passkeyAuth` (default: `true`) enables or disables the passkey button.
- When disabled, the passkey option is hidden from the gate and modal.

### AC-9: Screen ID badge
- The biometric verification overlay displays a screen ID badge (when enabled):
  `MODAL-PASSKEY-VERIFY` or `GATE-PASSKEY-VERIFY`.

---

## Simulation vs Production Behavior

| Aspect | Patina (simulated) | Production (real) |
|--------|-------------------|-------------------|
| WebAuthn API | Not called | `navigator.credentials.get()` with platform authenticator |
| Biometric capture | Fake animation (~1.5-2s) | OS-level biometric prompt (Touch ID, Face ID, Windows Hello) |
| Credential verification | None -- always succeeds | Server validates signed challenge against registered public key |
| User identification | Random persona from pool | Credential maps to specific registered account |
| Registration flow | Not implemented | Separate flow to register a new passkey for the account |
| Error handling | Always succeeds | Handles: user cancelled, no passkey registered, authenticator timeout, hardware not supported |
| Browser support check | Not performed | Feature-detect `PublicKeyCredential` before showing button |
| Cross-device passkeys | Not applicable | Hybrid transport for phone-as-authenticator (QR code flow) |
| Fallback | No fallback needed | Graceful degradation to email/password if passkey fails |

---

## Dependencies

- **PATINA-009** (Checkout sign-in gate) -- the gate must exist for passkey button placement
- **PATINA-010** (Social sign-in) -- passkey button sits alongside social buttons; mutual
  exclusion logic must account for all three auth methods
- Session persona system -- provides identity data for the random persona assignment
- Lucide React -- `Fingerprint` or `KeyRound` icon for the button

---

## Design Notes

- The biometric animation is the key differentiator. It should feel like a real OS-level
  prompt: clean, centered, minimal chrome, with a subtle pulse or scan effect. Avoid
  anything that looks like a game or a loading spinner -- it should convey security.
- Consider whether the fingerprint icon should animate as a "scan line" moving top to
  bottom, or as a pulse radiating outward from the center.
- The success state (checkmark replacing fingerprint) should hold for ~500ms before
  dismissing, giving the user a moment to register that verification succeeded.
- On mobile preview (375px), the biometric prompt should be fullscreen or near-fullscreen
  to match how real biometric prompts appear on mobile devices.

---

## Open Questions

1. Should passkey be promoted above social sign-in for returning users? In production,
   passkey would typically be the fastest option and might deserve primary placement.
2. Should the simulation differentiate between Touch ID (fingerprint) and Face ID (face
   scan) based on the device preview mode (mobile vs desktop)?
3. Should there be a "Register a Passkey" flow on the confirmation page or account
   settings, simulating post-purchase passkey enrollment?
