# FUR-004: DeliveryDetailCard with delivery window visualization

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-004 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-004 — DeliveryDetailCard: Delivery Window Visualization User Story: As a buyer, I want to visually see when my furniture will arrive relative to today, so I can plan my schedule around the delivery. Requirements: Each White Glove item gets a full-width DeliveryDetailCard replacing the compact radio buttons used in standard checkout. The card includes a MiniCalendarStrip — a horizontal strip of day cells from today through the end of the delivery window: - Today is highlighted with a solid brand-accent cell. - Days within the delivery window are highlighted with a lighter brand tint. - Start and end of the window are marked with accent-colored left/right borders. - Month labels appear on the first day of each new month. - Weekday abbreviations (S, M, T, W, T, F, S) ap

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
