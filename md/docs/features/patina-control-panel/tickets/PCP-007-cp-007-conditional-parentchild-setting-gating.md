# PCP-007: CP-007: Conditional parent/child setting gating

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PCP-007 |
| **Title** | CP-007: Conditional parent/child setting gating |
| **Epic / Theme** | Developer Tooling |
| **Priority** | P0 |
| **Status** | Done |

## Description

Parent/child gating hides advanced options until their parent feature is enabled:

## Acceptance Criteria

- [x] Child settings render indented with a left border to indicate dependency
- [x] Context-aware hiding beyond parent/child: B2B settings hidden without a B2B account loaded, Financing hidden when cart total is below $750, Registry settings hidden without registry items in the cart

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pcp-007-cp-007-conditional-parent-child-setting-gating.png)
![Dark mode](../screenshots/pcp-007-cp-007-conditional-parent-child-setting-gating-dark.png)
![Mobile](../screenshots/pcp-007-cp-007-conditional-parent-child-setting-gating-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
