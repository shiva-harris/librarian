# ERR-003: E3: Gift Card / Reward Certificate Errors

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | ERR-003 |
| **Title** | E3: Gift Card / Reward Certificate Errors |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P1 |
| **Status** | Done |

## Description

**E3.1 — Gift Card Insufficient Balance** in the partial-payment flow, but worth showing the messaging) to your other payment method."

**E3.2 — Invalid Gift Card Number** Check the back of the card?"

**E3.3 — Gift Card Already Redeemed / Zero Balance**

## Acceptance Criteria

- [x] Trigger: applied gift card balance is less than order total (already handled
- [x] Message: "This gift card has a $50 balance. The remaining $450 will be charged
- [x] Not really an error — more of an informational callout
- [x] Trigger: card number doesn't match expected format
- [x] Message (Current): "Invalid gift card number"
- [x] Message (Patina): "That number doesn't look like a gift card or reward certificate.
- [x] Trigger: simulated — card number recognized but balance is $0
- [x] Message (Current): "This gift card has a $0 balance"
- [x] Message (Patina): "This card has already been fully redeemed. Try a different one?"

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/err-003-e3-gift-card-reward-certificate-errors.png)
![Dark mode](../screenshots/err-003-e3-gift-card-reward-certificate-errors-dark.png)
![Mobile](../screenshots/err-003-e3-gift-card-reward-certificate-errors-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
