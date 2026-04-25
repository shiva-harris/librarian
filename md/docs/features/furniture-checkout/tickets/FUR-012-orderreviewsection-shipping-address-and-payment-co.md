# FUR-012: OrderReviewSection: shipping address and payment confirmation display

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-012 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-012 — OrderReviewSection: Address and Payment Confirmation User Story: As a buyer, I want to see my shipping address and payment method confirmed in the review section, so I don't have to scroll back up to verify. Requirements: Below the item list, the OrderReviewSection shows: - Shipping address: name, street, city, state, ZIP (with MapPin icon). - Payment method: card type and last 4 digits (with CreditCard icon). Condensed order totals appear at the bottom: subtotal, shipping (or "FREE"), tax, and grand total. Acceptance Criteria: • Address and payment display match the selections made in the checkout form. • Totals match the sidebar order summary. --- FUR-003 — FurnitureConfirmationPage User Story: As a buyer who just committed to a major furniture purchase, I wa

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-012_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
