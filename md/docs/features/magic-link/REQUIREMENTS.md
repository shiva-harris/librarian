# Requirements: Magic Link (Passwordless Sign-In)

**Epic:** Sign-In / Authentication Flow
**Status:** Implemented
> Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5

---

## Ticket Summary

| Ticket | User Story | Priority |
|--------|-----------|----------|
| JIRA-101 | Forgot Password screen with reset method selection | P0 |
| JIRA-102 | Magic link email confirmation screen | P0 |
| JIRA-103 | Resend magic link | P1 |
| JIRA-104 | Navigation: back to sign-in from magic link screen | P1 |
| JIRA-105 | Magic link flow within flyout modal display | P1 |
| JIRA-106 | Forgot password + magic link in Checkout Sign-In Gate | P0 |
| JIRA-107 | Code entry + new password in Checkout Sign-In Gate | P0 |
| JIRA-108 | Checkout gate: back navigation across forgot password screens | P1 |

---

## Context

The magic link feature provides a **passwordless sign-in option** as part of the Forgot Password flow. When a customer forgets their password, they can choose between two recovery methods:

1. **Reset code** — A 6-digit verification code sent to their email, which they enter to create a new password.
2. **Magic link** — A one-click sign-in link sent to their email. No password entry required.

The magic link path is designed to reduce friction for customers who want to sign in quickly without managing a password.

The feature is implemented in **two components**:
- **SignInModal** (`src/components/layout/SignInModal.jsx`) — accessed from the masthead or sign-in banner on the cart page.
- **CheckoutSignInGate** (`src/components/checkout/CheckoutSignInGate.jsx`) — accessed when a signed-out user clicks "Proceed to Checkout." This gate also offers a "Continue as Guest" path. Signing in from the checkout gate does **not** restore saved-for-later items (business rule: prevent cart inflation at checkout).

---

## Detailed Requirements

---

### JIRA-101 — Forgot Password Screen with Reset Method Selection

**User Story:** As a customer who forgot my password, I want to choose how I recover access to my account, so I can pick the method that works best for me.

**Requirements:**

1. The Forgot Password screen is accessible from the Password screen via a "Forgot your password?" link.
2. The screen displays the customer's email address (carried forward from the email entry screen).
3. Two reset method options are presented as **radio-style option cards**:
   - **"Send me a reset code"** (default selected) — icon: KeyRound. Description: "We'll send a 6-digit code to your email. Enter it here to reset your password."
   - **"Email me a sign-in link"** — icon: Mail. Description: "We'll send a link you can click to sign in — no password needed."
4. A **Continue** button submits the selected method.
5. Clicking Continue with the "link" method selected transitions to the magic link confirmation screen (JIRA-102).
6. Clicking Continue with the "code" method selected transitions to the 6-digit code entry screen (separate flow).
7. A brief loading state (spinner on the Continue button) simulates the email being sent before the screen transition.

**Acceptance Criteria:**
- Both reset methods are displayed as selectable radio cards.
- The "reset code" option is selected by default.
- Continue navigates to the correct screen based on the selected method.
- The customer's email is visible on the screen.

---

### JIRA-102 — Magic Link Email Confirmation Screen

**User Story:** As a customer who requested a magic link, I want confirmation that the link was sent, so I know to check my email.

**Requirements:**

1. After the customer selects the magic link method and clicks Continue, the screen transitions to a **"Check Your Email"** confirmation screen.
2. The screen displays:
   - A **success icon** — a brand-colored checkmark in a circular brand-tinted background, with a subtle scale-in animation.
   - A heading: **"Check your email"**
   - Body text: "We sent a sign-in link to **{email}**. Click the link to sign in — no password needed."
3. The screen is **informational only** — there is no form input or primary action to complete sign-in from this screen. The customer must open their email and click the link.
4. A **"Back to Sign In"** secondary button returns the customer to the initial email entry screen (clears password state).

**Acceptance Criteria:**
- Confirmation screen shows the animated checkmark icon.
- The customer's email address is displayed in the body text.
- "Back to Sign In" returns to the email entry screen.
- No primary sign-in action is available on this screen (sign-in happens via the emailed link).

---

### JIRA-103 — Resend Magic Link

