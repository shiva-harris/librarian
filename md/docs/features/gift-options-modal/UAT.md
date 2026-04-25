# Gift Options Modal — UAT Test Plan

> Created: 2026-03-29 | v1.0.7.7

## Prerequisites

- Cart loaded with mixed items (use "Living Room" preset for furniture + ship-to-home mix).
- Add a gift card via Cart Builder Custom mode to test ineligibility.
- Navigate to checkout page.

---

## Test Cases

### 1. Modal Open / Close

1.1. Open the Gift Options modal from checkout (button or card depending on `giftOptionsDisplay` setting).
Verify the modal renders with all gift-eligible items listed, each with a 60x60 thumbnail.

1.2. Press Escape. Verify the modal closes without saving changes.

1.3. Reopen the modal. Click CANCEL. Verify the modal closes without saving.

1.4. Verify focus trap: Tab through all interactive elements. After the last element,
focus should cycle back to the first. Shift+Tab reverses the cycle.

### 2. Per-Item Gift Checkbox

2.1. Check "This is a gift" on an eligible item. Verify the checkbox fill uses the active
brand color.

2.2. Verify the gift wrap toggle ($9.50) appears only after the gift checkbox is checked.

2.3. Uncheck "This is a gift". Verify the gift wrap toggle disappears and any wrap
selection is cleared.

2.4. Mark multiple items as gifts. Verify the footer count updates (e.g., "3 items marked
as gifts").

### 3. Gift Wrap Pricing

3.1. Check gift wrap on one item. Verify the footer shows "$9.50 gift wrap".

3.2. Check gift wrap on three items. Verify the footer shows "$28.50 gift wrap".

3.3. Uncheck one wrap. Verify the total decreases by $9.50.

3.4. Uncheck "This is a gift" on a wrapped item. Verify the wrap is also removed and the
total updates.

### 4. Gift Message

4.1. Type a message in the gift message textarea. Verify the character counter updates in
real time (e.g., "45/250").

4.2. Type exactly 250 characters. Verify the counter shows "250/250" and no additional
input is accepted.

4.3. Clear the message. Verify the counter resets to "0/250".

4.4. Save with a message. Reopen the modal. Verify the message persists.

### 5. Email Notification

5.1. Toggle "Send Gift Notification Email" on. Verify the email input appears.

5.2. Enter a valid email (e.g., `recipient@example.com`). Click SAVE GIFT OPTIONS.
Verify the modal saves successfully.

5.3. Toggle on, leave email blank, click SAVE. Verify error: "Email address is required".

5.4. Enter an invalid email (e.g., `not-an-email`). Click SAVE. Verify error: "Please
enter a valid email address".

5.5. After seeing an error, type a valid email. Verify the error clears on input change.

5.6. Verify the error message has `role="alert"` for screen reader announcement.

### 6. Ineligible Items

6.1. Add a gift card to the cart. Open the Gift Options modal. Verify the gift card
appears in the "Ineligible Items" section with reason "Gift cards".

6.2. Add a White Glove furniture item. Verify it appears as ineligible with reason
"White Glove / furniture delivery".

6.3. Verify ineligible items have no checkbox or wrap toggle.

### 7. Save Flow

7.1. Mark two items as gifts, add wrap to one, write a message, toggle email on with a
valid address. Click SAVE GIFT OPTIONS. Verify all state persists on the checkout page.

7.2. Reopen the modal. Verify all previously saved selections are pre-populated.

### 8. Dark Mode

8.1. Enable dark mode (Ctrl+Shift+M in Patina). Open the Gift Options modal. Verify:
- Modal background is dark (#2e2a27 surface).
- Textarea background is dark.
- Email input background is dark.
- Brand-colored checkboxes use `adaptedUiColor`.

### 9. Mobile

9.1. Enable Device Preview (mobile, 375px). Open the Gift Options modal. Verify:
- Modal renders full-screen with `slideInUp` animation.
- Gift wrapping options are single-column.
- Textarea fills the viewport width.
- All buttons are tappable (44x44px minimum).

### 10. Brand Switching

10.1. Switch to PB. Open the modal. Verify checkboxes use PB's near-black brand color.

10.2. Switch to WS. Verify checkboxes use WS red.

10.3. Switch to WE. Verify checkboxes use WE dark gray.
