# REQ-MERGE-006: Sign-in from checkout gate: SFL restore is suppressed. The

> Created: 2026-04-13 | Feature: Cart Merge Strategy

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-MERGE-006 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Source ticket: PATINA-016 When a guest user signs in with items already in their cart, the guest cart takes precedence. No server-side saved cart items are merged in, and the cart total does not change unexpectedly. This is the "guest cart wins" strategy -- the principle is no surprises at the point of purchase. The implementation is straightforward in a client-side simulation: the existing cart state is simply left unchanged when isSignedIn flips to true. Sign-in unlocks address book and saved payment modals but does not add items to the cart. A related behavior: signing in from the cart page (not the checkout gate) may restore 2-3 Save for Later items from the user's account if the SFL list is empty. This is Requirements REQ-MERGE-001 -- Guest cart items are preserved after sign-in. No items are added, removed, or modified. REQ-MERGE-002 -- No server-side saved cart items are merged into the active cart on sign-in. REQ-MERGE-003 -- Cart total does not change on sign-in. The subtotal, tax, and estimated shipping remain identical before and after authentication. REQ-MERGE-004 -- Cart quantity badge in the masthead does not jump on sign-in. REQ-MERGE-005 -- Sign-in from cart page (banner or masthead): SFL restore is allowed. If the SFL list is empty, 2-3 random products from the current brand's catalog are added to SFL (not the cart). REQ-MERGE-006 -- Sign-in from checkout gat

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-MERGE-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
