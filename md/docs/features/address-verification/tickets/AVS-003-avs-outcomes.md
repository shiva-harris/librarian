# AVS-003: AVS outcomes

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | AVS-003 |
| **Title** | AVS outcomes |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P1 |
| **Status** | Done |

## Description

**Match found (no modal):** Address verified successfully. Proceed silently.

**Close match (modal — flavor 1):** standardized street suffix (St → Street), city spelling

**Not found (modal — flavor 2):** or continue with your originally entered address."

## Acceptance Criteria

- [x] Headline: "Verify Your Address"
- [x] Body: "We were not able to verify your address, but found a close match."
- [x] Shows two cards side by side:
- [x] Left: "As entered" — the customer's original input
- [x] Right: "Suggested" — the AVS-corrected version
- [x] Corrections typically include: proper casing, corrected zip code,
- [x] Buttons: "Use as entered" (secondary) / "Use suggested" (primary, brand CTA)
- [x] Only ever ONE suggested address (no multiple suggestions)
- [x] Headline: "Verify Your Address"
- [x] Body: "We were not able to verify your address. You may edit your address
- [x] Shows the entered address
- [x] Buttons: "Use as entered" (secondary) / "Edit" (primary, brand CTA)
- [x] "Edit" dismisses the modal and returns focus to the address form
- [x] "Use as entered" accepts the unverified address and proceeds

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/avs-003-avs-outcomes.png)
![Dark mode](../screenshots/avs-003-avs-outcomes-dark.png)
![Mobile](../screenshots/avs-003-avs-outcomes-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
