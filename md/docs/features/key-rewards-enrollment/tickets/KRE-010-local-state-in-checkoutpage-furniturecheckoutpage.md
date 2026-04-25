# KRE-010: Local State (in CheckoutPage / FurnitureCheckoutPage)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | KRE-010 |
| **Title** | Local State (in CheckoutPage / FurnitureCheckoutPage) |
| **Epic / Theme** | Loyalty & Rewards |
| **Priority** | P1 |
| **Status** | Done |

## Description

const [rewardsEnrollment, setRewardsEnrollment] = useState({ optedIn: true,           // Pre-checked by default phone: billingPhone,     // Pre-populated from billing address isEnrolled: false,       // True if phone matches existing account showChangePhone: false,  // Expanded state for "use different number" altPhone: '',            // Alternative phone number if changing });

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/kre-010-local-state-in-checkoutpage-furniturecheckoutpage.png)
![Dark mode](../screenshots/kre-010-local-state-in-checkoutpage-furniturecheckoutpage-dark.png)
![Mobile](../screenshots/kre-010-local-state-in-checkoutpage-furniturecheckoutpage-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
