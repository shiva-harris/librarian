# Cart Persistence

> Source ticket: PATINA-029

## Description

Cart contents should persist across browser sessions for 30 days, with the timer
resetting on each visit. Guest users would use localStorage or cookies; signed-in users
would use server-side storage.

**Current state: NOT IMPLEMENTED.** Cart state lives entirely in React memory
(`useReducer` in `useCart.js`) and is lost on page refresh. A previous version
(v0.9.99.0) auto-saved/restored all state to localStorage, but this was intentionally
removed because it caused stale cart restoration bugs. Cart contents are now transient
by design in this simulation.

URL deep-link parameters (`?scenario=nla`, `?preset=...`, `?brand=...`) can restore
presentation state and pre-built carts, but cannot restore arbitrary user-built cart
contents.

## Requirements

All requirements below are **defined but not implemented**. They represent the
production specification.

1. **REQ-PERSIST-001** -- Cart items survive browser close and reopen for up to 30 days.
2. **REQ-PERSIST-002** -- The 30-day expiry timer resets on each visit (not from the
   original add-to-cart date).
3. **REQ-PERSIST-003** -- Guest persistence: localStorage or cookie-based. Stores item
   IDs, quantities, attributes, and selected options.
4. **REQ-PERSIST-004** -- Signed-in persistence: server-side cart storage tied to the
   user account. Survives across devices.
5. **REQ-PERSIST-005** -- Expired carts are silently cleared on next visit (no error
   message, no stale data).
6. **REQ-PERSIST-006** -- Cart integrity validated on restore: prices updated to current
   catalog prices, out-of-stock items flagged or removed, discontinued items removed
   with a notification.
7. **REQ-PERSIST-007** -- Persistence is transparent to the user -- no explicit "save
   cart" action required.

## What Exists Today

- **`useCart.js`**: `useReducer` with in-memory state. Supports `ADD_ITEM`,
  `REMOVE_ITEM`, `UPDATE_ITEM`, `SET_QUANTITY`, `CLEAR_CART`, `LOAD_CART`, `SET_ITEMS`.
  No storage layer.
- **`App.jsx`**: Cart state initialized empty on every page load. No
  localStorage read/write.
- **URL deep links**: `urlParams.js` parses `?scenario=`, `?preset=`, `?brand=` to
  restore specific demo configurations. These are presentation tools, not true
  persistence.
- **Previous localStorage implementation** (removed in v0.9.99.8): Auto-saved all
  settings and cart state. Removed because it restored stale carts from previous
  demo sessions, causing confusion.

## Setting Keys

No setting keys -- feature is not implemented.

## Copy Keys

No copy keys -- feature is not implemented.

## Screen IDs

No screen IDs specific to persistence.

## Dark Mode Notes

N/A -- persistence is a data layer concern with no UI rendering.

## Mobile Notes

N/A -- persistence would apply identically across all viewports.

## Technical Notes

- **Why not implemented**: Patina is a client-side simulation with no backend. True
  persistence would require either localStorage (removed due to stale-state bugs) or
  a server-side storage layer (out of scope for a prototype).
- **Design decision**: The intentional removal of localStorage persistence reflects a
  deliberate choice: in a demo/presentation tool, starting fresh each session is more
  predictable than carrying forward stale state from a previous demo.
- **If implementing**: The `useCart` reducer is already structured for it. A middleware
  layer between `dispatch` and the reducer could serialize state to localStorage on
  every action, with a read on initialization. The 30-day expiry would be a timestamp
  check against `Date.now()`.
- **Cart merge on sign-in**: Even without persistence, the cart merge strategy
  (PATINA-016) is implemented -- guest cart always wins on sign-in.
