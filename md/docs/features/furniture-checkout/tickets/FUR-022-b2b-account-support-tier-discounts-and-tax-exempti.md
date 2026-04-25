# FUR-022: B2B account support: tier discounts and tax exemption

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-022 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-022 — B2B Account Support User Story: As a business buyer, I want my B2B tier discount and tax exemption applied automatically during furniture checkout. Requirements: When b2bAccount is provided, the B2B tier discount is applied after promo discounts. Tax exemption is available for eligible states via getTaxExemption(). The buyer must explicitly click to apply tax exemption (taxExemptApplied state). B2B discounts and promo codes stack (B2B is applied to the post-promo subtotal). B2B and associate accounts are mutually exclusive personas. Acceptance Criteria: • B2B tier discount appears in the price breakdown. • Tax exemption toggle works for eligible states. --- FUR-023 — Associate Account Support User Story: As a WSI associate, I want my employee discount applied d

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-022_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
