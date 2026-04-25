# REQ-CBCC-002: Benefit applies to standard parcel (UPS) shipping only. White Glove

> Created: 2026-04-13 | Feature: CBCC Free Shipping

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CBCC-002 |
| **Epic** | Loyalty & Rewards |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Key Rewards Visa Free Standard Shipping (Williams-Sonoma) > Status: Implemented (v0.9.99+) > Source tickets: PATINA-081, PATINA-127 --- Key Rewards Visa (CBCC) cardholders receive free standard parcel shipping on the Williams-Sonoma brand. This is a cardholder benefit tied to card selection, not charge amount — it applies even when a gift card covers the full order total. The benefit applies only to standard parcel (UPS) shipping; White Glove, doorstep delivery, and rush surcharges are not included. A free shipping promo code (SHIP4FREE) takes precedence over CBCC because it zeroes all shipping, not just parcel. Requirements REQ-CBCC-001 — Free shipping auto-applies when `isCbccFreeShippingEligible(cardId, brandId)` returns true: Key Rewards Visa AND Williams-Sonoma brand. REQ-CBCC-002 — Benefit applies to standard parcel (UPS) shipping only. White Glove delivery, doorstep delivery, and rush shipping surcharges are not discounted. REQ-CBCC-003 — Free shipping persists even when a gift card covers the full merchandise total ($0 charged to the card). The benefit is tied to card selection, not the dollar amount charged to the card. REQ-CBCC-004 — Shipping line in order summary shows "FREE" when all eligible shipping is zeroed out by the CBCC discount. REQ-CBCC-005 — Removing or switching away from the Key Rewards Visa reverts shipping to the calculated rate (cbccParcelD

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CBCC-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
