# REQ-SPLIT-006: Order summary displays a per-card breakdown: Card 1 label + amount,

> Created: 2026-04-13 | Feature: Split Payment

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-SPLIT-006 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Split Tender (2 Cards with Amount Allocation) > Status: Implemented (v0.9.99+) > Source tickets: PATINA-076 --- Split payment lets a signed-in shopper divide their order across two credit cards with custom amount allocation. The second card amount is entered manually; the first card covers the remainder. Split payment and financing choice are mutually exclusive — enabling one disables the other. If either card in the split is a Key Rewards Visa (CBCC), the entire order earns at the Gold 5% rate and qualifies for CBCC benefits (free shipping on WS, etc.). Requirements REQ-SPLIT-001 — A "+ Split across 2 cards" link appears in the payment section when splitPaymentToggle is enabled. REQ-SPLIT-002 — Clicking the link expands a second card selection area with two options: pick a saved card via PaymentMethodModal (mode 'secondary'), or enter a new card inline (guest-style card number, expiry, CVV fields). REQ-SPLIT-003 — The PaymentMethodModal in secondary mode excludes the card already selected as the primary payment method. REQ-SPLIT-004 — A currency-formatted amount input lets the shopper set how much to charge to the second card. The first card is charged the remainder (orderTotal - secondCardAmount). REQ-SPLIT-005 — Second card amount auto-formats as currency on blur. REQ-SPLIT-006 — Order summary displays a per-card breakdown: Card 1 label + amount, Card 2 label + am

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-SPLIT-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
