# ERR-001: E1: Payment Errors (Place Order)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | ERR-001 |
| **Title** | E1: Payment Errors (Place Order) |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P0 |
| **Status** | Done |

## Description

These fire when the customer clicks Place Order and the payment processor returns an error.

**E1.1 — Card Declined** card, or give your bank a quick call." link emphasized

**E1.2 — Card Expired** but guest-entered cards can still be expired

**E1.3 — CVV/CVN Mismatch** on the back of your card."

## Acceptance Criteria

- [x] Trigger: `simulateDecline: true` setting, or promo code `DECLINE`
- [x] Message (Current): "Your payment was declined. Please try a different payment method."
- [x] Message (Patina): "This payment didn't go through — it happens. Try a different
- [x] Recovery: Customer stays on checkout, payment section highlighted, "Change Payment"
- [x] The page should scroll to the payment section
- [x] Trigger: customer uses a card with expiry in the past (guest checkout manual entry)
- [x] Message (Current): "This card has expired. Please use a different card."
- [x] Message (Patina): "This card expired in {month/year}. Choose another card to continue."
- [x] Recovery: payment section highlighted, card form focused on expiry field
- [x] Note: saved expired cards should already be filtered from the payment modal,
- [x] Trigger: `simulateCvvError: true` setting
- [x] Message (Current): "The security code you entered doesn't match. Please re-enter your CVV."
- [x] Message (Patina): "The security code didn't match — double-check the 3-digit number
- [x] Recovery: CVV field cleared and focused
- [x] Trigger: `simulateInsufficientFunds: true` setting
- [x] Message (Current): "Your payment could not be processed. Insufficient funds."
- [x] Message (Patina): "This card doesn't have enough available balance for this order.
- [x] Recovery: payment section highlighted, split payment link emphasized
- [x] Trigger: billing zip doesn't match issuer records (simulated randomly or via setting)
- [x] Message (Current): "The billing ZIP code doesn't match your card on file."
- [x] Message (Patina): "Your billing ZIP code doesn't match what your bank has. Update
- [x] Recovery: billing address section focused

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/err-001-e1-payment-errors-place-order.png)
![Dark mode](../screenshots/err-001-e1-payment-errors-place-order-dark.png)
![Mobile](../screenshots/err-001-e1-payment-errors-place-order-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
