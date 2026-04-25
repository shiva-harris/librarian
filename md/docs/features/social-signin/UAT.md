# UAT Script: Social Sign-In (Flyout Version)


> Created: 2026-03-17 | Last updated: 2026-03-29 | v1.0.7.5

**Ticket:** PATINA-010
**Components:** `src/components/checkout/CheckoutSignInGate.jsx`
**Display Mode:** Flyout only (set Modal Display to "Flyout" in Control Panel)

---

## In This Release

### Release Notes

- The **Checkout Sign-In Gate** flyout now offers two social sign-in options alongside email/password: **Continue with Google** and **Continue with Apple**.
- Social sign-in buttons appear on the initial gate screen below the email field, separated by an "OR" divider.
- Clicking a social button initiates a simulated OAuth flow: the button shows a loading spinner with "Signing in..." text, then completes sign-in after ~1 second.
- After successful social sign-in, the user is signed in with their session persona identity and proceeds directly to checkout.
- Social buttons use official platform branding: Google with its four-color "G" logo, Apple with its monochrome apple icon.
- Social sign-in is available in **Patina** styling modes. The Today checkout gate uses a different layout (inline form) without social buttons.

---

## Prerequisites

Before running these tests, configure the following settings in the Control Panel:

| Setting | Value |
|---------|-------|
| Styling Mode | **Patina** |
| Modal Display | **Flyout** |
| Signed In | **Off** (unchecked) |

Load any cart scenario (e.g., "NLA") and ensure items are in the cart before proceeding.

---

## Part 1: Initial Gate Screen — Social Buttons

### Visual Verification

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | **Gate opens as flyout** | 1. With items in cart and signed out, click **CHECKOUT**. | A flyout panel slides in from the right side of the screen. Header shows "Checkout" with an X close button. |
| 1.2 | **Social buttons visible** | 1. Observe the gate flyout content. | Below the email field and CONTINUE button, an "OR" divider separates the social section. Two buttons appear: "Continue with Google" (with Google's four-color G logo) and "Continue with Apple" (with Apple's monochrome logo). |
| 1.3 | **Button styling** | 1. Inspect both social buttons visually. | Both buttons have a white/light background with a 2px gray border. Each has an 18px SVG logo on the left and text on the right. Buttons are full-width within the flyout panel. |
| 1.4 | **Email field pre-populated** | 1. Observe the email field. | The email field is pre-populated with the session persona's email (e.g., `elena.vasquez@example.com` or `sarah.mitchell@example.com`). |
| 1.5 | **OR divider** | 1. Observe the divider between CONTINUE and social buttons. | A horizontal line with centered "OR" text in a muted color separates the email/password section from the social buttons. |

---

## Part 2: Google Sign-In Flow

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | **Click "Continue with Google"** | 1. On the initial gate screen, click **"Continue with Google"**. | The Google button shows a loading spinner and its text changes to "Signing in..." Both social buttons and the CONTINUE button become disabled during loading. |
| 2.2 | **Loading state** | 1. Observe the button during the ~1 second loading period. | A spinning `Loader2` icon replaces the Google logo. The text reads "Signing in..." in a muted color. The other button (Apple) is visually disabled. |
| 2.3 | **Sign-in completes** | 1. Wait for the loading to complete (~1 second). | The flyout closes. The user is now signed in. The checkout page loads with the session persona's saved addresses and payment methods. The masthead shows the signed-in user's name. |
| 2.4 | **User identity after Google sign-in** | 1. After sign-in completes, observe the checkout page. | The user's name appears in the header. The email used is a synthetic Google email: `{firstname}.{lastname}@google.example.com`. Saved addresses and payment cards are available. |

---

## Part 3: Apple Sign-In Flow

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | **Click "Continue with Apple"** | 1. Sign out (Control Panel → uncheck Signed In). <br> 2. Navigate to cart, click CHECKOUT. <br> 3. Click **"Continue with Apple"**. | The Apple button shows a loading spinner and "Signing in..." text. Both social buttons and CONTINUE are disabled. |
| 3.2 | **Sign-in completes** | 1. Wait for loading (~1 second). | The flyout closes. User is signed in with a synthetic Apple email: `{firstname}.{lastname}@apple.example.com`. Checkout loads with full signed-in capabilities. |

---

## Part 4: Social Buttons vs Email Flow Interaction

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | **Email flow does not show social buttons** | 1. On the initial gate, click **CONTINUE** (email flow). | The screen transitions to the "Sign In" password screen. Social buttons (Google/Apple) are **not shown** on this screen — only the password field, "Forgot your password?" link, "Email me a sign-in link" option, and "Continue as Guest" button. |
| 4.2 | **Social buttons only on initial screen** | 1. From the password screen, click the **back arrow** in the flyout header. | The screen returns to the initial gate with email field and social buttons visible again. |
| 4.3 | **Email edit on initial screen** | 1. Clear the pre-populated email and type a different address. <br> 2. Click **"Continue with Google"** (not CONTINUE). | Social sign-in ignores the email field entirely — it uses the session persona's identity regardless of what email is typed. The synthetic Google email is generated from the persona, not the typed email. |

