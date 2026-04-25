# Screen ID Navigation API — Requirements


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

> Feature: SID-NAV | Status: Implementation | Priority: High

---

## Overview

Every screen state in Patina (page, modal, flyout, overlay, and distinct UI state) should
be addressable by a unique Screen ID. The `window.__PATINA` API exposes a `goToScreenId(id)`
method that navigates directly to that state -- setting the right page, opening the right
modal, loading the right scenario, and configuring the right settings.

This system transforms the existing Screen ID debug badges from a passive labeling system
into an active navigation API. Any state visible in Patina can be reached with a single
function call or URL parameter.

---

## Goals

1. **Instant navigation** -- Jump to any screen state in one call, no UI traversal required
2. **URL addressability** -- Every screen state reachable via `?screenId=MODAL-PAYMENT`
3. **Comprehensive registry** -- Every page, modal, flyout, and styling combination registered
4. **Self-documenting** -- `listScreenIds()` and `getScreenId(id)` for discovery
5. **Backwards compatible** -- Existing `__PATINA` methods continue to work unchanged

---

## Functional Requirements

### SID-NAV-001: Screen ID Registry

A centralized registry (`src/data/screenIds.js`) maps every Screen ID string to the state
configuration needed to reach that screen. Each entry specifies:

- `page` -- Which page to navigate to (cart, checkout, confirmation, etc.)
- `setup` -- A function that configures settings, loads scenarios, etc.
- `modal` -- Which modal to open after page navigation
- `flyout` -- Which flyout panel to open
- `scenario` -- Which scenario to load before navigation
- `triggerFlyout` -- Whether to trigger the NLA/XBO flyout after scenario load
- `signInScreen` -- Which sign-in gate screen to show

### SID-NAV-002: goToScreenId(id)

`window.__PATINA.goToScreenId(id)` accepts a Screen ID string and:

1. Closes any open modals/flyouts
2. Loads the required scenario (if specified)
3. Navigates to the target page
4. Runs the setup function (if specified)
5. Opens the target modal (if specified, with a short delay for page render)
6. Triggers the flyout (if specified, with a longer delay for scenario load)
7. Opens the sign-in gate to a specific screen (if specified)

Unknown IDs log a warning to the console and return without action.

### SID-NAV-003: listScreenIds()

`window.__PATINA.listScreenIds()` returns an array of all registered Screen ID strings.
Useful for discovery and tooling.

### SID-NAV-004: getScreenId(id)

`window.__PATINA.getScreenId(id)` returns the registry entry for a given Screen ID,
or `undefined` if not found. Useful for inspecting what a Screen ID does before navigating.

### SID-NAV-005: URL Parameter Support

The URL parameter `?screenId=<ID>` is recognized on page load and automatically calls
`goToScreenId()` after the app mounts. This allows bookmarking and sharing specific
screen states.

- The `screenId` param takes precedence over other URL params when present
- After navigation, the URL is updated to reflect the resulting state (not the screenId
  param itself), so refreshing lands on the same visual state

### SID-NAV-006: Screen ID Categories

Screen IDs are organized into these categories:

| Category | ID Prefix | Examples |
|----------|-----------|----------|
| Cart page states | `CART-` | `CART-EMPTY`, `CART-FILLED`, `CART-PATINA-DARK` |
| Checkout page states | `CHECKOUT-` | `CHECKOUT-DEFAULT`, `CHECKOUT-PATINA` |
| Furniture checkout | `FURNITURE-` | `FURNITURE-CHECKOUT`, `FURNITURE-CHECKOUT-DARK` |
| Confirmation pages | `CONFIRMATION-` | `CONFIRMATION-DEFAULT`, `CONFIRMATION-PATINA` |
| Modals | `MODAL-` | `MODAL-ADDR-LIST`, `MODAL-PAY-DEFAULT` |
| Sign-in gate screens | `MODAL-CHECKOUT-GATE-` | `MODAL-CHECKOUT-GATE`, `MODAL-CHECKOUT-GATE-PASSWORD` |
| Sign-in modal screens | `MODAL-SIGNIN-` | `MODAL-SIGNIN-EMAIL`, `MODAL-SIGNIN-PASSWORD` |
| Flyout panels | `FLYOUT-` | `FLYOUT-NLA`, `FLYOUT-STORE-PICKER` |
| Dev tools | `DEV-` | `DEV-MASTER-CARD-LIST`, `DEV-ANALYTICS-PANEL` |

### SID-NAV-007: Styling Mode Variants

Key pages have variants for each styling mode and dark mode combination:

- `*-PATINA` -- Patina styling mode
- `*-PATINA-DARK` -- Patina + dark mode
- `*-CURRENT-DESIGN` -- Today styling mode

### SID-NAV-008: New Screen ID Rule

Every new page, modal, flyout, overlay, or distinct UI state added to Patina must be
registered in `src/data/screenIds.js` with a unique ID and the setup required to reach it.
The Screen ID must also be rendered via the `<ScreenID>` component so it is visible in
dev mode. Adding the Screen ID is part of the same PR as the feature code.

---

## Non-Functional Requirements

- No additional npm dependencies
- No performance impact on initial page load (registry is a static object)
- URL parameter parsing is synchronous and happens during mount
- All Screen IDs use UPPER-KEBAB-CASE (`CART-PATINA-DARK`, not `cartPatinaDark`)

---

## Files Affected

| File | Change |
|------|--------|
| `src/data/screenIds.js` | New file -- Screen ID registry |
| `src/App.jsx` | Add `goToScreenId`, `listScreenIds`, `getScreenId` to `window.__PATINA`; handle `screenId` URL param on mount |
| `src/utils/urlParams.js` | Add `screenId` to URL parameter parsing |
| `docs/reference/SCREEN-IDS.md` | Update with navigation API documentation |
| `docs/reference/PATINA-API.md` | Add new API methods |
| `CLAUDE.md` | Add "Every Screen Gets a Screen ID" coding rule |
