# FUR-006: Delivery method selector: White Glove vs Front Door for eligible items

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-006 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-006 — Delivery Method Selector User Story: As a buyer, I want to choose between White Glove and Front Door delivery for eligible items, so I can balance cost against convenience. Requirements: Items with canDoorstep === true (determined by itemType.deliveryEligibility including 'doorstep') show a delivery method selector within the DeliveryDetailCard. The selector presents two radio-card options: - White Glove Delivery — with surcharge (default $149) and "Most Popular" badge. - Front Door Delivery — with lower surcharge (default $49) and lighter visual treatment. Selection state is stored per-item in deliverySelections (keyed by item.key). Changing delivery method updates the checklist, calendar strip dates, scheduling copy, and order totals in real time. Items witho

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
