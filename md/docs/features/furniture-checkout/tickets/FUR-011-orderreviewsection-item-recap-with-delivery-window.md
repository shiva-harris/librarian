# FUR-011: OrderReviewSection: item recap with delivery, window, and protection status

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-011 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-011 — OrderReviewSection: Item Recap User Story: As a buyer about to place a $5,000+ order, I want one last deliberate review of every detail, so I feel confident clicking "Place Order." Requirements: A dedicated "Review Your Order" section sits between the item details and the Place Order button. Each item is listed with: - Item name and quantity. - Delivery method (White Glove / Front Door / Standard) with appropriate icon. - Delivery window date range. - Protection plan status (added with check icon, or "None"). - Line total (effective price x quantity). The section header uses patina-aware copy: copy resolver(DS, 'furniture.reviewHeading') with fallback "Review Your Order." Subheading: copy resolver(DS, 'furniture.reviewSubheading') with fallback "Let's make sure

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-011_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
