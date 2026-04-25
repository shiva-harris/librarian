# REQ-GC-013: Maximum 10 combined gift cards + reward certificates per order.

> Created: 2026-04-13 | Feature: Gift Card Redemption

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GC-013 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Gift Card + Reward Certificate Redemption as Payment > Status: Implemented (v0.9.99+) > Source tickets: PATINA-094, PATINA-095, PATINA-096 --- Gift card and reward certificate redemption on the checkout page. Shoppers enter a 16-digit gift card number (+ 8-digit PIN) or a 12-digit reward certificate number to apply credit toward their order. The system auto-detects the entry type by digit count. Full balance is applied, capped at the order total. A combined maximum of 10 gift cards and reward certificates can be applied per order. Carts containing gift card products cannot use gift cards as payment (reward certificates still allowed). Combined Limit (PATINA-096) REQ-GC-013 — Maximum 10 combined gift cards + reward certificates per order. The MAX_CARDS = 10 constant is enforced in handleApplyGiftCard(). REQ-GC-014 — The 11th application attempt is silently blocked (appliedCards.length >= MAX_CARDS guard). REQ-GC-015 — Each applied entry can be individually removed via handleRemoveCard(id). REQ-GC-016 — Total credit: sum of all applied card balances, capped at the order total before gift card credit. Description Gift card and reward certificate redemption on the checkout page. Shoppers enter a 16-digit gift card number (+ 8-digit PIN) or a 12-digit reward certificate number to apply credit toward their order. The system auto-detects the entry type by digit count. Full

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GC-013_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
