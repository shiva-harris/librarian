# FUR-025: Compact "Order Total" line above Place Order on mobile

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-025 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-025 — Compact Order Total on Mobile User Story: As a mobile buyer about to place my order, I want to see the total amount at the moment of commitment without scrolling back up. Requirements: A compact "Order Total" line appears just above the Place Order button on mobile. Shows the grand total only — no itemized breakdown (that's in the OrderReviewSection above). Acceptance Criteria: • Total line is visible immediately above "Place Order" on mobile. • Amount matches the calculated grand total. --- FUR-011 — OrderReviewSection: Item Recap User Story: As a buyer about to place a $5,000+ order, I want one last deliberate review of every detail, so I feel confident clicking "Place Order." Requirements: A dedicated "Review Your Order" section sits between the item details

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-025_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
