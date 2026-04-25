# HOL-006: HCB-006: Patina Integration

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | HOL-006 |
| **Title** | HCB-006: Patina Integration |
| **Epic / Theme** | Promotional Modes |
| **Priority** | P1 |
| **Status** | Done |

## Description

The banner must respect the active patina's visual identity.

## Acceptance Criteria

- [x] **Font family:** Inherits from the patina's font (via DS or `getToneStyle()`)
- [x] **Copy:** Holiday headline and body text go through `getPatinaCopy()` with keys:
- [x] `holiday.countdownTitle` — e.g., "Easter Shipping Countdown"
- [x] `holiday.countdownBody` — e.g., "Order now for delivery by Easter"
- [x] `holiday.ctaText` — e.g., "Complete Your Order"
- [x] **Rounded corners:** Only in patinas that include rounding in their layout slots
- [x] **Dark mode:** Uses patina's dark palette when `DS.isDark` is true

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `holiday.countdownTitle` |
| `holiday.countdownBody` |
| `holiday.ctaText` |
| `DS.isDark` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

_Screenshots pending — run the feature screenshot script to generate._

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
