# PRO-004: R2: Configurable Holiday Mode Content

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PRO-004 |
| **Title** | R2: Configurable Holiday Mode Content |
| **Epic / Theme** | Promotional Modes |
| **Priority** | P1 |
| **Status** | Done |

## Description

**R2.1** Add `holidayName` setting (string, default: "Christmas") "Father's Day", "Thanksgiving", "New Year's"

**R2.2** Add `holidayDeadline` setting (string, default: "Dec. 20")

**R2.3** Holiday banner format: "Order by {holidayDeadline} for delivery by {holidayName}"

## Acceptance Criteria

- [x] Controls which holiday deadline is referenced
- [x] Options or free text: "Christmas", "Valentine's Day", "Mother's Day",
- [x] Controls the "Order by" deadline date
- [x] Free text input (e.g., "Dec. 20", "Feb. 10", "May 8")
- [x] Both variables pull from Control Panel settings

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
