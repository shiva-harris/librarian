# UAT Script: Checkout Error States


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Simulated error states across the checkout funnel
**Initial Pilot Brand:** TBD (single brand rollout, then expansion to remaining brands)

---

## In This Release

### Release Notes

- Patina now simulates common checkout error states so the customer experience of failures can be demonstrated alongside recovery paths.
- **Payment errors** (card declined, CVV mismatch, insufficient funds) fire when the customer clicks Place Order, controlled by simulation toggles in the Control Panel.
- **Form validation errors** fire naturally when required fields are empty or invalid on form submission (no toggle needed).
- **Session timeout** simulates an expired session with a reassuring recovery flow.
- **Duplicate order prevention** shows a toast when Place Order is clicked while already processing.
- Each error has two copy treatments: **Today** (functional, direct, red-tinted) and **Patina** (warm, empathetic, premium).
- Dark mode (Patina only) uses warm amber highlights instead of red, with all error text passing WCAG AA contrast.

---

## User Scenarios: Card Declined (E1.1)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Card declined — Today** | 1. Set styling mode to "Today". <br> 2. Enable `simulateDecline` in the Control Panel (or enter promo code `DECLINE`). <br> 3. Fill in checkout with valid address and payment. <br> 4. Click Place Order. <br> 5. Verify an error message appears: "Your payment was declined. Please try a different payment method." <br> 6. Verify the page scrolls to the payment section. <br> 7. Verify the payment section is highlighted with a red border/tint. <br> 8. Verify the "Change Payment" link is emphasized/visible. <br> 9. Verify the customer stays on the checkout page (not redirected). | |
| **Card declined — Patina** | 1. Set styling mode to "Patina". <br> 2. Enable `simulateDecline` in the Control Panel. <br> 3. Click Place Order. <br> 4. Verify the error message uses warm, empathetic copy: "This payment didn't go through — it happens. Try a different card, or give your bank a quick call." <br> 5. Verify warm amber/stone tones are used instead of red. <br> 6. Verify the page scrolls to the payment section. <br> 7. Verify the "Change Payment" link is clearly actionable. | |
| **Card declined — Recovery** | 1. Trigger a card declined error. <br> 2. Click "Change Payment" or the payment section edit control. <br> 3. Select or enter a different payment method. <br> 4. Click Place Order again. <br> 5. Verify the error clears and the order processes normally (assuming `simulateDecline` is now off or the new card succeeds). | |

---

## User Scenarios: CVV Mismatch (E1.3)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **CVV mismatch — Today** | 1. Set styling mode to "Today". <br> 2. Enable `simulateCvvError` in the Control Panel. <br> 3. Click Place Order. <br> 4. Verify error message: "The security code you entered doesn't match. Please re-enter your CVV." <br> 5. Verify the CVV field is cleared and focused. <br> 6. Verify red error styling on the CVV field. | |
| **CVV mismatch — Patina** | 1. Set styling mode to "Patina". <br> 2. Enable `simulateCvvError`. <br> 3. Click Place Order. <br> 4. Verify warm copy: "The security code didn't match — double-check the 3-digit number on the back of your card." <br> 5. Verify amber highlights instead of red. <br> 6. Verify the CVV field is cleared and focused. | |

---

## User Scenarios: Insufficient Funds (E1.4)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Insufficient funds — Today** | 1. Set styling mode to "Today". <br> 2. Enable `simulateInsufficientFunds` in the Control Panel. <br> 3. Click Place Order. <br> 4. Verify error message: "Your payment could not be processed. Insufficient funds." <br> 5. Verify the payment section is highlighted. | |
| **Insufficient funds — Patina** | 1. Set styling mode to "Patina". <br> 2. Enable `simulateInsufficientFunds`. <br> 3. Click Place Order. <br> 4. Verify warm copy: "This card doesn't have enough available balance for this order. Try a different card, or split your payment across two cards." <br> 5. Verify the split payment link is emphasized as a recovery action. | |

---

## User Scenarios: Session Timeout (E5.2)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Session timeout — Overlay** | 1. Enable `simulateSessionTimeout` in the Control Panel. <br> 2. Navigate to checkout. <br> 3. Observe the session timeout overlay appears. <br> 4. Verify the message: "Your session has expired. Don't worry — your cart is saved." <br> 5. Verify a "Sign back in" button is displayed. <br> 6. Click "Sign back in". <br> 7. Verify the sign-in modal opens. <br> 8. Sign in with any persona. <br> 9. Verify checkout returns with the cart intact — no items lost. | |
| **Session timeout — Patina tone** | 1. Set styling mode to "Patina" and enable `simulateSessionTimeout`. <br> 2. Verify the timeout overlay uses reassuring, warm language (not alarming system-error styling). <br> 3. Verify the visual treatment feels calm and premium, not like a crash screen. | |

---

## User Scenarios: Duplicate Order Prevention (E5.3)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Duplicate click prevention** | 1. Navigate to checkout with a valid cart, address, and payment. <br> 2. Click Place Order. <br> 3. Observe the Place Order button becomes disabled and shows a processing spinner. <br> 4. Verify the button cannot be clicked again while processing. | |
| **Duplicate order toast** | 1. If a second click somehow gets through (or is simulated), verify a toast notification appears: "Hold on — we're still processing your first order. Give it a moment." <br> 2. Verify the toast auto-dismisses after a few seconds. <br> 3. Verify no duplicate order is created. | |

---

