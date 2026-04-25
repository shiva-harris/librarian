# FUR-009: ProtectionPlanCard add/remove toggle with brand-tinted confirmation

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-009 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-009 — ProtectionPlanCard: Add/Remove Toggle User Story: As a buyer, I want a clear, reversible way to add or remove a protection plan, so I don't feel pressured into a decision I can't undo. Requirements: The toggle button shows "Add Plan" when unselected and a check icon with "Plan Added" (or patina-equivalent copy) when selected. Clicking toggles the protectionSelections state for that item's key. Protection total is recalculated immediately and reflected in the order summary sidebar. The toggle state persists through the checkout session and is included in the order snapshot passed to the confirmation page. Acceptance Criteria: • Button text and icon change on toggle. • Order total updates in real time. • Protection selections carry through to confirmation. --- FU

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-009_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
