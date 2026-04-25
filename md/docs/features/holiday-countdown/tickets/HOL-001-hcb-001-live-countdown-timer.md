# HOL-001: HCB-001: Live Countdown Timer

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | HOL-001 |
| **Title** | HCB-001: Live Countdown Timer |
| **Epic / Theme** | Promotional Modes |
| **Priority** | P0 |
| **Status** | Done |

## Description

The banner must display a live countdown timer showing days, hours, minutes, and seconds until the shipping cutoff deadline. The timer ticks every second and updates in real time.

as 5 days before the next holiday (existing logic in `getNextHoliday()`) 9 PM ET" processing note urgency (pulsing or color shift)

## Acceptance Criteria

- [x] **Format:** `Xd Xh Xm Xs` — compact, scannable, no colons or full words
- [x] **Deadline source:** `holidayDeadline` setting if configured, otherwise auto-computed
- [x] **Deadline time:** 9:00 PM ET (21:00 Eastern) — matches the existing "Order before
- [x] **Edge cases:**
- [x] When deadline has passed: show "Deadline Passed" with muted styling (no timer)
- [x] When < 24 hours remain: hide the days segment, show hours/minutes/seconds only
- [x] When < 1 hour remains: hide days and hours, show minutes/seconds — add visual

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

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