## User Scenarios: Form Validation Errors (E2)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Empty required fields — Today** | 1. Set styling mode to "Today". <br> 2. Navigate to guest checkout. <br> 3. Leave all required fields empty (Full Name, Address, City, State, ZIP, Phone, Email). <br> 4. Click Continue / Save. <br> 5. Verify ALL invalid fields are highlighted simultaneously: red border, red error text above each field ("Please enter your Full Name", etc.), pink/red background tint. <br> 6. Verify the Apt/Suite field does NOT show an error (it is optional). | |
| **Empty required fields — Patina (progressive)** | 1. Set styling mode to "Patina". <br> 2. Navigate to guest checkout. <br> 3. Leave multiple required fields empty. <br> 4. Click Continue / Save. <br> 5. Verify only the FIRST invalid field is highlighted with warm amber. <br> 6. Verify the page scrolls to and focuses that field. <br> 7. Verify conversational copy: "We need your full name to continue." <br> 8. Fill in the first field and resubmit. <br> 9. Verify the next error appears progressively. | |
| **Invalid ZIP — letters** | 1. Enter "ABCDE" in the ZIP field with other fields valid. <br> 2. Submit. <br> 3. Today: "Please enter a valid ZIP code". <br> 4. Patina: "ZIP codes are 5 digits (or 9 with the extension)." | |
| **Invalid phone — too short** | 1. Enter "555" in the phone field with other fields valid. <br> 2. Submit. <br> 3. Today: "Please enter a valid phone number". <br> 4. Patina: "We need a 10-digit phone number for delivery updates." | |
| **Invalid email — guest** | 1. In guest checkout, enter "notanemail" in the email field. <br> 2. Submit. <br> 3. Today: "Please enter a valid email address". <br> 4. Patina: "We'll send your order confirmation here — make sure it's right." | |
| **Invalid card number — guest** | 1. In guest checkout inline payment form, enter "1234567890" (fails Luhn check). <br> 2. Submit. <br> 3. Today: "Please enter a valid card number". <br> 4. Patina: "That card number doesn't look right — double-check it?" | |

---

## User Scenarios: Scroll-to-Error Behavior

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Scroll to payment error** | 1. Trigger any payment error (declined, CVV, insufficient funds). <br> 2. Verify the page smoothly scrolls to the payment section so the error is visible without manual scrolling. | |
| **Scroll to first field error Patina** | 1. In Patina mode, trigger a validation error where the first invalid field is below the fold. <br> 2. Verify the page scrolls to bring the highlighted field into view. <br> 3. Verify the field receives keyboard focus. | |

---

## User Scenarios: Dismiss and Recovery

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Dismiss payment error** | 1. Trigger a payment error (e.g., card declined). <br> 2. Verify a dismiss button or close control exists on the error message (if applicable). <br> 3. Click dismiss. <br> 4. Verify the error message clears but the payment section remains editable. | |
| **Recovery after CVV error** | 1. Trigger a CVV mismatch error. <br> 2. Verify the CVV field is cleared and focused. <br> 3. Re-enter the CVV. <br> 4. Click Place Order again. <br> 5. Verify the error clears and the order processes (if `simulateCvvError` is now off). | |
| **Recovery after insufficient funds** | 1. Trigger an insufficient funds error. <br> 2. Click the split payment link (if emphasized in the error). <br> 3. Verify the split payment UI opens. <br> 4. Configure a split across two cards. <br> 5. Verify the error clears when the payment method changes. | |

---

## User Scenarios: Styling Modes

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Today — Error banner** | 1. Set styling mode to "Today". <br> 2. Trigger a payment error. <br> 3. Verify the error displays as a red-background banner with white text at the top of the payment section. <br> 4. Verify flat styling: no rounded corners, no shadows. | |
| **Patina — Warm error styling** | 1. Set styling mode to "Patina". <br> 2. Trigger a payment error. <br> 3. Verify warm amber/stone tones instead of red. <br> 4. Verify conversational copy tone. <br> 5. Verify the error feels like a concierge helping, not a system blocking. | |
| **Dark mode — Error display (Patina only)** | 1. Set styling mode to "Patina" and enable dark mode. <br> 2. Trigger a payment error. <br> 3. Verify error highlights use warm amber (`#d97706`) on dark backgrounds. <br> 4. Verify error text uses `#f5f0eb` (not red) and passes WCAG AA contrast (4.5:1). <br> 5. Verify subtle amber border on affected fields (not red tint). | |
| **Dark mode — Form validation (Patina only)** | 1. Set styling mode to "Patina" and enable dark mode. <br> 2. Trigger form validation errors. <br> 3. Verify amber field borders and warm error text are legible against dark backgrounds. <br> 4. Verify WCAG AA contrast on all error-related text. | |

---

## User Scenarios: Furniture Checkout

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Payment error on furniture checkout** | 1. Set styling mode to "Patina". <br> 2. Load a cart with White Glove delivery items (triggers furniture checkout). <br> 3. Enable `simulateDecline` in the Control Panel. <br> 4. Complete checkout and click Place Order. <br> 5. Verify the card declined error renders correctly within the furniture checkout layout. <br> 6. Verify warm Patina copy and recovery actions. | |
| **Form validation on furniture checkout** | 1. In the furniture checkout, leave required address fields empty. <br> 2. Submit the address form. <br> 3. Verify progressive validation (Patina mode) or simultaneous errors (Today) work correctly within the furniture checkout layout. | |
