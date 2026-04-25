# UAT: Passkey Authentication (WebAuthn Simulation)


> Feature: passkey-auth | Version: v1.0.7.9 | Created: 2026-03-29

Covers the simulated passkey/biometric sign-in button, the verification animation,
persona assignment on success, and integration with the checkout sign-in gate and
site sign-in modal.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `CheckoutSignInGate.jsx`, `SignInModal.jsx`
**Settings:** `passkeyAuth` (bool, default: true)

---

## Prerequisites

All tests assume:
- Not signed in (guest state)
- `passkeyAuth` toggle is **enabled** in Control Panel
- Default brand: Pottery Barn unless noted

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('passkeyAuth', true)
window.__PATINA.goTo('checkout')  // triggers sign-in gate
```

---

## 1. Button Presence

### TC-1.1: Passkey button on checkout sign-in gate
**Steps:**
1. Navigate to checkout as a guest (not signed in)
2. Observe the sign-in gate modal/flyout

**Expected:**
- "Sign in with Passkey" button visible below social sign-in buttons
- Button has a fingerprint or key icon on the left, text on the right
- Visual hierarchy: email/password (primary) > social (secondary) > passkey (tertiary)

### TC-1.2: Passkey button on site sign-in modal
**Steps:**
1. Click the Account icon in the Masthead to open the sign-in modal
2. Observe the initial screen

**Expected:** "Sign in with Passkey" button present with same styling and
placement as the checkout gate version.

### TC-1.3: Button hidden when toggle off
**Steps:**
1. Disable `passkeyAuth` in Control Panel
2. Open the checkout sign-in gate

**Expected:** No passkey button visible. Email/password and social options
remain unaffected.

### TC-1.4: Button hidden in Today mode
**Steps:**
1. Set styling mode to Today
2. Open the checkout sign-in gate

**Expected:** No passkey button. Today mode does not display the passkey
option (AC-6 in requirements).

---

## 2. Biometric Verification Animation

### TC-2.1: Clicking passkey triggers verification overlay
**Steps:**
1. Open checkout sign-in gate
2. Click "Sign in with Passkey"

**Expected:**
- A centered overlay appears with a fingerprint/Face ID icon
- Icon animates with a scanning/pulsing effect
- Text reads "Verifying your identity..." during animation
- Animation runs for approximately 1.5-2 seconds
- Transitions to success state (checkmark replaces fingerprint)
- Checkmark holds for ~500ms, then overlay dismisses
- Sign-in completes

### TC-2.2: Animation feels secure, not cartoonish
**Steps:**
1. Trigger passkey verification
2. Observe the animation quality

**Expected:** Clean, centered, minimal chrome. Subtle pulse or scan-line
effect. No bouncing, spinning, or game-like animations. Should reference
Apple Face ID / Google fingerprint prompt tone.

### TC-2.3: Success state transition
**Steps:**
1. Trigger passkey verification
2. Wait for animation to complete

**Expected:**
- Fingerprint icon transitions to a checkmark
- Brief hold (~500ms) so user registers success
- Overlay dismisses smoothly
- Gate/modal closes, user is now signed in

---

## 3. Identity Assignment

### TC-3.1: Random persona assigned on success
**Steps:**
1. Trigger passkey verification, let it complete
2. Check the signed-in user identity (Masthead account area)

**Expected:**
- A persona from the persona pool is assigned
- Full profile loaded: name, saved addresses, payment cards, rewards tier
- Checkout proceeds with the persona's data

### TC-3.2: Different persona on repeated attempts
**Steps:**
1. Sign out
2. Trigger passkey sign-in again
3. Note the assigned persona

**Expected:** Persona is randomly selected each time. May be the same or
different -- randomness is acceptable. The point is that no password or
email entry was required.

---

## 4. Mutual Exclusion

### TC-4.1: Other auth options disabled during passkey verification
**Steps:**
1. Click "Sign in with Passkey" to start verification
2. While the animation is active, try to click email CONTINUE, social buttons, or guest checkout

**Expected:** All other authentication options are disabled (grayed out,
non-clickable) while the passkey verification overlay is active.

### TC-4.2: Passkey button disabled during other auth flows
**Steps:**
1. Start typing an email in the email field (begin email auth flow)
2. Observe the passkey button

**Expected:** Passkey button is disabled while another auth flow is in progress.

---

## 5. Cancel and Dismiss

### TC-5.1: Cancel during verification
**Steps:**
1. Click "Sign in with Passkey" to start verification
2. Click "Cancel" link on the verification overlay (or close the gate)

**Expected:**
- Verification animation stops
- Returns to the initial gate screen
- No stale state -- all options are re-enabled
- No persona assigned (sign-in did not complete)

### TC-5.2: Escape key during verification
**Steps:**
1. Start passkey verification
2. Press Escape

**Expected:** Same behavior as Cancel -- verification aborted, returns to
initial state.

---

## 6. Styling Modes

### TC-6.1: Patina mode rendering
**Steps:**
1. Set styling mode to Patina
2. Open sign-in gate, observe passkey button

**Expected:** Sharp edges, warm neutrals, Patina typography. Button blends
with the Patina visual language.

### TC-6.2: Dark mode adaptation
**Steps:**
1. Set Patina mode, enable dark mode (Ctrl+Shift+M)
2. Open sign-in gate

**Expected:**
- Passkey button adapts to dark palette
- Biometric verification overlay uses dark background
- Fingerprint/key icon has appropriate contrast on dark surface
- All text passes WCAG AA contrast

### TC-6.3: Always-dark patinas
**Steps:**
1. Switch to Neon or Shadows patina
2. Open sign-in gate

**Expected:** Passkey button and verification overlay render with the
patina's dark palette. No white backgrounds or light-mode artifacts.

### TC-6.4: Atelier patina copy
**Steps:**
1. Switch to an Atelier patina (e.g., Wasteland)
2. Open sign-in gate

**Expected:** Passkey button text adapts to the patina's tone via
`getPatinaCopy()`. Verification text ("Verifying your identity...") also
adapts.

---

## 7. Mobile Responsiveness

### TC-7.1: Button at 375px
**Steps:**
1. Set Device Preview to mobile (375px)
2. Open sign-in gate

**Expected:** Passkey button fits within the mobile viewport. Icon and
text remain on the same line. No horizontal overflow.

### TC-7.2: Verification overlay at 375px
**Steps:**
1. Mobile viewport
2. Trigger passkey verification

**Expected:** Overlay is fullscreen or near-fullscreen (matches how real
biometric prompts appear on mobile). Fingerprint icon is centered and
appropriately sized.

---

## 8. Screen ID

### TC-8.1: Verification overlay has Screen ID badge
**Steps:**
1. Enable Screen IDs in Control Panel
2. Trigger passkey verification

**Expected:** Screen ID badge visible on the verification overlay
(e.g., `MODAL-PASSKEY-VERIFY` or `GATE-PASSKEY-VERIFY`).

---

## 9. Edge Cases

### TC-9.1: Already signed in -- no passkey button
**Steps:**
1. Sign in via email/password
2. Navigate to checkout

**Expected:** No sign-in gate appears (already authenticated). Passkey
button is irrelevant.

### TC-9.2: Rapid double-click on passkey button
**Steps:**
1. Double-click the passkey button quickly

**Expected:** Only one verification animation starts. No duplicate overlays
or race conditions.

### TC-9.3: Network-independent (simulation)
**Steps:**
1. Disconnect from network (or throttle to offline)
2. Trigger passkey verification

**Expected:** Verification completes normally. The simulation does not make
any real API calls -- it is entirely client-side.

---

## 10. Control Panel

### TC-10.1: Toggle in correct section
**Steps:**
1. Open Control Panel

**Expected:** `Passkey Auth` toggle appears in the Authentication or
Checkout section. Default: ON.

### TC-10.2: Toggle change is immediate
**Steps:**
1. Open sign-in gate (passkey button visible)
2. Toggle `passkeyAuth` off in Control Panel

**Expected:** Passkey button disappears immediately without page reload.
