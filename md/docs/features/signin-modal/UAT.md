# Sign-In Modal — UAT Test Cases

**Feature:** SignInModal (multi-screen authentication flow)
**Key Files:** `src/components/layout/SignInModal.jsx`
**Screen IDs:** `MODAL-SIGNIN-EMAIL`, `MODAL-SIGNIN-PASSWORD`, `MODAL-SIGNIN-NOTFOUND`, `MODAL-SIGNIN-CREATE`, `MODAL-SIGNIN-FORGOT`, `MODAL-SIGNIN-CODE`, `MODAL-SIGNIN-MAGIC`, `MODAL-SIGNIN-NEWPASS`

## Overview

The SignInModal provides a complete simulated authentication flow with 8 screens: email entry, password entry, account not found, create account, forgot password, verification code entry, magic link confirmation, and new password creation. Supports social sign-in (Google, Apple), magic link authentication, 6-digit verification codes with auto-advance, and password reset. Can render as a centered popup or right-sliding flyout. Pre-populates the session persona's email address. Gold-tier personas get pre-filled passwords for instant sign-in. All sign-in methods complete via `completeSignIn()` which fires `onSignIn` and closes the modal with no intermediate success screen.

---

## Test Cases

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-SGN-001** | Open SignInModal — popup display | `modalDisplay: 'popup'` (default). | 1. Click "Sign In" from masthead or sign-in banner. | Modal opens centered on screen with a dark backdrop overlay. Email entry screen (screen='email') visible. Email input pre-populated with session persona's email. |
| **TC-SGN-002** | Open SignInModal — flyout display | `modalDisplay: 'flyout'`. | 1. Open sign-in modal. | Modal renders as a right-sliding flyout panel using FlyoutContainer shell. Same screens and behavior as popup but in flyout form factor. Desktop width 28vw. |
| **TC-SGN-003** | Email screen — social sign-in buttons (Patina) | Patina/Polished mode active (not Current Design). | 1. Observe the email screen. | Social buttons appear ABOVE the email field: "Continue with Google" (with Google logo SVG) and "Continue with Apple" (with Apple logo SVG). Divider with "or" separates social from email. |
| **TC-SGN-004** | Email screen — no social buttons (Current Design) | `stylingMode: 'currentDesign'`. | 1. Open sign-in modal. | Social sign-in buttons do NOT appear. Only the email field and Continue button are shown. `DS.isCurrentDesign` gates social buttons off. |
| **TC-SGN-005** | Email validation — invalid email | Email screen. | 1. Clear the email field. 2. Type "notanemail". 3. Click Continue. | Error message appears: "Please enter a valid email address." Red border on input. `aria-invalid` set to true. |
| **TC-SGN-006** | Email validation — valid email (existing account) | Email screen. | 1. Enter "priya.kapoor@example.com" (no "new" or "unknown" in the local part). 2. Click Continue. | Loading spinner appears ("Checking...") for 800ms. Transitions to password screen. |
| **TC-SGN-007** | Email validation — unknown email triggers notFound | Email screen. | 1. Enter "new.user@example.com" (contains "new" in local part). 2. Click Continue. | After 800ms loading, transitions to "Account Not Found" screen (screen='notFound'). |
| **TC-SGN-008** | Email validation — unknown keyword variant | Email screen. | 1. Enter "unknown.test@example.com". 2. Click Continue. | Transitions to notFound screen. The regex `/\b(new|unknown)\b/i` matches. |
| **TC-SGN-009** | Password screen — correct password | Password screen, email entered. | 1. Type any non-empty, non-"wrong" password. 2. Click "Sign In". | Loading spinner ("Signing in...") for 1000ms. `completeSignIn()` fires. Modal closes. `onSignIn` callback receives email and name. User is now signed in. |
| **TC-SGN-010** | Password screen — wrong password | Password screen. | 1. Type "wrong" as the password. 2. Click "Sign In". | Error: "The password you entered is incorrect. Please try again." Input shows red border. |
| **TC-SGN-011** | Password screen — empty password | Password screen. | 1. Leave password blank. 2. Click "Sign In". | Error: "Please enter your password." |
| **TC-SGN-012** | Password screen — show/hide toggle | Password screen. | 1. Type a password. 2. Click the eye icon. | Password becomes visible (input type switches to "text"). Icon changes from Eye to EyeOff. 3. Click again. Password masked again. |
| **TC-SGN-013** | Password screen — gold-tier auto-fill | Session persona is gold-tier rewards member. | 1. Open sign-in modal. 2. Submit email to reach password screen. | Password field is pre-populated with "saved-credential". User can immediately click "Sign In" without typing. Simulates browser password manager. |
| **TC-SGN-014** | Password screen — Enter key submit | Password screen with text entered. | 1. Press Enter in the password field. | Form submits (same as clicking "Sign In" button). |
| **TC-SGN-015** | Password screen — Forgot Password link | Password screen. | 1. Click "Forgot Password?" link. | Transitions to forgotPassword screen. Shows two reset method options: verification code and magic link. |
| **TC-SGN-016** | Password screen — back to email | Password screen. | 1. Click the back arrow. | Returns to email screen. Password cleared. Error cleared. |
| **TC-SGN-017** | Social sign-in — Google | Email screen (non-CD mode). | 1. Click "Continue with Google". | Google button shows loading ("Signing in...") with spinner for 1000ms. Then `completeSignIn` fires with method='google'. Modal closes. Signed-in name uses session persona's first name. |
| **TC-SGN-018** | Social sign-in — Apple | Email screen. | 1. Click "Continue with Apple". | Apple button shows loading for 1000ms. Signs in with method='apple'. Modal closes. |
| **TC-SGN-019** | Social sign-in — buttons disabled during loading | Social sign-in in progress. | 1. Click Google button. 2. Try clicking Apple button while Google is loading. | Both buttons are disabled (opacity-50, cursor-not-allowed). Email Continue button also disabled. `anyLoading` guard prevents concurrent actions. |
| **TC-SGN-020** | Not Found screen — Create Account | notFound screen visible. | 1. Click "Create Account" button. | Transitions to createAccount screen. Shows first name, last name (optional), password, and confirm password fields. |
| **TC-SGN-021** | Create Account — validation | createAccount screen. | 1. Leave first name empty, click "Create". | Error: "Please enter your first name." 2. Enter first name, leave password blank, click "Create". | Error: "Please choose a password." |
| **TC-SGN-022** | Create Account — success | createAccount screen. | 1. Enter first name "Alex". 2. Enter a password. 3. Click "Create Account". | Loading for 800ms. `completeSignIn({ isNew: true })` fires. Modal closes. User signed in as new account. |
| **TC-SGN-023** | Forgot Password — code method | forgotPassword screen. | 1. Select "Verification Code" method (default). 2. Click "Continue". | Loading for 600ms. Transitions to codeEntry screen. |
| **TC-SGN-024** | Forgot Password — magic link method | forgotPassword screen. | 1. Select "Magic Link" method. 2. Click "Continue". | Loading for 600ms. Transitions to magicLink screen showing "Check Your Email" with the entered email address. |
| **TC-SGN-025** | Code Entry — 6-digit input | codeEntry screen. | 1. Type digits one at a time in each of the 6 input boxes. | Each box accepts only a single digit. Focus auto-advances to the next box after entering a digit. Only numeric input accepted (non-digits rejected). |
| **TC-SGN-026** | Code Entry — backspace navigation | codeEntry screen, some digits entered. | 1. Press Backspace in an empty box (e.g., box 3 is empty). | Focus moves to the previous box (box 2). Allows correcting mistakes without clicking. |
| **TC-SGN-027** | Code Entry — paste support | codeEntry screen. | 1. Paste "123456" into any code input. | All 6 boxes populate with the pasted digits. Non-digit characters stripped. Focus lands on the last box. |
| **TC-SGN-028** | Code Entry — incomplete submission | codeEntry screen, only 4 of 6 digits entered. | 1. Click "Verify Code". | Error: "Please enter the full 6-digit code." |
| **TC-SGN-029** | Code Entry — successful verification | codeEntry screen, all 6 digits entered. | 1. Click "Verify Code". | Loading for 600ms. Transitions to newPassword screen. |
| **TC-SGN-030** | Code Entry — resend code | codeEntry screen. | 1. Click "Resend Code" link. | "Resent" confirmation appears briefly (2500ms). Then reverts to normal "Resend Code" link. |
| **TC-SGN-031** | New Password — validation | newPassword screen. | 1. Leave password blank, click "Reset". | Error: "Please enter a new password." 2. Enter password but mismatched confirm. | Error: "Passwords do not match." |
| **TC-SGN-032** | New Password — success | newPassword screen. | 1. Enter matching passwords. 2. Click "Reset Password". | Loading for 600ms. `completeSignIn({ method: 'reset' })` fires. Modal closes. |
| **TC-SGN-033** | Magic Link screen | magicLink screen. | 1. Observe the screen. | Shows "Check Your Email" title, the entered email address, and instructions. "Open Email" or "Resend" options available. |
| **TC-SGN-034** | Rewards account sign-in | Email screen. | 1. Enter a @rewards.com email that matches a rewards account. 2. Complete sign-in. | Signed-in name uses the rewards account's firstName (from `getRewardsAccount()`), not the session persona name. |
| **TC-SGN-035** | Error clearing on input change | Any screen with an error displayed. | 1. Modify the input value. | Error message clears immediately. Red border removed. `aria-invalid` removed. |
| **TC-SGN-036** | Accessibility — error announcement | Error displayed on any screen. | 1. Inspect the error message element. | Error has `role="alert"` and `id="signin-error-msg"`. Input has `aria-describedby="signin-error-msg"`. |
| **TC-SGN-037** | Accessibility — required inputs | Any input field. | 1. Inspect the input element. | `aria-required="true"` present on all form inputs. |
| **TC-SGN-038** | Accessibility — autocomplete hints | Email and password inputs. | 1. Inspect `autoComplete` attribute. | Email input: `autoComplete="username"`, `name="username"`. Password input: `autoComplete="current-password"`, `name="password"`. Enables browser credential autofill. |
| **TC-SGN-039** | Dark mode — input fields | Dark mode active. | 1. Open SignInModal, observe inputs. | Social buttons have `border-gray-600` and `text-gray-200`. Input fields adapt to dark styling. CTA button uses `adaptedCtaColor`. |
| **TC-SGN-040** | Screen ID badges — all screens | Dev mode (showScreenIds=true). | 1. Navigate through all 8 screens. | Each screen shows its unique ScreenID badge: MODAL-SIGNIN-EMAIL, MODAL-SIGNIN-PASSWORD, MODAL-SIGNIN-NOTFOUND, MODAL-SIGNIN-CREATE, MODAL-SIGNIN-FORGOT, MODAL-SIGNIN-CODE, MODAL-SIGNIN-MAGIC, MODAL-SIGNIN-NEWPASS. |
| **TC-SGN-041** | Enter key navigation — email screen | Email screen with valid email. | 1. Press Enter in the email field. | Form submits (equivalent to clicking Continue). |
| **TC-SGN-042** | Enter key navigation — create account | createAccount screen with fields filled. | 1. Press Enter in any field. | Form submits (equivalent to clicking Create Account). |
| **TC-SGN-043** | Brand color in CTA buttons | Sign-in modal open. | 1. Observe CTA buttons across screens. | All primary action buttons use `adaptedCtaColor` background with computed text color (light on dark brands, dark on light brands). |
| **TC-SGN-044** | Patina skin -- font and casing | Active skin with custom font and uppercase casing. | 1. Open SignInModal. | Header titles and section labels render in the skin's font family. Casing follows the skin's tone settings (e.g., uppercase if specified). |

