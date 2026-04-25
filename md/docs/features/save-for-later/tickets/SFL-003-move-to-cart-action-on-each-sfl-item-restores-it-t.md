# REQ-SFL-003: "Move to Cart" action on each SFL item restores it to the active

> Created: 2026-04-13 | Feature: Save for Later

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-SFL-003 |
| **Epic** | Cart Operations |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

> Source tickets: PATINA-056, PATINA-057, PATINA-058 Move items between the active cart and a Save for Later (SFL) list. SFL items are excluded from all cart calculations (subtotal, tax, shipping, quantity count). The SFL list displays in two modes -- horizontal card carousel or full-width list rows -- and appears on both the filled cart page and the empty cart page. On sign-in from the cart page (not the checkout gate), 2-3 items are restored from the user's account if the SFL list is empty. This is a simulation -- SFL state lives in React memory (useState in App.jsx) and is lost on page refresh. There is no localStorage or server-side persistence. Requirements REQ-SFL-001 -- "Save for Later" action link on each cart item row (hidden for special items: gift cards, swatches, donations). REQ-SFL-002 -- Moving an item to SFL removes it from the cart and preserves all attributes (price, quantity, personalization, protection plan, delivery type). REQ-SFL-003 -- "Move to Cart" action on each SFL item restores it to the active cart with all original attributes. REQ-SFL-004 -- "Remove" action on each SFL item permanently deletes it from the SFL list. REQ-SFL-005 -- SFL items excluded from subtotal, tax, shipping calculations, and the cart quantity badge count. REQ-SFL-006 -- Two display modes controlled by savedForLaterDisplay setting: - 'rows' (default): full-width list rows matching

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-SFL-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
