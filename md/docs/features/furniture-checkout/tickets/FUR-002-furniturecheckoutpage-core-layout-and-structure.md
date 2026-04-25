# FUR-002: FurnitureCheckoutPage core layout and structure

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-002 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-002 — FurnitureCheckoutPage Layout and Structure User Story: As a furniture buyer, I want a checkout page with wider spacing and a deliberate pace, so the experience matches the weight of my purchase decision. Requirements: The page layout uses a two-column structure on desktop: main content (left) and order summary sidebar (right, sticky). Visual treatment uses wider spacing (space-y-8, gap-12) than standard checkout to create breathing room between sections. Product images render at 300px (vs 250px in standard checkout) to give furniture items the visual prominence they deserve. Section order from top to bottom: - Progress indicator (Cart > Checkout > Confirmation) - Security badge ("Secure Checkout" with Lock icon) - Shipping address section - White Glove phone nu

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
