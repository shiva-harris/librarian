# UAT Script: Concierge Inventory Resolution

> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Concierge Inventory Resolution
**Scope:** Patina mode only (Today uses the standard flyout)

---

## In This Release

### Release Notes

- Patina mode now features the **ConciergePanel**, a redesigned inventory resolution
  experience that feels like a personal shopper, not a system alert.
- When inventory problems are detected (NLA, backorder, partial availability) and the
  styling mode is set to Patina, a warm, conversational slide-in panel replaces the
  standard clinical flyout.
- NLA items are shown with calm "Sold out" text instead of red "OUT OF STOCK" badges.
- The top alternative is presented as "Our recommendation" with a primary CTA, and
  additional alternatives appear as a thumbnail row under "More options."
- Backorder items receive a calm delivery date update instead of a yellow warning badge.
- Partial stock items use solution-first framing: "We have X of Y" rather than
  deficit-focused language.
- Multi-item flows walk through items one at a time with a soft progress indicator.
- All copy is sourced from `getPatinaCopy` with `concierge.*` keys.
- Dark mode uses a warm charcoal palette. Mobile renders as a bottom sheet.
- The standard flyout is completely unchanged for Today modes.
- Business logic is identical across all modes (shared `useFlyoutState` and
  `useFlyoutLogic` hooks).

---

## NLA (No Longer Available) Scenarios

### TC-CON-001 — NLA Single Item: Concierge Panel Appears with Warm Greeting

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-001 |
| **Title** | NLA single item triggers concierge panel with warm greeting |
| **Preconditions** | Styling mode set to Patina. Cart contains at least one item that will be NLA at reservation time. |
| **Steps** | 1. Load the NLA scenario via the control panel or `window.__PATINA.loadScenario('nla')`. <br> 2. Trigger the flyout via the control panel or `window.__PATINA` API. <br> 3. Observe the panel that appears. |
| **Expected Result** | The ConciergePanel slides in from the right. The NLA item is displayed with "Sold out" in muted italic text (no red badge). A warm greeting or intro message appears at the top. The featured alternative is labeled "Our recommendation" with a primary CTA. |

---

### TC-CON-002 — NLA Single Item: Keep Recommended Alternative

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-002 |
| **Title** | Accept the featured recommendation for an NLA item |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open showing an NLA item with a featured recommendation. |
| **Steps** | 1. Click the primary CTA on the "Our recommendation" alternative. <br> 2. Observe the panel behavior and cart. |
| **Expected Result** | The NLA item is replaced with the recommended alternative in the cart. The panel closes (or advances to the next item). A warm confirmation toast appears. Cart totals update to reflect the replacement item's price. |

---

### TC-CON-003 — NLA Single Item: Remove from Order

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-003 |
| **Title** | Remove an NLA item from the order via ConciergePanel |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open showing an NLA item. |
| **Steps** | 1. Click the remove action (e.g., "Remove from order"). <br> 2. Observe the panel behavior and cart. |
| **Expected Result** | The item is permanently removed from the cart (not moved to Save for Later). The panel closes (or advances to the next item). Cart totals update. A confirmation toast appears. |

---

### TC-CON-004 — NLA Single Item: Browse More Options

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-004 |
| **Title** | Browse additional alternatives beyond the featured recommendation |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open showing an NLA item with alternatives. |
| **Steps** | 1. Scroll down past the featured recommendation to the "More options" section. <br> 2. Click one of the thumbnail alternatives. <br> 3. Confirm the swap. |
| **Expected Result** | Up to 3 additional alternatives appear as thumbnails under "More options." Clicking a thumbnail selects it. The swap CTA updates to reflect the selection. Confirming the swap replaces the NLA item with the selected alternative. |

---

## Backorder (XBO) Scenarios

### TC-CON-005 — Backorder Single Item: Keep Waiting

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-005 |
| **Title** | Keep a backordered item with the extended delivery timeline |
| **Preconditions** | Styling mode set to Patina. Cart contains at least one XBO item. ConciergePanel is open. |
| **Steps** | 1. Load the Backorder scenario. <br> 2. Trigger the flyout. <br> 3. Observe the XBO item presentation. <br> 4. Click the keep action (e.g., "I can wait"). |
| **Expected Result** | The XBO item is shown with a calm delivery date message (no yellow warning badge). Clicking keep retains the item in the order with the extended delivery date. The panel closes or advances. No price or quantity changes occur. |

---

