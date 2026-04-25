# Checkout Error States — Requirements


> Created: 2026-03-20 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Simulated error states across the checkout funnel
**Status:** Implemented
**Date:** Mar 20, 2026

---

## Overview

Checkout has many failure modes that customers encounter regularly. Today,
The app only simulates one error (server 500 crash via `simulateServerError`).
This feature adds realistic simulation of common checkout errors so we can
demo the customer experience of failures — and show how Patina handles them
with warmth instead of cold system messages.

Each error state needs two treatments:
- **Today:** matches production — functional, direct, red-tinted
- **Patina:** warm, empathetic, premium — errors feel like a helpful nudge,
  not a punishment

## Error Categories

### E1: Payment Errors (Place Order)

These fire when the customer clicks Place Order and the payment processor
returns an error.

**E1.1 — Card Declined**
- Trigger: `simulateDecline: true` setting, or promo code `DECLINE`
- Message (Current): "Your payment was declined. Please try a different payment method."
- Message (Patina): "This payment didn't go through — it happens. Try a different
  card, or give your bank a quick call."
- Recovery: Customer stays on checkout, payment section highlighted, "Change Payment"
  link emphasized
- The page should scroll to the payment section

**E1.2 — Card Expired**
- Trigger: customer uses a card with expiry in the past (guest checkout manual entry)
- Message (Current): "This card has expired. Please use a different card."
- Message (Patina): "This card expired in {month/year}. Choose another card to continue."
- Recovery: payment section highlighted, card form focused on expiry field
- Note: saved expired cards should already be filtered from the payment modal,
  but guest-entered cards can still be expired

**E1.3 — CVV/CVN Mismatch**
- Trigger: `simulateCvvError: true` setting
- Message (Current): "The security code you entered doesn't match. Please re-enter your CVV."
- Message (Patina): "The security code didn't match — double-check the 3-digit number
  on the back of your card."
- Recovery: CVV field cleared and focused

**E1.4 — Insufficient Funds**
- Trigger: `simulateInsufficientFunds: true` setting
- Message (Current): "Your payment could not be processed. Insufficient funds."
- Message (Patina): "This card doesn't have enough available balance for this order.
  Try a different card, or split your payment across two cards."
- Recovery: payment section highlighted, split payment link emphasized

**E1.5 — Billing ZIP Mismatch**
- Trigger: billing zip doesn't match issuer records (simulated randomly or via setting)
- Message (Current): "The billing ZIP code doesn't match your card on file."
- Message (Patina): "Your billing ZIP code doesn't match what your bank has. Update
  it below, or try a different card."
- Recovery: billing address section focused

### E2: Form Validation Errors (Pre-Submit)

These fire when the customer tries to submit a form with missing or invalid data.
They should fire on the "Continue" / "Save" / "Place Order" button click, NOT on
keystroke or blur.

**E2.1 — Required Fields Empty**
- Trigger: any required field is empty on form submission
- Fields: Full Name, Address, City, State, ZIP, Phone, Email (guest)
- Display (Current): red text above each empty field ("Please enter your Full Name"),
  pink background tint, red border — ALL invalid fields highlighted simultaneously
- Display (Patina): warm amber highlight on the FIRST invalid field only, scroll to it,
  focus it. Subtitle: "We need your {field name} to continue." Only shows the next
  error after the current one is fixed. Progressive, not punitive.
- Note: "Apt, Suite, Building" is always optional

**E2.2 — Invalid ZIP Code**
- Trigger: ZIP contains letters, or is not 5 or 9 (ZIP+4) digits
- Message (Current): "Please enter a valid ZIP code"
- Message (Patina): "ZIP codes are 5 digits (or 9 with the extension)."

**E2.3 — Invalid Phone Number**
- Trigger: phone is not 10 digits
- Message (Current): "Please enter a valid phone number"
- Message (Patina): "We need a 10-digit phone number for delivery updates."

**E2.4 — Invalid Email (Guest)**
- Trigger: email doesn't match basic email pattern (no @, no domain)
- Message (Current): "Please enter a valid email address"
- Message (Patina): "We'll send your order confirmation here — make sure it's right."