---

## Part 5: Guest Checkout Path

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | **Guest checkout bypasses social** | 1. On the password screen, click **"CONTINUE AS GUEST"**. | The flyout closes. Checkout loads in guest mode with inline address and payment forms (no saved data). The user is not signed in. |
| 5.2 | **Guest email displayed** | 1. After guest checkout, observe the checkout page header. | The page shows "Checking out as {email}" with the email entered on the gate. |

---

## Part 6: Disabled States and Error Handling

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | **Buttons disabled during email loading** | 1. On the initial gate, click **CONTINUE** (email flow). <br> 2. During the ~800ms account lookup, observe the social buttons. | Both "Continue with Google" and "Continue with Apple" buttons are disabled (not clickable, visually dimmed) while the email lookup is in progress. |
| 6.2 | **Buttons disabled during social loading** | 1. Click "Continue with Google". <br> 2. During the ~1s social sign-in, try clicking "Continue with Apple". | The Apple button is disabled and does not respond. Only one social sign-in can be in progress at a time. |
| 6.3 | **No error state for social sign-in** | 1. Click either social button. | Social sign-in always succeeds in the app. There is no error state or failure path for social OAuth (simulated). |

---

## Part 7: Brand Switching

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | **Social buttons across brands** | 1. Switch to **West Elm** in the Control Panel. <br> 2. Sign out, add items, click CHECKOUT. <br> 3. Observe the flyout gate. | Social buttons render identically across all brands. The flyout header uses the brand's UI color, but Google and Apple buttons maintain their standard platform branding regardless of brand. |
| 7.2 | **Mark and Graham (fontScale)** | 1. Switch to **Mark and Graham**. <br> 2. Repeat the checkout flow. | The gate text and buttons scale up proportionally (MG uses fontScale 1.22x). Social button text and layout remain readable and properly sized. |

---

## Part 8: Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 8.1 | **Dark mode gate** | 1. Enable **Dark Mode** (Control Panel or Ctrl+Shift+M). <br> 2. Open the checkout gate flyout. | The flyout background adapts to the dark palette. Social button borders and text adapt for dark surfaces. The Google logo retains its four-color branding. The Apple logo uses `currentColor` (adapts to light text). |
| 8.2 | **OR divider in dark mode** | 1. Observe the "OR" text and divider line. | The divider line and "OR" text use muted dark-mode colors (not invisible on the dark background). |

---

## Part 9: Close and Dismiss Behavior

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 9.1 | **Close via X button** | 1. On the initial gate with social buttons, click the **X** in the flyout header. | The flyout closes. The user remains on the cart page, still signed out. No checkout navigation occurs. |
| 9.2 | **Close during social loading** | 1. Click "Continue with Google". <br> 2. Immediately click the **X** button before sign-in completes. | The flyout closes and the social sign-in is cancelled. The user remains signed out on the cart page. |
| 9.3 | **Reopen after close** | 1. Close the gate flyout. <br> 2. Click CHECKOUT again. | The gate reopens fresh on the initial screen with email field and social buttons. No stale state from the previous session. |

---

## Part 10: Screen ID Badges

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 10.1 | **Initial gate screen ID** | 1. Enable **Show Screen IDs** in the Control Panel. <br> 2. Open the checkout gate flyout. | Screen ID badge shows **`MODAL-CHECKOUT-GATE`** on the initial screen with social buttons. |
| 10.2 | **Password screen ID** | 1. Click CONTINUE to go to the password screen. | Screen ID badge changes to **`MODAL-CHECKOUT-GATE-PASSWORD`**. |

---

## Test Summary

| Section | Test Cases | Coverage |
|---------|-----------|----------|
| Initial gate — social buttons | 5 | Visual layout, button styling, pre-populated email |
| Google sign-in flow | 4 | Click, loading state, completion, identity |
| Apple sign-in flow | 2 | Click, completion |
| Social vs email interaction | 3 | Social only on initial screen, back navigation, email independence |
| Guest checkout path | 2 | Guest bypass, email display |
| Disabled states | 3 | Mutual exclusion, concurrent prevention |
| Brand switching | 2 | Cross-brand rendering, fontScale |
| Dark mode | 2 | Color adaptation, divider visibility |
| Close and dismiss | 3 | X button, cancel during loading, fresh reopen |
| Screen ID badges | 2 | Initial and password screen IDs |
| **Total** | **28** | |
