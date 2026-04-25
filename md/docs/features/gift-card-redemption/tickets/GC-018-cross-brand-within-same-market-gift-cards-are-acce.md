# REQ-GC-018: Cross-brand within same market: gift cards are accepted across

> Created: 2026-04-13 | Feature: Gift Card Redemption

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GC-018 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Gift Card + Reward Certificate Redemption as Payment > Status: Implemented (v0.9.99+) > Source tickets: PATINA-094, PATINA-095, PATINA-096 --- Gift card and reward certificate redemption on the checkout page. Shoppers enter a 16-digit gift card number (+ 8-digit PIN) or a 12-digit reward certificate number to apply credit toward their order. The system auto-detects the entry type by digit count. Full balance is applied, capped at the order total. A combined maximum of 10 gift cards and reward certificates can be applied per order. Carts containing gift card products cannot use gift cards as payment (reward certificates still allowed). Validation REQ-GC-017 — Reject entries that are not exactly 12 or 16 digits. REQ-GC-018 — Cross-brand within same market: gift cards are accepted across all WSI brands (a PB gift card works at WS, etc.). --- Gift Card Entry (PATINA-094) REQ-GC-001 — Auto-detection by digit count: 16 digits = gift card, 12 digits = reward certificate. REQ-GC-002 — Gift card requires an 8-digit PIN. PIN field appears when 13+ digits have been entered in the card number field. REQ-GC-003 — PIN validation: must be exactly 8 digits. Reject non-numeric or wrong-length entries. REQ-GC-004 — Balance lookup: simulated random balance between $50 and $500. REQ-GC-005 — Full remaining balance applied to the order, capped at the order total: Math.min(totalCardBalanc

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GC-018_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
