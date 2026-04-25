# UAT Script: Magic Link (Passwordless Sign-In)


> Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Magic Link (Passwordless Sign-In)
**Components:** `src/components/layout/SignInModal.jsx`, `src/components/checkout/CheckoutSignInGate.jsx`

---

## In This Release

### Release Notes

- When a customer forgets their password, the Forgot Password screen now offers two recovery methods: a **6-digit reset code** or a **magic sign-in link**.
- Selecting the magic link option sends a passwordless sign-in link to the customer's email address. The customer clicks the link in their email to sign in directly — no password entry required.
- After requesting a magic link, a **"Check Your Email"** confirmation screen appears with the customer's email address and an animated success checkmark.
- If the email doesn't arrive, the customer can click **"Resend"** to re-send the link, with brief inline confirmation feedback.
- The customer can return to the main sign-in flow via a **"Back to Sign In"** button.
- The magic link flow works identically in both **popup** and **flyout** modal display modes.
- The **Checkout Sign-In Gate** now supports the same forgot password → magic link / reset code → new password flow, with brand-tinted (not green) confirmation icons.

---

## Part 1: SignInModal (Masthead / Banner)

## User Scenarios: Accessing the Magic Link Flow

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Navigate to Forgot Password** | 1. Open the Sign-In modal (click "Sign In" in the masthead). <br> 2. Enter a valid email address and click **Continue**. <br> 3. On the Password screen, click **"Forgot your password?"** <br> 4. Verify the Forgot Password screen appears showing the customer's email and two reset method options. | |
| **Select magic link method** | 1. On the Forgot Password screen, observe that **"Send me a reset code"** is selected by default. <br> 2. Click the **"Email me a sign-in link"** option card. <br> 3. Verify it becomes visually selected (darker border, light background). <br> 4. Click **Continue**. <br> 5. Observe a brief loading state on the button. <br> 6. Verify the screen transitions to the **"Check Your Email"** confirmation screen. | |
| **Select reset code method (not magic link)** | 1. On the Forgot Password screen, leave the default **"Send me a reset code"** selected. <br> 2. Click **Continue**. <br> 3. Verify the screen transitions to the **6-digit code entry screen** (not the magic link screen). | |

---

## User Scenarios: Magic Link Confirmation Screen

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Confirmation screen displays correctly** | 1. Complete the magic link selection flow above. <br> 2. Verify the "Check Your Email" screen shows: <br> &nbsp;&nbsp;&nbsp;&nbsp;a. A **brand-colored checkmark icon** in a circular brand-tinted background with a scale-in animation. <br> &nbsp;&nbsp;&nbsp;&nbsp;b. Heading: **"Check your email"** <br> &nbsp;&nbsp;&nbsp;&nbsp;c. Body text including the customer's email address in bold. <br> &nbsp;&nbsp;&nbsp;&nbsp;d. A **"Back to Sign In"** secondary button. <br> &nbsp;&nbsp;&nbsp;&nbsp;e. A **"Resend"** link below with the text "Didn't receive it?" <br> 3. Verify there is **no primary action button** to complete sign-in on this screen (sign-in happens via the emailed link). | |
| **Resend magic link** | 1. On the "Check Your Email" screen, click the **"Resend"** link. <br> 2. Verify the "Resend" text is replaced with **"Link sent!"** in brand color. <br> 3. Wait approximately 2.5 seconds. <br> 4. Verify the text reverts to the clickable **"Resend"** link. <br> 5. Click "Resend" again to verify it can be triggered multiple times. | |
| **Back to Sign In** | 1. On the "Check Your Email" screen, click **"Back to Sign In"**. <br> 2. Verify the modal returns to the **email entry screen**. <br> 3. Verify the email field still contains the previously entered email address. <br> 4. Verify the password field is cleared and no error messages are displayed. | |

---

