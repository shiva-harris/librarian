# FUR-008: ProtectionPlanCard inline display with coverage details and price

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-008 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-008 — ProtectionPlanCard: Inline Display User Story: As a furniture buyer, I want protection plan information presented with the weight it deserves, not buried as a checkbox, so I can make an informed decision about a $300+ coverage plan. Requirements: Each warranty-eligible item (WARRANTY_ELIGIBLE_TYPES: sofa, diningTable, bedFrame, dresser, accentChair, bookcase, lamp, chandelier, rug) gets an inline ProtectionPlanCard. The card displays: - Per-brand headline copy (e.g., PB: "Worth Protecting", WS: "Add Protection Plan"). - Plan name: "3-Year Allstate Protection." - Price: ~11% of the item's effective unit price (sale price if on sale, regular otherwise), rounded to the nearest dollar. - Coverage summary: 4 bullet points (accidental stains/spills, structural defect

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-008_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
