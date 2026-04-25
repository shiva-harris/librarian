# GGE-016: Fallback Copy for Unknown Occasion Types

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GGE-016 |
| **Title** | Fallback Copy for Unknown Occasion Types |
| **Epic / Theme** | Gifting |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a developer, if a registry item has an unrecognized or missing occasion type, the UI should gracefully fall back to generic copy rather than break.

**Requirements:**

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Setting `registryOccasion` to `null`, `undefined`, or `"unknown"` renders fallback copy.
- [x] No JavaScript errors in the console.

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