**User Story:** As a customer who hasn't received the magic link email, I want to request it again, so I can still sign in without a password.

**Requirements:**

1. Below the confirmation content, a **"Resend"** link is displayed with the prompt: "Didn't receive it?"
2. Clicking Resend triggers a brief confirmation: the "Resend" text is replaced with **"Link sent!"** in brand color for ~2.5 seconds, then reverts to the clickable "Resend" link.
3. Resend can be clicked multiple times — each click resets the 2.5-second confirmation timer.
4. No loading spinner is shown for the resend action (it is treated as instantaneous).

**Acceptance Criteria:**
- "Resend" link is visible below the confirmation message.
- Clicking Resend shows "Link sent!" feedback for ~2.5 seconds.
- Resend is re-clickable after the feedback clears.

---

### JIRA-104 — Navigation: Back to Sign-In from Magic Link Screen

**User Story:** As a customer on the magic link confirmation screen, I want to go back and try a different sign-in method, so I have flexibility if I change my mind.

**Requirements:**

1. The "Back to Sign In" button navigates to the **email entry screen** (the root of the sign-in flow).
2. On navigation back, the following state is cleared:
   - Password field is emptied.
   - Error messages are cleared.
   - Password visibility toggle is reset to hidden.
3. The email field **retains** the previously entered email address.
4. In flyout modal display mode, the **back arrow** in the flyout header is **not shown** on the magic link screen (the "Back to Sign In" button in the body is the only back navigation).

**Acceptance Criteria:**
- "Back to Sign In" returns to the email entry screen.
- Password and error state are cleared; email is preserved.
- No back arrow appears in the flyout header for this screen.

---

### JIRA-105 — Magic Link Flow Within Flyout Modal Display

**User Story:** As a customer using a site where the sign-in modal renders as a right-panel flyout, I want the magic link flow to work identically, so my experience is consistent regardless of modal display mode.

**Requirements:**

1. When the Sign-In Modal is configured with `modalDisplay: 'flyout'`, all magic link screens render inside the `FlyoutContainer` shell (same as other sign-in screens).
2. The flyout header displays the screen title **"Check Your Email"** for the magic link confirmation screen.
3. The flyout is closeable via the X button (unlike the inventory resolution flyout, the sign-in flyout is non-blocking).
4. The Screen ID badge for the magic link screen is `MODAL-SIGNIN-MAGIC`.
5. All content, layout, and interactions are identical between popup and flyout display modes.

**Acceptance Criteria:**
- Magic link screens render correctly inside the flyout container.
- Flyout header shows "Check Your Email" as the title.
- X button closes the flyout.
- Screen ID badge shows `MODAL-SIGNIN-MAGIC`.

---

### JIRA-106 — Forgot Password + Magic Link in Checkout Sign-In Gate

**User Story:** As a customer who forgot my password at checkout, I want the same password recovery options available from the checkout sign-in gate, so I can still complete my purchase without leaving checkout.

**Requirements:**

1. The CheckoutSignInGate's "Account Found" screen includes a "Forgot your password?" link (replaces the previous inline reset-link-sent message).
2. Clicking the link navigates to a **Forgot Password** screen identical in layout and behavior to SignInModal's version (JIRA-101): radio cards for reset code vs. magic link.
3. Selecting the magic link option and clicking Continue shows the **"Check Your Email"** confirmation screen with animated checkmark, email display, resend link, and "Back to Sign In" button.
4. Both SignInModal and checkout gate magic link screens use brand-tinted colors (`brand.uiColor` via `adaptedUiColor`) for the checkmark icon and background, consistent with the "no green on the site" rule.
5. Screen IDs: `MODAL-CHECKOUT-GATE-FORGOT` (forgot password), `MODAL-CHECKOUT-GATE-MAGIC` (magic link confirmation).
6. All screens work in both popup and flyout display modes.

**Acceptance Criteria:**
- "Forgot your password?" on the checkout gate navigates to a method selector (not an inline message).
- Magic link confirmation screen appears with brand-colored checkmark.
- Resend link works with 2.5s "Link sent!" feedback.
- "Back to Sign In" returns to the initial checkout gate screen and clears all password/reset state.

---

### JIRA-107 — Code Entry + New Password in Checkout Sign-In Gate

