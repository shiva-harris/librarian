# PATINA-CP-003: Gifting section consolidation (5 sections to 1)

> Created: 2026-04-13 | Feature: Patina Control Panel

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-CP-003 |
| **Epic** | Developer Tooling |
| **Priority** | Medium (P2) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9 The Control Panel is the 92-setting sidebar that makes Patina a decision environment instead of a static prototype. Two modes — Dev (full settings) and Demo (stakeholder presentations) — let developers explore every checkout permutation and presenters run clean A/B comparisons without touching code. Sections show and hide based on the current page, so the panel surfaces only what's relevant. Colloquially called the "Admin Tool" by the team. Accessed via a draggable FAB in the bottom-right corner, rendered in the active brand's uiColor. The panel organizes settings into priority-ordered accordion sections with brand-colored headers, sub-dividers for dense groups, and conditional CP-009: Gifting Consolidation • All gift-related settings live in a single "Gifting" section • Visible on cart and checkout pages • Three sub-groups via SubLabel dividers: Gift Options, Registry, Gift Giver Persona • Consolidated from 5 former sections (Cart Display, Cart Features, Payment & Delivery, Address & Payment Modals, Gift Giver Experience) — eliminated scattered gift toggles that forced presenters to hunt across multiple sections CP-004: Page-Aware Section Visibility Sections show and hide based on currentPage so the panel never shows irrelevant controls: | Page | Visible Sections | |------|-----------------| | Cart | Cart Display, Car

## Acceptance Criteria

_See REQUIREMENTS.md §PATINA-CP-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
