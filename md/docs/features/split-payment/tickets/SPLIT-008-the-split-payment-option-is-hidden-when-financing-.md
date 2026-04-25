# REQ-SPLIT-008: The split payment option is hidden when financing choice is set

> Created: 2026-04-13 | Feature: Split Payment

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-SPLIT-008 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Split Payment — Requirements > Feature: Split Tender (2 Cards with Amount Allocation) > Status: Implemented (v0.9.99+) > Source tickets: PATINA-076 --- Requirements REQ-SPLIT-001 — A "+ Split across 2 cards" link appears in the payment section when splitPaymentToggle is enabled. REQ-SPLIT-002 — Clicking the link expands a second card selection area with two options: pick a saved card via PaymentMethodModal (mode 'secondary'), or enter a new card inline (guest-style card number, expiry, CVV fields). REQ-SPLIT-003 — The PaymentMethodModal in secondary mode excludes the card already selected as the primary payment method. REQ-SPLIT-004 — A currency-formatted amount input lets the shopper set how much to charge to the second card. The first card is charged the remainder (orderTotal - secondCardAmount).

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-SPLIT-008_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
