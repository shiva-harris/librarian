# HOL-005: HCB-005: Timer Segment Design

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | HOL-005 |
| **Title** | HCB-005: Timer Segment Design |
| **Epic / Theme** | Promotional Modes |
| **Priority** | P1 |
| **Status** | Done |

## Description

The countdown timer segments (days, hours, minutes, seconds) should be individually styled boxes or pills, not raw text.

(e.g., "d", "h", "m", "s")

## Acceptance Criteria

- [x] Each segment gets its own container with the timer value and a small label beneath
- [x] Segments use the holiday palette's `timerBg` and `timerText` colors
- [x] Separator between segments: subtle dot or thin divider, not colons
- [x] Font: monospace or tabular-nums to prevent layout shift as digits change
- [x] Compact sizing: segments should be proportional to the banner, not oversized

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
