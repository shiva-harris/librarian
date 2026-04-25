# FUR-024: Mobile-first layout: hidden sidebar, natural scroll to Place Order

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-024 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-024 — Mobile-First Layout User Story: As a mobile buyer, I want to scroll through delivery details, payment, and protection plans before seeing "Place Order," so I review everything first. Requirements: On mobile viewports (detected via useMobileLayout()), the order summary sidebar is hidden entirely. The buyer scrolls through sections in natural information order: address, payment, support, delivery details, protection plans, order review, and finally Place Order. The isMobileLayout flag controls responsive adjustments throughout the page: column stacking, image sizing, padding reduction, and section reflow. No horizontal overflow at 375px viewport width. Acceptance Criteria: • Sidebar is hidden on mobile. • All sections are readable and functional at 375px. • Place

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-024_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
