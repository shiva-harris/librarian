# Post-Purchase Account Creation — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Complete a guest checkout flow to reach the confirmation page.
- For signed-in comparison: complete checkout while signed in.

---

## Test Cases

### 1. Visibility — Guest Orders

1.1. Complete checkout as a guest (do not sign in). On the confirmation page, verify the
"Create an Account" section is visible.

1.2. Verify the email field is pre-filled with the email used during guest checkout.

1.3. Verify the email field is read-only (cannot be edited).

### 2. Visibility — Signed-In Orders

2.1. Sign in as a regular user. Complete checkout. On the confirmation page, verify the
account creation section is NOT visible.

2.2. Sign in as a B2B account. Complete checkout. Verify the section is NOT visible.

2.3. Sign in as an associate. Complete checkout. Verify the section is NOT visible.

### 3. Password Entry

3.1. On the guest confirmation page, click into the password field. Verify password
requirements are displayed (length, complexity hints).

3.2. Enter a password that meets the requirements. Verify the field accepts input normally.

### 4. Account Creation Flow

4.1. Enter a valid password and click "Create Account". Verify the section transitions to
a loading state (`creating`).

4.2. Verify the section transitions to the success state (`created`) showing "Account
created" confirmation text.

4.3. Verify the section collapses or simplifies after success (no longer showing the form).

### 5. Global State Update

5.1. After successful account creation, verify the app recognizes the user as signed in
(e.g., account icon in the masthead updates, sign-in prompts no longer appear).

### 6. Layout

6.1. Verify the account creation section appears in the correct position on the
confirmation page (alongside order details, not blocking them).

6.2. Verify the section is visually balanced with the print button and other confirmation
elements.

### 7. Dark Mode

7.1. Enable dark mode. Complete guest checkout. On the confirmation page, verify:
- Password input has dark background (#1e1b18) and light text (#f5f0eb).
- Input border is warm gray (#3a3533).
- "Create Account" button uses `getDarkBrandColor()` for the background.
- Success state text is readable on the dark surface.
- Password requirements text uses muted dark mode colors.

### 8. Mobile

8.1. Enable Device Preview (375px). Complete guest checkout. On the confirmation page,
verify:
- Account creation form renders full-width.
- Input fields stack vertically.
- "Create Account" button is full-width and meets 44x44px touch target.
- The section appears below the order summary (column reflow on mobile).

### 9. Atelier Patinas

9.1. Switch to an Atelier patina (e.g., Galleria). Complete guest checkout. Verify the
account creation section inherits the patina's visual identity (font, colors, dark mode
if applicable).

9.2. Switch to a dark patina (e.g., Neon). Complete guest checkout. Verify the form
renders correctly on the dark surface.

### 10. Edge Cases

10.1. Complete guest checkout. On the confirmation page, do NOT create an account. Navigate
away (if possible). Return to confirmation. Verify the account creation section is still
visible in `idle` state.

10.2. Complete guest checkout. Create an account successfully. Verify the section cannot be
used again (no duplicate account creation).
