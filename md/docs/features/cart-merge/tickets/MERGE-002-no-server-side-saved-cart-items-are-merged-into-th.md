# REQ-MERGE-002: No server-side saved cart items are merged into the active

> Created: 2026-04-13 | Feature: Cart Merge Strategy

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-MERGE-002 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Source ticket: PATINA-016 When a guest user signs in with items already in their cart, the guest cart takes precedence. No server-side saved cart items are merged in, and the cart total does not change unexpectedly. This is the "guest cart wins" strategy -- the principle is no surprises at the point of purchase. The implementation is straightforward in a client-side simulation: the existing cart state is simply left unchanged when isSignedIn flips to true. Sign-in unlocks address book and saved payment modals but does not add items to the cart. A related behavior: signing in from the cart page (not the checkout gate) may restore 2-3 Save for Later items from the user's account if the SFL list is empty. This is Description When a guest user signs in with items already in their cart, the guest cart takes precedence. No server-side saved cart items are merged in, and the cart total does not change unexpectedly. This is the "guest cart wins" strategy -- the principle is no surprises at the point of purchase. The implementation is straightforward in a client-side simulation: the existing cart state is simply left unchanged when isSignedIn flips to true. Sign-in unlocks address book and saved payment modals but does not add items to the cart. A related behavior: signing in from the cart page (not the checkout gate) may restore 2-3 Save for Later items from the user's account if the

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-MERGE-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
