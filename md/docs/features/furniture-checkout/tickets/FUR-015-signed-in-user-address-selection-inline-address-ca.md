# FUR-015: Signed-in user address selection (inline address cards with radio)

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-015 |
| **Epic** | Furniture & White Glove |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-015 — Signed-In Address Selection User Story: As a signed-in customer, I want to select from my saved addresses without opening a modal, so checkout feels fast and familiar. Requirements: Signed-in users see inline address cards with radio selection. The selected address is highlighted with a brand-accent border. A "Change" link opens the AddressBookModal for editing or adding new addresses. The selected address is passed to OrderReviewSection and the confirmation page. Acceptance Criteria: • Saved addresses render as selectable radio cards. • Changing the selection updates the review section immediately. --- FUR-012 — OrderReviewSection: Address and Payment Confirmation User Story: As a buyer, I want to see my shipping address and payment method confirmed in the rev

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-015_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
