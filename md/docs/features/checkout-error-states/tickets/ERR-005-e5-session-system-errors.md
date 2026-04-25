# ERR-005: E5: Session / System Errors

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | ERR-005 |
| **Title** | E5: Session / System Errors |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P1 |
| **Status** | Done |

## Description

**E5.1 — Server Error (500)** — ALREADY IMPLEMENTED via `simulateServerError`

**E5.2 — Session Timeout** cart intact

**E5.3 — Duplicate Order Prevention** your first order. Give it a moment."

## Acceptance Criteria

- [x] Trigger: `simulateSessionTimeout: true` setting
- [x] Message: "Your session has expired. Don't worry — your cart is saved."
- [x] Recovery: "Sign back in" button → sign-in modal → returns to checkout with
- [x] Patina tone: reassuring, not alarming
- [x] Trigger: customer clicks Place Order while it's already processing
- [x] Behavior: button is already disabled during processing (spinner shown)
- [x] If somehow a second click gets through: "Hold on — we're still processing

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/err-005-e5-session-system-errors.png)
![Dark mode](../screenshots/err-005-e5-session-system-errors-dark.png)
![Mobile](../screenshots/err-005-e5-session-system-errors-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
