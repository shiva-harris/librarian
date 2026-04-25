# MEM-003: MEMPHIS-001: Associate Account Flag

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MEM-003 |
| **Title** | MEMPHIS-001: Associate Account Flag |
| **Epic / Theme** | Fulfillment |
| **Priority** | P1 |
| **Status** | Done |

## Description

Add a `memphisDcEligible` boolean to associate account records. When `true`, the Memphis DC pickup option appears during checkout. When `false` or absent, the option is hidden.

**Acceptance criteria:**

## Acceptance Criteria

- [x] `associateAccounts.js` supports the new flag
- [x] At least one test associate has `memphisDcEligible: true`
- [x] Non-Memphis associates see no change to their checkout flow

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `associateAccounts.js` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mem-003-memphis-001-associate-account-flag.png)
![Dark mode](../screenshots/mem-003-memphis-001-associate-account-flag-dark.png)
![Mobile](../screenshots/mem-003-memphis-001-associate-account-flag-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `associateAccounts.js`
