# REQ-GC-001: Auto-detection by digit count: 16 digits = gift card, 12 digits =

> Created: 2026-04-13 | Feature: Gift Card Redemption

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GC-001 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Gift Card Entry (PATINA-094) REQ-GC-001 — Auto-detection by digit count: 16 digits = gift card, 12 digits = reward certificate. REQ-GC-002 — Gift card requires an 8-digit PIN. PIN field appears when 13+ digits have been entered in the card number field. REQ-GC-003 — PIN validation: must be exactly 8 digits. Reject non-numeric or wrong-length entries. REQ-GC-004 — Balance lookup: simulated random balance between $50 and $500. REQ-GC-005 — Full remaining balance applied to the order, capped at the order total: Math.min(totalCardBalance, totalBeforeGiftCard). Cannot create a negative balance. REQ-GC-006 — Carts containing a gift card product block gift card payment with an error message. The system auto-switches the entry type to reward certificate when hasGiftCardProduct is true. REQ-GC-007 — Applied gift card credit appears as a line item in the order summary, reducing the amount charged to the credit card. REQ-GC-008 — Applied cards listed with: type icon, last 4 digits, balance amount, and individual remove button. Gift Card Redemption — Requirements > Feature: Gift Card + Reward Certificate Redemption as Payment > Status: Implemented (v0.9.99+) > Source tickets: PATINA-094, PATINA-095, PATINA-096 ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GC-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