## User Scenarios: Modal Display Modes

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Popup mode — full magic link flow** | 1. Ensure the modal display setting is set to **Popup**. <br> 2. Open Sign-In, enter email, go to Password, click "Forgot your password?" <br> 3. Select the magic link option and click Continue. <br> 4. Verify the "Check Your Email" screen renders inside the **centered popup modal**. <br> 5. Verify the modal header shows **"Check Your Email"** as the title. <br> 6. Verify the X button in the top-right corner closes the modal. | |
| **Flyout mode — full magic link flow** | 1. Set the modal display setting to **Flyout**. <br> 2. Open Sign-In, enter email, go to Password, click "Forgot your password?" <br> 3. Select the magic link option and click Continue. <br> 4. Verify the "Check Your Email" screen renders inside the **right-panel flyout**. <br> 5. Verify the flyout header shows **"Check Your Email"** as the title. <br> 6. Verify the X button closes the flyout. <br> 7. Verify the **back arrow is not shown** in the flyout header on this screen (the "Back to Sign In" button in the body is the only back navigation). | |

---

## User Scenarios: Screen ID Badges

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Screen IDs display correctly** | 1. Enable **Show Screen IDs** in the Control Panel. <br> 2. Navigate through the sign-in flow to the magic link confirmation screen. <br> 3. Verify the Screen ID badge shows **`MODAL-SIGNIN-MAGIC`**. <br> 4. Navigate back to the Forgot Password screen. <br> 5. Verify the Screen ID badge shows **`MODAL-SIGNIN-FORGOT`**. | |

---

## User Scenarios: Edge Cases

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Rapid resend clicks** | 1. On the "Check Your Email" screen, click **"Resend"** rapidly multiple times. <br> 2. Verify the "Link sent!" feedback appears and the 2.5-second timer resets with each click. <br> 3. Verify no errors or visual glitches occur. | |
| **Navigate away and return** | 1. On the "Check Your Email" screen, click **"Back to Sign In"**. <br> 2. Re-enter the flow: submit email, go to password, forgot password, select magic link, continue. <br> 3. Verify the confirmation screen displays correctly on the second visit (no stale state). | |
| **Close modal from magic link screen** | 1. On the "Check Your Email" screen, close the modal (X button or backdrop click in popup mode). <br> 2. Re-open the Sign-In modal. <br> 3. Verify the modal opens fresh at the email entry screen (not the magic link confirmation). | |

---

## Part 2: CheckoutSignInGate (Checkout)

## User Scenarios: Accessing the Forgot Password Flow at Checkout

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Navigate to Forgot Password from checkout gate** | 1. Add items to the cart while signed out. <br> 2. Click **"Proceed to Checkout"** to open the Checkout Sign-In Gate. <br> 3. Enter a recognized email (not containing "new" or "unknown") and click **Continue**. <br> 4. On the Account Found screen, click **"Forgot your password?"** <br> 5. Verify the Forgot Password screen appears with the customer's email and two radio card options. | |
| **Select magic link method at checkout** | 1. On the checkout gate Forgot Password screen, click the **"Email me a sign-in link"** option card. <br> 2. Verify it becomes visually selected (darker border, light background). <br> 3. Click **Continue**. <br> 4. Verify the screen transitions to the **"Check Your Email"** confirmation screen. <br> 5. Verify the checkmark icon uses the **brand color** (not green). | |
| **Select reset code method at checkout** | 1. On the checkout gate Forgot Password screen, leave **"Send me a reset code"** selected (default). <br> 2. Click **Continue**. <br> 3. Verify the screen transitions to the **6-digit code entry** screen. | |

---

## User Scenarios: Checkout Gate Magic Link Confirmation

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Checkout gate confirmation screen** | 1. Complete the magic link selection flow above. <br> 2. Verify the "Check Your Email" screen shows: <br> &nbsp;&nbsp;&nbsp;&nbsp;a. A **brand-colored checkmark icon** in a circular brand-tinted background with a scale-in animation. <br> &nbsp;&nbsp;&nbsp;&nbsp;b. Heading: **"Check your email"** <br> &nbsp;&nbsp;&nbsp;&nbsp;c. Body text including the customer's email in bold. <br> &nbsp;&nbsp;&nbsp;&nbsp;d. A **"Back to Sign In"** secondary button. <br> &nbsp;&nbsp;&nbsp;&nbsp;e. A **"Resend"** link with "Didn't receive it?" prompt. | |
| **Resend at checkout gate** | 1. On the checkout gate "Check Your Email" screen, click **"Resend"**. <br> 2. Verify "Link sent!" appears in brand color for ~2.5 seconds. <br> 3. Verify it reverts to the clickable "Resend" link. | |
| **Back to Sign In from checkout gate magic link** | 1. On the checkout gate "Check Your Email" screen, click **"Back to Sign In"**. <br> 2. Verify the modal returns to the **initial checkout gate screen** (not just the password screen). <br> 3. Verify email is preserved but all password/reset state is cleared. | |

