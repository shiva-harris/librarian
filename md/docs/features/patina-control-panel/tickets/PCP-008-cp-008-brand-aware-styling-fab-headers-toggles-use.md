# PCP-008: CP-008: Brand-aware styling — FAB, headers, toggles use brand color

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PCP-008 |
| **Title** | CP-008: Brand-aware styling — FAB, headers, toggles use brand color |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P1 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] FAB background uses the active brand's `uiColor`
- [x] Expanded section headers fill with `brandColor`, text auto-contrasts via `getTextColor()` (light text on dark brands, dark text on light brands)
- [x] Toggle active states use `brandColor` as the accent
- [x] All 8 active brands supported (PB, WS, WE, PBK, PBT, MG, RJ, GR)
- [x] Brand switching in the panel immediately updates the FAB, headers, and toggle colors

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
