# ERR-006: Simulation Toggles

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | ERR-006 |
| **Title** | Simulation Toggles |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P1 |
| **Status** | Done |

## Description

All error simulations should be toggleable in the Control Panel under a new "Error Simulation" section in Checkout Page:

Form validation errors (E2) don't need toggles — they fire naturally when fields are empty or invalid.

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `simulateServerError` | boolean | false | — |
| `simulateDecline` | boolean | false | — |
| `simulateCvvError` | boolean | false | — |
| `simulateInsufficientFunds` | boolean | false | — |
| `simulateSessionTimeout` | boolean | false | — |

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/err-006-simulation-toggles.png)
![Dark mode](../screenshots/err-006-simulation-toggles-dark.png)
![Mobile](../screenshots/err-006-simulation-toggles-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
