# UAT — Sign-In & Authentication

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs signIn`
> Last generated: 2026-04-04

**Summary:** 27 test cases (P1: 18, P2: 7, P3: 2, P4: 0)

---

## Sign-In Modal

### TC-SIGNIN-001 — Sign-in modal opens from masthead account icon

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina
- Not signed in (guest state)
- Cart loaded with "Living Room" preset

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the account icon in the masthead | Sign-in modal opens with role="dialog" |

**Notes:** The masthead account icon is always visible. In signed-out state it opens the sign-in modal. Verify the dialog has role="dialog" and aria-label for accessibility.

---

### TC-SIGNIN-002 — Email screen renders — enter email and continue

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina
- Not signed in (guest state)
- Cart loaded with "Living Room" preset
- Sign-in modal is open (MODAL-SIGNIN-EMAIL)

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate directly to the sign-in email screen | Email input field is visible on the initial sign-in screen |
| 2 | Enter a known valid email address | Email field shows the entered address |
| 3 | Click Continue or press Enter | Password screen appears after submitting a valid email |

**Notes:** The email step validates format client-side before advancing. A valid format for a known account shows the password screen. An unknown email shows "Account Not Found" with create-account or magic link options.

---

### TC-SIGNIN-003 — Password screen shows after valid email

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal open at password screen (MODAL-SIGNIN-PASSWORD)
- Email nadia.graham@example.com already entered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-PASSWORD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the sign-in password screen | Password input is visible |
| 2 | Verify "Forgot password?" link is also present on this screen | "Forgot password?" link is visible on the password screen |

---

### TC-SIGNIN-004 — Successful sign-in — modal closes and user is signed in

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal at password screen with nadia.graham@example.com
- Correct password is "password" (all test accounts use this)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-PASSWORD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to password screen | Password input visible |
| 2 | Enter the correct password | Password field populated |
| 3 | Click Sign In button | Sign-in modal closes after successful authentication |

**Notes:** After successful sign-in the modal closes and the masthead updates to show the user name. The cart page remains — no redirect. All test accounts use "password" as the password.

---

### TC-SIGNIN-005 — Forgot password — enter email, code sent confirmation shown

**Priority:** P1
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal open at forgot password screen (MODAL-SIGNIN-FORGOT)
- Email pre-populated from previous password screen

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-FORGOT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the forgot-password screen | Forgot-password screen heading is visible |
| 2 | Verify email field is present (pre-populated or editable) | Email field is visible on the forgot password screen |
| 3 | Click "Send Code" or "Send Reset Link" | Confirmation screen shown — user directed to check their email for a code |

**Notes:** After submitting, the screen transitions to code entry (MODAL-SIGNIN-CODE). The app simulates this — no real email is sent in the standard flow. The magic link path sends a real email if the real magic link setting is enabled.

---

## Checkout Gate

### TC-SIGNIN-006 — Checkout gate appears when guest clicks Proceed to Checkout

**Priority:** P1
**Tags:** `smoke`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart has items (Living Room preset)
- Not signed in
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click "Proceed to Checkout" from the cart order summary | Sign-in gate modal appears before proceeding to checkout |

**Notes:** In Patina mode, clicking Proceed to Checkout when signed out shows the CheckoutSignInGate. This intercepts the checkout navigation and presents sign-in or guest checkout options.

---

### TC-SIGNIN-007 — Checkout gate shows Google and Apple sign-in options

**Priority:** P1
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout sign-in gate open at initial screen (MODAL-CHECKOUT-GATE)
- Not signed in

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-CHECKOUT-GATE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the checkout gate initial screen | "Continue with Google" button is visible on the checkout gate |
| 2 | Verify Apple sign-in button is also present | "Continue with Apple" button is visible |

---

### TC-SIGNIN-008 — Checkout gate shows "Continue as Guest" option

**Priority:** P1
**Tags:** `smoke`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout sign-in gate open at initial screen
- Not signed in

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-CHECKOUT-GATE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout gate | "Continue as Guest" option is visible on the checkout gate |

**Notes:** This is a critical business rule: the gate must always offer a guest checkout path. Removing it would break the core e-commerce funnel.

---

### TC-SIGNIN-009 — Continue as Guest bypasses sign-in and reaches checkout

**Priority:** P1
**Tags:** `smoke`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout sign-in gate visible
- Not signed in

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-CHECKOUT-GATE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the checkout gate | Guest option visible |
| 2 | Click "Continue as Guest" | Gate modal closes and checkout page is accessible |

**Notes:** Guest checkout shows the inline address and payment forms (InlineAddressForm, InlinePaymentForm) instead of the saved-address / saved-card selectors that appear for signed-in users.

---

### TC-SIGNIN-010 — Sign in from gate leads to signed-in checkout

**Priority:** P1
**Tags:** `regression`, `checkout`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout gate at password screen with nadia.graham@example.com

**Setup:**
- Mode: `patina`
- Starting page: `checkout`
- Screen ID: `MODAL-CHECKOUT-GATE-PASSWORD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to gate password screen | Password field visible at gate |
| 2 | Enter correct password | Password entered |
| 3 | Click Sign In | Gate closes — signed-in checkout is now active |

