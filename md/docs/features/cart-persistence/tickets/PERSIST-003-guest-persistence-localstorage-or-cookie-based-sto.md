# REQ-PERSIST-003: Guest persistence: localStorage or cookie-based. Stores item

> Created: 2026-04-13 | Feature: Cart Persistence

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-PERSIST-003 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Source ticket: PATINA-029 Cart contents should persist across browser sessions for 30 days, with the timer resetting on each visit. Guest users would use localStorage or cookies; signed-in users would use server-side storage. Current state: NOT IMPLEMENTED. Cart state lives entirely in React memory (useReducer in useCart.js) and is lost on page refresh. A previous version (v0.9.99.0) auto-saved/restored all state to localStorage, but this was intentionally removed because it caused stale cart restoration bugs. Cart contents are now transient by design in this simulation. URL deep-link parameters (?scenario=nla, ?preset=..., ?brand=...) can restore Requirements All requirements below are defined but not implemented. They represent the production specification. REQ-PERSIST-001 -- Cart items survive browser close and reopen for up to 30 days. REQ-PERSIST-002 -- The 30-day expiry timer resets on each visit (not from the original add-to-cart date). REQ-PERSIST-003 -- Guest persistence: localStorage or cookie-based. Stores item IDs, quantities, attributes, and selected options. REQ-PERSIST-004 -- Signed-in persistence: server-side cart storage tied to the user account. Survives across devices. REQ-PERSIST-005 -- Expired carts are silently cleared on next visit (no error message, no stale data). REQ-PERSIST-006 -- Cart integrity validated on restore: prices updated to current catalo

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-PERSIST-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
