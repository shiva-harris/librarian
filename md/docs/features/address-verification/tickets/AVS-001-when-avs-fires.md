# AVS-001: When AVS fires

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | AVS-001 |
| **Title** | When AVS fires |
| **Epic / Theme** | Checkout Quality |
| **Priority** | P0 |
| **Status** | Done |

## Description

10-digit phone) address book** (re-verified on every submission)

## Acceptance Criteria

- [x] On **submit** of the address form (clicking "Continue", "Save", or equivalent)
- [x] Only after front-end validation passes (no empty fields, valid zip format,
- [x] Applies to **both shipping and billing** addresses
- [x] Applies to **newly entered addresses** and **addresses selected from the
- [x] Does NOT fire on blur or keystroke — only on explicit form submission

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/avs-001-when-avs-fires.png)
![Dark mode](../screenshots/avs-001-when-avs-fires-dark.png)
![Mobile](../screenshots/avs-001-when-avs-fires-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