**Notes:** After gate sign-in, the checkout page shows saved addresses and saved payment cards. The inline forms (guest checkout) should not be visible.

---

## Magic Link

### TC-SIGNIN-011 — Magic link — "Email me a sign-in link" option is present

**Priority:** P2
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal open at email screen
- "Magic link" setting is enabled (default)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-EMAIL`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the sign-in email screen | "Email me a sign-in link" option is visible on the sign-in email screen |

**Notes:** Magic link is enabled by the `magicLink` prop on SignInModal. In Patina, this option appears below the email field on the initial screen as a secondary sign-in method.

---

### TC-SIGNIN-012 — Magic link confirmation screen shown after submit

**Priority:** P2
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal at magic link confirmation screen (MODAL-SIGNIN-MAGIC)
- Email address was submitted

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-MAGIC`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the magic link confirmation screen | "Check your email" confirmation message is shown — user directed to their inbox |

**Notes:** The magic link screen (MODAL-SIGNIN-MAGIC) shows a "Check Your Email" heading. In the live deployment (Cloudflare Worker + Resend API), a real email is sent for @example.com addresses in the persona list.

---

## Signed-In State

### TC-SIGNIN-013 — Signed-in state shows user name in masthead

**Priority:** P2
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Signed in as Nadia Graham (nadia.graham@example.com)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Signed in as: `nadia.graham@example.com`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page while signed in | User name or greeting visible in the masthead or page header |

**Notes:** Signed-in state shows the first name in the masthead account area. For Nadia Graham, this renders "Nadia" or "Hi, Nadia". The Key Rewards tier may also appear.

---

### TC-SIGNIN-014 — Sign out returns to guest state

**Priority:** P2
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Signed in as Nadia Graham
- On the cart page

**Setup:**
- Mode: `patina`
- Signed in as: `nadia.graham@example.com`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Click the account icon or user name in the masthead to open account menu | Account menu appears with a Sign Out option |
| 2 | Click "Sign Out" | Masthead reverts to signed-out state with account/sign-in button |

**Notes:** Sign-out is simulated — isSignedIn state in App.jsx is set to false. Cart contents are preserved after sign-out (items are not cleared).

---

## Error States

### TC-SIGNIN-015 — Wrong password — error message shown, user stays on password screen

**Priority:** P2
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal at password screen
- Email already entered (nadia.graham@example.com)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-PASSWORD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to password screen | Password screen visible |
| 2 | Enter an incorrect password | Incorrect password entered |
| 3 | Click Sign In with the wrong password | Error message appears — password was wrong, user stays on password screen |

**Notes:** The error message is "The password you entered is incorrect. Please try again." — defined as WRONG_PASSWORD_MSG in SignInModal.jsx. The user is not signed in and remains on the password screen.

---

### TC-SIGNIN-016 — Unknown email — appropriate message shown (not prescriptive)