**User Story:** As a customer who chose the reset code method at checkout, I want to enter my verification code and set a new password, so I can sign in and complete my purchase.

**Requirements:**

1. Selecting "Send me a reset code" and clicking Continue transitions to a **6-digit code entry** screen.
2. The code entry screen has the same UX as SignInModal: individual digit inputs, auto-advance on entry, backspace navigation, paste support for full 6-digit codes.
3. After entering a valid code and clicking "Verify Code," the screen transitions to a **New Password** screen.
4. The new password screen has two password fields (new + confirm) with visibility toggles and matching validation.
5. Completing the password reset fires `onComplete({ action: 'signIn', user })` — the same completion path as regular sign-in. This preserves the business rule that checkout gate sign-in does **not** restore saved-for-later items.
6. Screen IDs: `MODAL-CHECKOUT-GATE-CODE` (code entry), `MODAL-CHECKOUT-GATE-NEWPASS` (new password).

**Acceptance Criteria:**
- 6-digit code input works with typing, backspace, and paste.
- "Verify Code" button is disabled until all 6 digits are filled.
- Password mismatch shows an error message.
- Successful password reset completes checkout gate sign-in.

---

### JIRA-108 — Checkout Gate: Back Navigation Across Forgot Password Screens

**User Story:** As a customer navigating the forgot password flow at checkout, I want consistent back navigation, so I can easily return to previous screens.

**Requirements:**

1. The header back arrow navigates between screens: `newPassword → codeEntry → forgotPassword → accountFound`.
2. The magic link confirmation screen does **not** show a header back arrow — the "Back to Sign In" body button is the only back navigation (returns to initial screen and clears all state).
3. The guest checkout path remains accessible: from accountFound, the user can still click "Continue as Guest."
4. Navigating back from `newPassword` to `codeEntry` clears the code digits (user must re-enter).
5. Navigating all the way back to the initial screen clears all forgot-password state (resetMethod, code digits, passwords, visibility toggles, resend feedback).

**Acceptance Criteria:**
- Back arrow appears on forgotPassword, codeEntry, and newPassword screens.
- Back arrow does **not** appear on magicLink screen.
- All state is properly reset when navigating backward.
- Guest checkout remains accessible from the accountFound screen.

---

## Screen Flows

### SignInModal (masthead / banner)

```
[Email Entry] → [Password] → [Forgot Password]
                                    │
                         ┌──────────┴──────────┐
                         │                     │
                   Reset Code            Magic Link
                         │                     │
                   [Code Entry]     [Check Your Email]
                         │              (confirmation)
                   [New Password]          │
                         │           Back to Sign In
                   completeSignIn()        │
                                     [Email Entry]
```

### CheckoutSignInGate (checkout)

```
[Initial] → [Account Found] → [Forgot Password]
    │              │                    │
    │         [Guest Confirm]  ┌───────┴────────┐
    │                          │                │
    │                    Reset Code        Magic Link
    │                          │                │
    │                    [Code Entry]  [Check Your Email]
    │                          │           (confirmation)
    │                    [New Password]       │
    │                          │        Back to Sign In
    │                    onComplete()         │
    │                    (signIn)          [Initial]
    │
    └── Social (Google/Apple) → onComplete(signIn)
```

---

## Dependencies

| Ticket | Depends On | Notes |
|--------|-----------|-------|
| JIRA-101 | Sign-In Modal base (email + password screens) | Forgot Password is accessed from the password screen |
| JIRA-102 | JIRA-101 | Magic link screen is reached via the forgot password method selector |
| JIRA-103 | JIRA-102 | Resend is a sub-feature of the confirmation screen |
| JIRA-104 | JIRA-102 | Back navigation originates from the confirmation screen |
| JIRA-105 | JIRA-102 + FlyoutContainer | Requires both the magic link screen and the flyout shell |
| JIRA-106 | CheckoutSignInGate base + JIRA-101/102 patterns | Mirrors SignInModal forgot password + magic link |
| JIRA-107 | JIRA-106 + JIRA-101 code entry pattern | Mirrors SignInModal code entry + new password |
| JIRA-108 | JIRA-106 + JIRA-107 | Back navigation across all new checkout gate screens |