---

## Additional Test Cases -- Display Modes (REQ-SGN-011)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-SGN-045** | Popup mode backdrop | `modalDisplay: 'popup'` | 1. Open sign-in modal. | Dark backdrop overlay behind centered modal. Clicking backdrop closes modal. |
| **TC-SGN-046** | Flyout mode slide-in animation | `modalDisplay: 'flyout'` | 1. Open sign-in modal. | Panel slides in from the right with animation. FlyoutContainer shell used. |
| **TC-SGN-047** | Flyout width on desktop | `modalDisplay: 'flyout'`, desktop viewport | 1. Open sign-in modal. | Panel width is approximately 28vw (default desktopWidth). |
| **TC-SGN-048** | State machine identical in both modes | Both modes | 1. Navigate through email -> password -> forgotPassword -> codeEntry in popup mode. 2. Repeat same flow in flyout mode. | Identical screen transitions, validation, and behavior in both display modes. |

---

## Additional Test Cases -- Dark Mode Details (REQ-SGN-013)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-SGN-049** | Dark mode CTA text contrast (PB) | Dark mode, brand = PB (near-black) | 1. Open sign-in modal. | CTA button uses `DS.darkColors.brandCta` with computed text color ensuring readability. Not invisible near-black on dark background. |
| **TC-SGN-050** | Dark mode CTA text contrast (WS) | Dark mode, brand = WS (red) | 1. Open sign-in modal. | Red CTA button text is white or light-colored for contrast. |
| **TC-SGN-051** | Dark mode CTA text contrast (WE) | Dark mode, brand = WE | 1. Open sign-in modal. | CTA button text readable against brand color on dark background. |
| **TC-SGN-052** | Dark mode social button adaptation | Dark mode, Patina mode | 1. Observe social sign-in buttons. | Social buttons have `border-gray-600` (not white borders) and `text-gray-200` (not dark text). Logos visible. |

