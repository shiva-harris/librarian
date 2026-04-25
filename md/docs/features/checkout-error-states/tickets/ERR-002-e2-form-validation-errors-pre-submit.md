# ERR-002: E2: Form Validation Errors (Pre-Submit)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | ERR-002 |
| **Title** | E2: Form Validation Errors (Pre-Submit) |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P0 |
| **Status** | Done |

## Description

These fire when the customer tries to submit a form with missing or invalid data. They should fire on the "Continue" / "Save" / "Place Order" button click, NOT on keystroke or blur.

**E2.1 — Required Fields Empty** pink background tint, red border — ALL invalid fields highlighted simultaneously focus it. Subtitle: "We need your {field name} to continue." Only shows the next error after the current one is fixed. Progressive, not punitive.

**E2.2 — Invalid ZIP Code**

**E2.3 — Invalid Phone Number**

## Acceptance Criteria

- [x] Trigger: any required field is empty on form submission
- [x] Fields: Full Name, Address, City, State, ZIP, Phone, Email (guest)
- [x] Display (Current): red text above each empty field ("Please enter your Full Name"),
- [x] Display (Patina): warm amber highlight on the FIRST invalid field only, scroll to it,
- [x] Note: "Apt, Suite, Building" is always optional
- [x] Trigger: ZIP contains letters, or is not 5 or 9 (ZIP+4) digits
- [x] Message (Current): "Please enter a valid ZIP code"
- [x] Message (Patina): "ZIP codes are 5 digits (or 9 with the extension)."
- [x] Trigger: phone is not 10 digits
- [x] Message (Current): "Please enter a valid phone number"
- [x] Message (Patina): "We need a 10-digit phone number for delivery updates."
- [x] Trigger: email doesn't match basic email pattern (no @, no domain)
- [x] Message (Current): "Please enter a valid email address"
- [x] Message (Patina): "We'll send your order confirmation here — make sure it's right."
- [x] Trigger: card number fails Luhn check or is wrong length
- [x] Message (Current): "Please enter a valid card number"
- [x] Message (Patina): "That card number doesn't look right — double-check it?"

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/err-002-e2-form-validation-errors-pre-submit.png)
![Dark mode](../screenshots/err-002-e2-form-validation-errors-pre-submit-dark.png)
![Mobile](../screenshots/err-002-e2-form-validation-errors-pre-submit-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
