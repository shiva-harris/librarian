# PATINA-CP-004: Checkout Flow section merge (3 sections to 1)

> Created: 2026-04-13 | Feature: Patina Control Panel

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-CP-004 |
| **Epic** | Developer Tooling |
| **Priority** | Medium (P2) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9 The Control Panel is the 92-setting sidebar that makes Patina a decision environment instead of a static prototype. Two modes — Dev (full settings) and Demo (stakeholder presentations) — let developers explore every checkout permutation and presenters run clean A/B comparisons without touching code. Sections show and hide based on the current page, so the panel surfaces only what's relevant. Colloquially called the "Admin Tool" by the team. Accessed via a draggable FAB in the bottom-right corner, rendered in the active brand's uiColor. The panel organizes settings into priority-ordered accordion sections with brand-colored headers, sub-dividers for dense groups, and conditional CP-004: Page-Aware Section Visibility Sections show and hide based on currentPage so the panel never shows irrelevant controls: | Page | Visible Sections | |------|-----------------| | Cart | Cart Display, Cart Features, Gifting | | Checkout | Checkout Flow, Gifting, NLA/XBO Flyout, Error Simulation | | Furniture Checkout | Furniture Checkout, NLA/XBO Flyout, Error Simulation | | Confirmation | Confirmation | | All pages | Your Cart, Patina View Modes | The first relevant section auto-opens when navigating to a new page. CP-005: Section Organization • Sections ordered by demo importance — the settings a presenter reaches for first appear at the

## Acceptance Criteria

_See REQUIREMENTS.md §PATINA-CP-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
