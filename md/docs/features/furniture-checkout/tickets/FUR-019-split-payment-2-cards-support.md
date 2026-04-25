# FUR-019: Split payment (2 cards) support

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-019 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-019 — Split Payment Support User Story: As a buyer with a large furniture order, I want to split payment across two cards to manage my finances. Requirements: Split payment UI is available when splitPayment.enabled === true. Follows the same split tender logic as standard checkout: - Primary card covers total - secondCardAmount. - Secondary card covers secondCardAmount. - If either card is a Key Rewards CBCC, the entire order earns at 5% Gold rate. Second card selection opens via onOpenSecondCardModal. Acceptance Criteria: • Split payment toggle and amount allocation work correctly. • CBCC recognition applies across the split. --- FUR-013 — SupportBanner User Story: As a furniture buyer with questions, I want easy access to support before I commit, so uncertainty doe

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-019_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
