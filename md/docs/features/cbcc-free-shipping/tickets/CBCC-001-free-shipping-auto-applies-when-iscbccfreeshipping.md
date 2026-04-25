# REQ-CBCC-001: Free shipping auto-applies when `isCbccFreeShippingEligible(cardId,

> Created: 2026-04-13 | Feature: CBCC Free Shipping

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CBCC-001 |
| **Epic** | Loyalty & Rewards |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

CBCC Free Shipping — Requirements > Feature: Key Rewards Visa Free Standard Shipping (Williams-Sonoma) > Status: Implemented (v0.9.99+) > Source tickets: PATINA-081, PATINA-127 --- Requirements REQ-CBCC-001 — Free shipping auto-applies when `isCbccFreeShippingEligible(cardId, brandId)` returns true: Key Rewards Visa AND Williams-Sonoma brand. REQ-CBCC-002 — Benefit applies to standard parcel (UPS) shipping only. White Glove delivery, doorstep delivery, and rush shipping surcharges are not discounted. REQ-CBCC-003 — Free shipping persists even when a gift card covers the full merchandise total ($0 charged to the card). The benefit is tied to card selection, not the dollar amount charged to the card. REQ-CBCC-004 — Shipping line in order summary shows "FREE" when all eligible shipping is zeroed out by the CBCC discount. REQ-CBCC-005 — Removing or switching away from the Key Rewards Visa reverts

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CBCC-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
