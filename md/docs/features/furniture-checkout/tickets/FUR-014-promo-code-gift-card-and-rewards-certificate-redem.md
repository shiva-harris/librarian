# FUR-014: Promo code, gift card, and rewards certificate redemption panel

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-014 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-014 — Promo, Gift Card, and Rewards Redemption User Story: As a furniture buyer who saved up gift cards and rewards for this purchase, I want to apply stored value without leaving the checkout flow. Requirements: A collapsible panel in the payment section allows entry of: - Promo codes (delegated to App-level onApplyPromo / onClearPromo). - Gift card numbers with optional PIN. - Reward certificates. Up to 10 gift cards / reward certificates can be stacked (MAX_CARDS = 10). Gift card payment is blocked when the cart contains a gift card product (prevents buying gift cards with gift cards). Applied promo discounts are calculated: percent (capped at subtotal), flat (capped at subtotal), or free shipping. Gift card / reward cert credits are capped at the order total befo

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-014_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
