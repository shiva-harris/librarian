# FUR-027: Chat widget integration via per-page toggle (chatFurnitureCheckout)

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-027 |
| **Epic** | Furniture & White Glove |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-027 — Chat Widget Integration User Story: As a furniture buyer with questions, I want access to the Design Specialist chat during checkout. Requirements: The chat FAB visibility is controlled by the chatFurnitureCheckout setting (default: true). Chat widget is rendered at the App level and receives per-page toggle configuration. SupportBanner also provides a "Chat with a Design Specialist" link as an inline alternative to the FAB. Acceptance Criteria: • Chat FAB appears when chatFurnitureCheckout === true. • Chat FAB is hidden when the setting is false. • SupportBanner chat link opens the same chat widget. --- FUR-009 — ProtectionPlanCard: Add/Remove Toggle User Story: As a buyer, I want a clear, reversible way to add or remove a protection plan, so I don't feel pres

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-027_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
