# FUR-016: Guest checkout: InlineAddressForm integration

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-016 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-016 — Guest Checkout: InlineAddressForm User Story: As a guest, I want to enter my shipping address inline without creating an account. Requirements: When useInlineForms === true (guest checkout flow), the address section renders InlineAddressForm instead of saved address cards. The form supports single full-name field or split first/last name fields (controlled by splitName setting). Address verification (AVS) simulation triggers on form submission when addressVerification === true. Guest address state is lifted to App.jsx via guestAddress / onGuestAddressChange. Acceptance Criteria: • Inline form renders for guest users. • AVS simulation fires on submit. • Name field format follows the splitName setting. --- FUR-017 — Guest Checkout: InlinePaymentForm User Story: A

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-016_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
