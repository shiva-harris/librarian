# FUR-001: Auto-route to furniture checkout when White Glove items detected

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-001 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-001 — Auto-Route to Furniture Checkout User Story: As a customer with furniture in my cart, I want to be routed to a checkout flow designed for high-value purchases, so I feel confident about every detail before committing. Requirements: When the cart contains any White Glove delivery item (attributes.whiteGlove === true or attributes.delivery === 'whiteGlove'), clicking "Proceed to Checkout" navigates to furnitureCheckout instead of checkout. No toggle required — routing is automatic. Routing applies in any mode except Today. The following modes always use standard checkout regardless of cart contents: - Today (currentDesign) - Trendy (trendy) The routing guard is evaluated at three entry points in App.jsx: - Signed-in "Proceed to Checkout" button - Guest "Proceed t

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