**Priority:** P2
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal at email screen

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-EMAIL`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to sign-in email screen | Email field visible |
| 2 | Enter an email address that has no account | Unknown email entered |
| 3 | Click Continue | Screen transitions to "Account Not Found" — offers create account or magic link, does not say the specific account does not exist |

**Notes:** The "Account Not Found" screen (MODAL-SIGNIN-NOTFOUND) offers to create an account or send a magic link. It should not reveal whether the email is registered — this is a basic enumeration-attack mitigation. The copy reads "We couldn't find an account with that address" rather than "That email is not registered."

---

### TC-SIGNIN-017 — Too many attempts — rate limit message shown

**Priority:** P2
**Tags:** `regression`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal at password screen
- Five or more failed sign-in attempts have been made in this session

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-PASSWORD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Simulate reaching the rate limit by entering wrong password repeatedly (5 times) | Password screen visible |
| 2 | Enter wrong password and submit enough times to trigger rate limiting | Wrong password entered for rate limit test
    > *Note: In the simulation, multiple rapid failures may surface a rate-limit message rather than simply repeating the wrong-password error.* |
| 3 | Click Sign In (simulating a repeated failed attempt) | Error feedback is shown — either wrong-password message or rate-limit notice after repeated failures
    > *Note: The simulation shows the wrong-password error on each attempt. A real production implementation would show a rate-limit message after 5+ failures. Verify the error copy is in place for both scenarios.* |

**Notes:** Patina simulates auth — it does not enforce real rate limiting. This test verifies the wrong-password error copy is present and reads appropriately (not "locked" or "banned" language, just "too many attempts — try again later").

---

## Accessibility

### TC-SIGNIN-018 — Escape key closes the sign-in modal

**Priority:** P3
**Tags:** `regression`, `a11y`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal is open

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-EMAIL`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the sign-in modal | Sign-in modal is open |
| 2 | Press the Escape key | Modal closes on Escape — WCAG 2.1 §2.1.1 (keyboard accessible) |

**Notes:** WCAG 2.1 §2.1.1 requires all modal functionality to be keyboard operable. Escape to close is the standard pattern for dialogs. Verify the focus returns to the trigger element (account icon) after close.

---

### TC-SIGNIN-019 — Tab key cycles focus within the sign-in modal (focus trap)

**Priority:** P3
**Tags:** `regression`, `a11y`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal is open at email screen

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Screen ID: `MODAL-SIGNIN-EMAIL`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the sign-in modal | Sign-in modal is open |
| 2 | Focus the email field and press Tab repeatedly to cycle through all focusable elements | Focus stays within the modal boundary — Tab does not reach page elements behind the modal
    > *Note: useFocusTrap hook cycles focus through all focusable elements inside the FlyoutContainer wrapper. Verify that a focused element outside the modal never receives focus while the modal is open.* |

**Notes:** Implemented via useFocusTrap.js. WCAG 2.1 §2.1.2 (no keyboard trap — users can exit with Escape, but cannot tab out of the modal). Both directions (Tab and Shift+Tab) must wrap within the modal.

---

## Screen ID Smoke Tests

### TC-SIGNIN-020 — MODAL-SIGNIN-EMAIL renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Sign-in modal at email entry step

**Setup:**
- Screen ID: `MODAL-SIGNIN-EMAIL`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-SIGNIN-EMAIL via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-SIGNIN-021 — MODAL-CHECKOUT-GATE renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout sign-in gate at email entry step

**Setup:**
- Screen ID: `MODAL-CHECKOUT-GATE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CHECKOUT-GATE via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-SIGNIN-022 — MODAL-CHECKOUT-GATE-PASSWORD renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout gate at password entry step (known account)

**Setup:**
- Screen ID: `MODAL-CHECKOUT-GATE-PASSWORD`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CHECKOUT-GATE-PASSWORD via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-SIGNIN-023 — MODAL-CHECKOUT-GATE-GUEST renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout gate showing guest checkout option

**Setup:**
- Screen ID: `MODAL-CHECKOUT-GATE-GUEST`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CHECKOUT-GATE-GUEST via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-SIGNIN-024 — MODAL-CHECKOUT-GATE-FORGOT renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout gate at forgot-password step

**Setup:**
- Screen ID: `MODAL-CHECKOUT-GATE-FORGOT`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CHECKOUT-GATE-FORGOT via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-SIGNIN-025 — MODAL-CHECKOUT-GATE-CODE renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout gate at verification code entry step

**Setup:**
- Screen ID: `MODAL-CHECKOUT-GATE-CODE`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CHECKOUT-GATE-CODE via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-SIGNIN-026 — MODAL-CHECKOUT-GATE-MAGIC renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout gate at magic link sent confirmation step

**Setup:**
- Screen ID: `MODAL-CHECKOUT-GATE-MAGIC`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CHECKOUT-GATE-MAGIC via goToScreenId and confirm the page renders | Page renders without console errors |

---

### TC-SIGNIN-027 — MODAL-CHECKOUT-GATE-NEWPASS renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Checkout gate at new password creation step

**Setup:**
- Screen ID: `MODAL-CHECKOUT-GATE-NEWPASS`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CHECKOUT-GATE-NEWPASS via goToScreenId and confirm the page renders | Page renders without console errors |

---
