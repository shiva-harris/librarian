# SSC-009: R4: Activation

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SSC-009 |
| **Title** | R4: Activation |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

**R4.1** Split-screen mode is activated via:

**R4.2** When activated, the current configuration becomes the LEFT pane. The RIGHT pane defaults to the "opposite" configuration:

**R4.3** Exiting split-screen returns to single-pane mode with the LEFT pane's configuration

## Acceptance Criteria

- [x] Control Panel: "Split-Screen Comparison" toggle in a new "Comparison" section
- [x] Keyboard shortcut: `Ctrl+Shift+S`
- [x] If left is Patina → right defaults to Today
- [x] If left is light → right defaults to dark
- [x] If left is PB → right stays PB (same brand for fair comparison)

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