---

## User Scenarios: Checkout Gate Code Entry + New Password

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **6-digit code entry at checkout** | 1. Select "Send me a reset code" and click Continue. <br> 2. Verify the code entry screen shows 6 individual digit inputs. <br> 3. Type digits — verify auto-advance to the next input. <br> 4. Press Backspace on an empty digit — verify focus moves back. <br> 5. Paste a 6-digit number into the first input — verify all fields populate. | |
| **Verify code and set new password** | 1. Enter all 6 digits. <br> 2. Click **"Verify Code"** — verify transition to the New Password screen. <br> 3. Enter matching passwords in both fields. <br> 4. Click **"Reset Password"**. <br> 5. Verify the checkout gate completes sign-in and navigates to checkout. <br> 6. Verify saved-for-later items are **not** restored (checkout gate business rule). | |
| **Password mismatch error** | 1. On the New Password screen, enter different passwords in the two fields. <br> 2. Click **"Reset Password"**. <br> 3. Verify error message: "Passwords do not match." | |
| **Resend code at checkout** | 1. On the code entry screen, click **"Resend Code"**. <br> 2. Verify "Code sent!" appears in brand color for ~2.5 seconds. | |

---

## User Scenarios: Checkout Gate Back Navigation

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Back from forgotPassword → accountFound** | 1. Navigate to the checkout gate Forgot Password screen. <br> 2. Click the back arrow in the header. <br> 3. Verify the screen returns to Account Found (password screen). | |
| **Back from codeEntry → forgotPassword** | 1. Navigate to the code entry screen. <br> 2. Click the back arrow in the header. <br> 3. Verify the screen returns to Forgot Password with both radio cards visible. | |
| **Back from newPassword → codeEntry** | 1. Navigate to the New Password screen. <br> 2. Click the back arrow in the header. <br> 3. Verify the screen returns to Code Entry. <br> 4. Verify the code digits are **cleared** (user must re-enter). | |
| **No back arrow on magicLink screen** | 1. Navigate to the checkout gate magic link confirmation. <br> 2. Verify the header does **not** show a back arrow. <br> 3. Verify the "Back to Sign In" button in the body is the only way to navigate back. | |
| **Guest checkout still accessible** | 1. Navigate to forgotPassword, then back to accountFound. <br> 2. Verify **"Continue as Guest"** button is still visible and functional. <br> 3. Click it and verify guest checkout proceeds normally. | |

---

## User Scenarios: Checkout Gate Display Modes

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Popup mode — full forgot password flow** | 1. Set modal display to **Popup**. <br> 2. Open checkout gate, navigate to forgot password → magic link. <br> 3. Verify all screens render inside the centered popup modal. <br> 4. Verify headers, back arrows, and X button work correctly. | |
| **Flyout mode — full forgot password flow** | 1. Set modal display to **Flyout**. <br> 2. Open checkout gate, navigate to forgot password → magic link. <br> 3. Verify all screens render inside the right-panel flyout. <br> 4. Verify flyout headers show correct titles for each screen. <br> 5. Verify no back arrow on the magic link screen in flyout mode. | |

---

## User Scenarios: Checkout Gate Screen IDs

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Screen IDs across checkout gate forgot password screens** | 1. Enable **Show Screen IDs** in the Control Panel. <br> 2. Navigate through the checkout gate flow. <br> 3. Verify Screen IDs: <br> &nbsp;&nbsp;&nbsp;&nbsp;- Forgot Password: `MODAL-CHECKOUT-GATE-FORGOT` <br> &nbsp;&nbsp;&nbsp;&nbsp;- Code Entry: `MODAL-CHECKOUT-GATE-CODE` <br> &nbsp;&nbsp;&nbsp;&nbsp;- Magic Link: `MODAL-CHECKOUT-GATE-MAGIC` <br> &nbsp;&nbsp;&nbsp;&nbsp;- New Password: `MODAL-CHECKOUT-GATE-NEWPASS` | |
