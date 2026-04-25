# FUR-010: "What's Covered" detail view (inline expansion and modal modes)

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-010 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-010 — "What's Covered" Detail View User Story: As a buyer considering a protection plan, I want to see exactly what is and isn't covered for my specific item category, so I can make an informed decision. Requirements: Two display modes controlled by the coverageDisplay setting: - Inline ('inline'): clicking "What's covered" expands category-specific coverage details directly below the action row. Shows "Covered" and "Not Covered" lists from protectionPlanData.js, keyed by item.itemTypeId. - Modal ('modal'): clicking opens the AllstateModal (popup or flyout per the global modalDisplay setting) with the item and its calculated protection cost. The inline expansion includes a chevron toggle (down when collapsed, up when expanded). ARIA attributes: aria-expanded on the t

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-010_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