---

## Additional Test Cases -- Mobile (REQ-SGN-011)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-SGN-053** | Mobile popup layout | Mobile viewport (375px), popup mode | 1. Open sign-in modal on mobile. | Modal adapts to narrow width. All inputs, buttons, and social buttons usable. No horizontal overflow. |
| **TC-SGN-054** | Mobile flyout layout | Mobile viewport, flyout mode | 1. Open sign-in modal in flyout mode on mobile. | Flyout takes full width on mobile (100vw). All content accessible. |
| **TC-SGN-055** | Mobile code entry digit inputs | Mobile, codeEntry screen | 1. Navigate to code entry screen on mobile. | 6 digit inputs fit within mobile width. Each input is tappable. Auto-advance works on mobile keyboard. |
| **TC-SGN-056** | Mobile keyboard interaction | Mobile, email screen | 1. Tap email input. | Virtual keyboard opens. Form is still visible and scrollable above keyboard. |

---

## Additional Test Cases -- Edge Cases

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-SGN-057** | Rapid social button clicks | Email screen | 1. Click Google button. 2. Immediately click Apple button. | Only first click fires. `anyLoading` guard prevents concurrent sign-in attempts. |
| **TC-SGN-058** | Close and reopen preserves nothing | Modal was on password screen | 1. Navigate to password screen. 2. Close modal. 3. Reopen modal. | Modal opens fresh on email screen. Previous screen state is reset. |
| **TC-SGN-059** | Long first/last name in create account | createAccount screen | 1. Enter a 50-character first name and last name. 2. Create account. | Account creates successfully. Name does not break layout. |
| **TC-SGN-060** | Checkout sign-in gate entry point | Cart page, not signed in | 1. Click "Proceed to Checkout". | CheckoutSignInGate opens (which may use SignInModal). Same screen state machine. |
| **TC-SGN-061** | Brand color changes across brands | Switch brands, open modal | 1. Open sign-in modal for PB (near-black CTA). 2. Close. 3. Switch to WS (red). 4. Reopen. | CTA button color updates to match current brand. |

---

## Additional Test Cases -- Accessibility Deep Dive (REQ-SGN-014)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-SGN-062** | Tab order through email screen | Email screen | 1. Press Tab repeatedly. | Focus moves through: email input, Continue button, social buttons (if visible), close button. Logical order. |
| **TC-SGN-063** | Tab order through password screen | Password screen | 1. Press Tab repeatedly. | Focus moves through: password input, show/hide toggle, Sign In button, Forgot Password link, back arrow. |
| **TC-SGN-064** | Code entry keyboard navigation | codeEntry screen, digits partially entered | 1. Use Tab to navigate between digit fields. 2. Use arrow keys if supported. | Digit inputs are navigable. Backspace moves to previous field. |
| **TC-SGN-065** | Error message announced to screen reader | Error on any screen | 1. Trigger validation error. 2. Check `role="alert"` on error element. | Error message has `role="alert"` so screen readers announce it immediately. |