### TC-CON-006 — Backorder Single Item: Find Faster Alternative

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-006 |
| **Title** | Swap a backordered item for a faster-shipping alternative |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open showing an XBO item with alternatives. |
| **Steps** | 1. Click the primary CTA on the featured recommendation, or select a thumbnail alternative and confirm the swap. |
| **Expected Result** | The XBO item is replaced with the selected alternative. The replacement item shows a standard (non-delayed) delivery date. Cart totals update. A confirmation toast appears. |

---

## Partial Availability Scenarios

### TC-CON-007 — Partial Stock: Ship Available Quantity

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-007 |
| **Title** | Accept the available quantity for a partially stocked item |
| **Preconditions** | Styling mode set to Patina. Cart contains an item with partial availability (e.g., ordered 5, only 3 in stock). ConciergePanel is open. |
| **Steps** | 1. Load the Partial scenario. <br> 2. Trigger the flyout. <br> 3. Observe the partial availability presentation. <br> 4. Click the accept action (e.g., "Ship what you have"). |
| **Expected Result** | The item is shown with solution-first language (e.g., "We have 3 of the 5 you wanted"). Clicking accept updates the item quantity to the available amount. Cart totals recalculate. The panel closes or advances. |

---

### TC-CON-008 — Partial Stock: Find Replacement

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-008 |
| **Title** | Swap a partially available item for a fully stocked alternative |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open showing a partially available item with alternatives. |
| **Steps** | 1. Select the featured recommendation or a thumbnail alternative. <br> 2. Confirm the swap. |
| **Expected Result** | The partially available item is replaced with the selected alternative at the desired quantity (subject to the alternative's stock). Cart totals update. A confirmation toast appears. |

---

## Worst Case (Mixed) Scenarios

### TC-CON-009 — Worst Case: Walk Through All Items

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-009 |
| **Title** | Resolve a mixed cart with NLA, XBO, and partial items one at a time |
| **Preconditions** | Styling mode set to Patina. Cart contains a mix of NLA, XBO, and partially available items. |
| **Steps** | 1. Load the Worst Case scenario via `window.__PATINA.loadScenario('worstCase')`. <br> 2. Trigger the flyout. <br> 3. Resolve each item one at a time using any combination of remove, swap, keep, or accept partial. |
| **Expected Result** | The ConciergePanel presents items one at a time (not as a batch list). Each item uses the appropriate treatment (muted "Sold out" for NLA, calm date for XBO, solution-first for partial). After each resolution, the panel transitions smoothly to the next item. After the last item, the panel closes with a warm confirmation. |

---

### TC-CON-010 — Worst Case: Progress Indicator Updates

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-010 |
| **Title** | Progress indicator accurately reflects resolution progress |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open with multiple items to resolve. |
| **Steps** | 1. Note the progress indicator (e.g., "1 of 4" or dot indicators). <br> 2. Resolve the first item. <br> 3. Observe the progress indicator update. <br> 4. Continue resolving items and watch the indicator. |
| **Expected Result** | The progress indicator updates after each resolution. It accurately shows current position and total count. The indicator uses muted, understated styling consistent with Patina. |

---

## Mode Switching Scenarios

### TC-CON-011 — Switch to Today: Standard Flyout Appears

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-011 |
| **Title** | Today mode renders the standard flyout, not the ConciergePanel |
| **Preconditions** | Cart contains items with inventory issues. |
| **Steps** | 1. Set styling mode to Today via the control panel. <br> 2. Trigger the flyout. <br> 3. Observe the panel that appears. |
| **Expected Result** | The standard flyout renders with its clinical styling: red "OUT OF STOCK" badges, yellow backorder warnings, "Remove all items" buttons, and standard alternative list. No warm greetings or "Our recommendation" labels appear. |

---

## Dark Mode Scenarios

### TC-CON-013 — Dark Mode: Warm Charcoal Palette

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-013 |
| **Title** | ConciergePanel uses warm charcoal palette in dark mode |
| **Preconditions** | Styling mode set to Patina. Dark mode enabled. Cart contains items with inventory issues. |
| **Steps** | 1. Enable dark mode in the control panel. <br> 2. Trigger the flyout in Patina mode. <br> 3. Inspect the panel colors. |
| **Expected Result** | The ConciergePanel background uses warm charcoal tones (not cool gray or pure black). Text is legible with sufficient contrast (WCAG 2.1 AA). Buttons, thumbnails, and interactive elements are clearly visible. The warm, personal-shopper feel is maintained in the dark treatment. |

---

## Mobile Scenarios

### TC-CON-014 — Mobile: Bottom Sheet Layout

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-014 |
| **Title** | ConciergePanel renders as bottom sheet on mobile viewports |
| **Preconditions** | Styling mode set to Patina. Device preview set to mobile (375px) or browser viewport narrowed. Cart contains items with inventory issues. |
| **Steps** | 1. Enable mobile device preview or narrow the viewport. <br> 2. Trigger the flyout. <br> 3. Observe the panel layout. |
| **Expected Result** | The ConciergePanel renders as a bottom sheet sliding up from the viewport bottom (not from the right). All resolution actions and alternatives are accessible. Content scrolls correctly within the sheet. The warm conversational styling is preserved. |

---

## Random Trigger Scenarios

### TC-CON-015 — 1% Random Trigger: Concierge Appears Naturally

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-015 |
| **Title** | Random inventory trigger renders ConciergePanel in Patina mode |
| **Preconditions** | Styling mode set to Patina. 1% random trigger is enabled. |
| **Steps** | 1. Navigate through checkout until the random trigger fires. <br> 2. Observe the panel that appears. |
| **Expected Result** | The ConciergePanel appears with the same warm, conversational experience as a scenario-triggered flyout. The random trigger is indistinguishable from a real inventory issue. Resolution actions work identically. |

---

## Post-Resolution Scenarios

### TC-CON-016 — Cart Total Updates After Resolution

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-016 |
| **Title** | Cart totals are accurate after resolving items via ConciergePanel |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open with items to resolve. Note the cart subtotal before resolution. |
| **Steps** | 1. Resolve items via any combination of remove, swap, and accept partial. <br> 2. After the panel closes, inspect the cart or order summary. |
| **Expected Result** | Subtotal reflects all removals, swaps, and quantity changes. Tax is recalculated. Shipping costs are recalculated if delivery methods changed. Promo codes are re-evaluated against updated items. |

---

### TC-CON-017 — Confirmation Toast After All Items Resolved

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-017 |
| **Title** | Warm confirmation toast appears after ConciergePanel closes |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open with one or more items. |
| **Steps** | 1. Resolve all items in the ConciergePanel. <br> 2. Observe the toast notification after the panel closes. |
| **Expected Result** | A single summary toast appears confirming the cart was updated. The toast uses warm, conversational copy (sourced from `concierge.*` keys). The toast auto-dismisses after approximately 5 seconds. The toast does not block checkout interactions. |

---

### TC-CON-018 — Close Button Dismisses Panel

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-018 |
| **Title** | Close button dismisses the ConciergePanel |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open. |
| **Steps** | 1. If a close button is available (depending on resolution state), click it. <br> 2. Observe the panel behavior. |
| **Expected Result** | The panel closes smoothly. If unresolved items remain, the close behavior follows the same rules as the standard flyout (blocking if required). If all items are resolved, the panel dismisses cleanly. |

---

## Accessibility Scenarios

### TC-CON-019 — Keyboard Navigation (Tab, Enter, Escape)

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-019 |
| **Title** | ConciergePanel supports full keyboard navigation |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open. |
| **Steps** | 1. Press Tab to cycle through interactive elements. <br> 2. Press Shift+Tab to cycle backwards. <br> 3. Press Enter or Space to activate buttons. <br> 4. Press Escape to attempt dismissal. |
| **Expected Result** | Tab cycles forward through all interactive elements within the panel. Shift+Tab cycles backward. Focus is trapped inside the panel (does not escape to the page behind). Enter/Space activates the focused button or link. Escape follows the same close rules as TC-CON-018. Focus returns to the trigger element when the panel closes. |

---

### TC-CON-020 — Copy Matches patinaCopy Concierge Keys

| Field | Detail |
|-------|--------|
| **ID** | TC-CON-020 |
| **Title** | All visible copy comes from getPatinaCopy concierge.* keys |
| **Preconditions** | Styling mode set to Patina. ConciergePanel is open. |
| **Steps** | 1. Inspect the visible text in the ConciergePanel: greeting, status labels, CTA text, progress text, and confirmation message. <br> 2. Cross-reference with the `concierge.*` keys in `patinaCopy.js`. |
| **Expected Result** | Every piece of user-facing text in the ConciergePanel corresponds to a `concierge.*` key in `getPatinaCopy`. No hardcoded strings appear. Copy is warm and conversational in tone. |
