# FUR-026: Routing guard: Today mode always uses standard checkout

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-026 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-026 — Routing Guard: Today Mode User Story: As a product manager, I want Today mode to always use the standard checkout, so the furniture checkout is isolated to Patina and design exploration modes. Requirements: When settings.stylingMode === 'currentDesign', the routing logic always navigates to 'checkout' regardless of cart contents. When settings.stylingMode === 'trendy', the same guard applies. This is a hard routing boundary — no bypass. Acceptance Criteria: • Today mode + WG cart = standard checkout. • Trendy mode + WG cart = standard checkout. • Patina mode + WG cart = furniture checkout (automatic). --- FUR-001 — Auto-Route to Furniture Checkout User Story: As a customer with furniture in my cart, I want to be routed to a checkout flow designed for high-value purchases,

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-026_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
