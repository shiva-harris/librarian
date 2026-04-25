# FUR-021: Key Rewards phone enrollment widget in payment section

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-021 |
| **Epic** | Furniture & White Glove |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-021 — Key Rewards Phone Enrollment User Story: As a non-enrolled customer, I want to join Key Rewards during checkout to earn benefits on this purchase. Requirements: When keyRewardsEnrollment === true, the Key Rewards enrollment widget renders in the payment section (via KeyRewardsEnrollment component). Captures opt-in preference and phone number for SMS enrollment. Enrollment data is included in the order snapshot. Acceptance Criteria: • Enrollment widget renders when toggle is on. • Phone number and opt-in state are captured. --- FUR-012 — OrderReviewSection: Address and Payment Confirmation User Story: As a buyer, I want to see my shipping address and payment method confirmed in the review section, so I don't have to scroll back up to verify. Requirements: Below

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-021_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
