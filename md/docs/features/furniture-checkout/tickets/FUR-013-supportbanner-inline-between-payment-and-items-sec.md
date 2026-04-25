# FUR-013: SupportBanner inline between payment and items sections

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-013 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-017 — Guest Checkout: InlinePaymentForm User Story: As a guest, I want to enter my payment details inline without creating an account. Requirements: When useInlineForms === true, the payment section renders InlinePaymentForm. Guest payment state is lifted to App.jsx via guestPayment / onGuestPaymentChange. The form integrates with payment error simulations (decline, CVV, insufficient funds). Acceptance Criteria: • Inline payment form renders for guest users. • Payment errors display correctly for simulated failure modes. --- FUR-013 — SupportBanner User Story: As a furniture buyer with questions, I want easy access to support before I commit, so uncertainty doesn't cause me to abandon the purchase. Requirements: An inline banner appears between the payment section an

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-013_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
