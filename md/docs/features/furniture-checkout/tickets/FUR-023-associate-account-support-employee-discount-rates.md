# FUR-023: Associate account support: employee discount rates

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-023 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-023 — Associate Account Support User Story: As a WSI associate, I want my employee discount applied during furniture checkout. Requirements: When associateAccount is provided (and no b2bAccount), associate discounts apply: - 40% standard rate. - 20% on electrics and sale items. Associate discounts cannot stack with promo codes or B2B tier discounts. Discount calculation uses getAssociateDiscountRate() per item. Acceptance Criteria: • Associate discount appears in the price breakdown. • Discount does not stack with promo codes. --- FUR-022 — B2B Account Support User Story: As a business buyer, I want my B2B tier discount and tax exemption applied automatically during furniture checkout. Requirements: When b2bAccount is provided, the B2B tier discount is applied after

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-023_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
