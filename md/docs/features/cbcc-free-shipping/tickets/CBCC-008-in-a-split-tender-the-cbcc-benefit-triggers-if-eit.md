# REQ-CBCC-008: In a split tender, the CBCC benefit triggers if either the primary

> Created: 2026-04-13 | Feature: CBCC Free Shipping

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CBCC-008 |
| **Epic** | Loyalty & Rewards |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Requirements REQ-CBCC-001 — Free shipping auto-applies when `isCbccFreeShippingEligible(cardId, brandId)` returns true: Key Rewards Visa AND Williams-Sonoma brand. REQ-CBCC-002 — Benefit applies to standard parcel (UPS) shipping only. White Glove delivery, doorstep delivery, and rush shipping surcharges are not discounted. REQ-CBCC-003 — Free shipping persists even when a gift card covers the full merchandise total ($0 charged to the card). The benefit is tied to card selection, not the dollar amount charged to the card. REQ-CBCC-004 — Shipping line in order summary shows "FREE" when all eligible shipping is zeroed out by the CBCC discount. REQ-CBCC-005 — Removing or switching away from the Key Rewards Visa reverts shipping to the calculated rate (cbccParcelDiscount drops to $0). REQ-CBCC-006 — cbccParcelDiscount equals shippingResult.parcelShipping (the parcel portion of total shipping). Effective shipping = totalShipping - cbccParcelDiscount. REQ-CBCC-007 — Free shipping promo code SHIP4FREE takes precedence: it zeroes all shipping categories (parcel + WG + doorstep), making the CBCC discount redundant. REQ-CBCC-008 — In a split tender, the CBCC benefit triggers if either the primary or secondary card is a Key Rewards Visa. REQ-CBCC-009 — WS-only: the benefit does not apply to any other brand (PB, WE, PBK, PBT, MG, RJ, GR). CBCC Free Shipping — Requirements > Feature: Key Rew

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CBCC-008_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
