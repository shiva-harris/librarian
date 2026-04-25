# FUR-020: Financing choice card display for orders $750+

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-020 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-020 — Financing Choice Card User Story: As a buyer with an order over $750, I want to choose between earning rewards and interest-free financing. Requirements: When the order total exceeds $750 and financingChoiceToggle === true, a financing choice card appears in the payment section. Two options: earn rewards (5% with Key Rewards card) or 0% APR for 12 months. Selection is stored via financingChoice / onFinancingChoiceChange. Monthly payment calculation uses calculateMonthlyPayment() from paymentCards.js. Acceptance Criteria: • Financing card appears for orders $750+. • Both options are selectable and the selection persists. • Card is hidden when financingChoiceToggle === false. --- FUR-008 — ProtectionPlanCard: Inline Display User Story: As a furniture buyer, I wan

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-020_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
