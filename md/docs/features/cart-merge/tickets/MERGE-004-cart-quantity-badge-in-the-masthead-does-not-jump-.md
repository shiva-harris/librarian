# REQ-MERGE-004: Cart quantity badge in the masthead does not jump on sign-in.

> Created: 2026-04-13 | Feature: Cart Merge Strategy

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-MERGE-004 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Requirements REQ-MERGE-001 -- Guest cart items are preserved after sign-in. No items are added, removed, or modified. REQ-MERGE-002 -- No server-side saved cart items are merged into the active cart on sign-in. REQ-MERGE-003 -- Cart total does not change on sign-in. The subtotal, tax, and estimated shipping remain identical before and after authentication. REQ-MERGE-004 -- Cart quantity badge in the masthead does not jump on sign-in. REQ-MERGE-005 -- Sign-in from cart page (banner or masthead): SFL restore is allowed. If the SFL list is empty, 2-3 random products from the current brand's catalog are added to SFL (not the cart). REQ-MERGE-006 -- Sign-in from checkout gate: SFL restore is suppressed. The handleCheckoutGateComplete() handler sets auth state directly without calling the SFL restore logic. This prevents a scenario where a user with saved items unexpectedly sees thousands of dollars of merchandise appear. REQ-MERGE-007 -- B2B sign-in side-effect: if the user signs in with a B2B email (@b2b.com), protection plans are stripped from all cart items (B2B accounts are ineligible for Allstate protection). A notice is shown. REQ-MERGE-008 -- Sign-in unlocks address book (100 saved addresses, or 537 for B2B accounts) and saved payment card modals. These are auth-gated features, not cart modifications. Cart Merge Strategy > Source ticket: PATINA-016

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-MERGE-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
