# FUR-003: FurnitureConfirmationPage order confirmation

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-003 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-003 — FurnitureConfirmationPage User Story: As a buyer who just committed to a major furniture purchase, I want a detailed confirmation that reassures me everything was captured correctly. Requirements: Displays order number, timestamp, and email confirmation line. Items are grouped by delivery method: White Glove, Doorstep, and Parcel. Each item shows: product image, name, quantity, price, delivery method, delivery window, and protection plan status. Shipping address and payment method are displayed in their own sections. Full price breakdown: subtotal, discounts (promo/B2B/associate), protection plan total, shipping, tax, gift card/reward cert credits, and order total. A "What's Next" section provides reassuring copy about delivery scheduling and next steps. Suppor

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
