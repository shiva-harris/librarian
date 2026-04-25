# B2B-011: Toggle Handler

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | B2B-011 |
| **Title** | Toggle Handler |
| **Epic / Theme** | B2B Commerce |
| **Priority** | P1 |
| **Status** | Done |

## Description

const handleToggleCheckoutSelection = (itemKey) => { setSelectedForCheckout(prev => { const next = new Set(prev); next.has(itemKey) ? next.delete(itemKey) : next.add(itemKey); return next; }); };

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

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
