# GAM-002: Theme (per-patina, defined in a config object)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GAM-002 |
| **Title** | Theme (per-patina, defined in a config object) |
| **Epic / Theme** | Engagement & Conversion |
| **Priority** | P0 |
| **Status** | Done |

## Description

Each seasonal patina exports a theme config consumed by the engine:

// Example: Egg Hunt theme { id: 'eggHunt', collectibleName: 'egg',           // Singular noun for copy collectibleNamePlural: 'eggs',    // Plural emoji: '🥚',                      // Counter badge emoji totalItems: 8,                    // Items scattered across all pages distribution: { cart: 4, checkout: 3, confirmation: 1 }, colors: ['#f5c6d0', '#c8e6c0', '#d0d8f8', '#f8e8b0', '#e0c8f0'], darkColors: ['#d4869a', '#88b878', '#9098d0', '#d0c070', '#b898d0'], confettiEmoji: ['🐣', '🌸', '✨', '🐰', '🥚'], celebrationTitle: 'You Found Them All!', celebrationMessage: 'Every egg has been discovered. Happy hunting!', celebrationEmoji: '🐣', counterLabel: '{found}/{total} Found', pageClearedHint: 'Continue placing your order to find all the eggs!', sizeMin: 26, sizeMax: 34, shapeImport: () => import('./shapes/eggs.jsx'),  // Lazy-loaded SVG shapes }

**All 11 themes:**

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

![Default](../screenshots/gam-002-theme-per-patina-defined-in-a-config-object.png)
![Dark mode](../screenshots/gam-002-theme-per-patina-defined-in-a-config-object-dark.png)
![Mobile](../screenshots/gam-002-theme-per-patina-defined-in-a-config-object-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