**E2.5 — Invalid Card Number (Guest)**
- Trigger: card number fails Luhn check or is wrong length
- Message (Current): "Please enter a valid card number"
- Message (Patina): "That card number doesn't look right — double-check it?"

### E3: Gift Card / Reward Certificate Errors

**E3.1 — Gift Card Insufficient Balance**
- Trigger: applied gift card balance is less than order total (already handled
  in the partial-payment flow, but worth showing the messaging)
- Message: "This gift card has a $50 balance. The remaining $450 will be charged
  to your other payment method."
- Not really an error — more of an informational callout

**E3.2 — Invalid Gift Card Number**
- Trigger: card number doesn't match expected format
- Message (Current): "Invalid gift card number"
- Message (Patina): "That number doesn't look like a gift card or reward certificate.
  Check the back of the card?"

**E3.3 — Gift Card Already Redeemed / Zero Balance**
- Trigger: simulated — card number recognized but balance is $0
- Message (Current): "This gift card has a $0 balance"
- Message (Patina): "This card has already been fully redeemed. Try a different one?"

### E4: Inventory Errors (Place Order)

**E4.1 — Item Went Out of Stock**
- Trigger: simulated — items go OOS between checkout page load and Place Order
- Behavior: triggers the existing NLA flyout system
- This is NOT a new error display — it reuses the existing flyout infrastructure
- The trigger point is new: on Place Order click, check inventory, show flyout
  if items are unavailable

**E4.2 — Quantity Exceeds Available Stock**
- Trigger: customer changes qty in checkout, new qty exceeds available inventory
- Behavior: inline error below qty field: "Only {n} available"
- Patina: "We only have {n} of these left — want to continue with {n}?"

### E5: Session / System Errors

**E5.1 — Server Error (500)** — ALREADY IMPLEMENTED via `simulateServerError`

**E5.2 — Session Timeout**
- Trigger: `simulateSessionTimeout: true` setting
- Message: "Your session has expired. Don't worry — your cart is saved."
- Recovery: "Sign back in" button → sign-in modal → returns to checkout with
  cart intact
- Patina tone: reassuring, not alarming

**E5.3 — Duplicate Order Prevention**
- Trigger: customer clicks Place Order while it's already processing
- Behavior: button is already disabled during processing (spinner shown)
- If somehow a second click gets through: "Hold on — we're still processing
  your first order. Give it a moment."

## Control Panel

### Simulation Toggles
All error simulations should be toggleable in the Control Panel under a new
"Error Simulation" section in Checkout Page:

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `simulateServerError` | boolean | false | (existing) 500 crash on Place Order |
| `simulateDecline` | boolean | false | Card declined on Place Order |
| `simulateCvvError` | boolean | false | CVV mismatch on Place Order |
| `simulateInsufficientFunds` | boolean | false | Insufficient funds on Place Order |
| `simulateSessionTimeout` | boolean | false | Session expired overlay |

Form validation errors (E2) don't need toggles — they fire naturally when
fields are empty or invalid.

## Error Display Patterns

### Today
- Red border on affected field(s)
- Red error text above the field: "Please enter your {field}"
- Pink/red background tint on the field
- All errors shown simultaneously
- Error banner at top for payment errors: red background, white text

### Patina
- Warm amber/stone tones instead of red
- Progressive disclosure: one error at a time, scroll to it, focus it
- Conversational copy: "We need your..." not "Please enter your..."
- No wall of red shame
- Payment errors: warm modal or inline message with empathetic copy,
  clear recovery action
- Errors feel like a concierge helping, not a system blocking

### Dark Mode (Patina only)
- Error highlights: warm amber (`#d97706`) on dark backgrounds
- Error text: `#f5f0eb` on dark, not red
- Field highlights: subtle amber border, not red tint
- Contrast: all error text must pass WCAG AA (4.5:1)

## Integration Points

- Guest checkout inline forms (InlineAddressForm, InlinePaymentForm)
- Signed-in address book submission
- Payment method selection + Place Order
- Gift card / reward certificate entry
- Furniture checkout (same error patterns)
- Both styling modes + dark mode
