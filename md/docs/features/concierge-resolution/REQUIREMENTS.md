# Requirements: Concierge Inventory Resolution

**Feature:** Concierge Inventory Resolution
**Status:** Implemented
> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5

---

## Overview

When inventory problems are detected (NLA, backorder, partial availability), Patina mode
presents a warm, conversational resolution experience instead of the standard clinical flyout.
The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted
status treatments, and solution-first framing. Today continues to use the
standard flyout unchanged.

**Scope:** Patina mode only. Today is unaffected.

---

## Detailed Requirements

---

### REQ-CON-001 — ConciergePanel Replaces Standard Flyout in Patina Mode

**Requirement:**

When `DS.isPatina` or `DS.isWarm` evaluates to true and the flyout trigger fires,
the ConciergePanel component renders instead of the standard Flyout component. The
ConciergePanel is a slide-in panel from the right side of the viewport with warm,
conversational styling.

**Acceptance Criteria:**
- ConciergePanel renders when `DS.isPatina` or `DS.isWarm` is true.
- Standard Flyout renders when neither condition is true.
- The panel slides in from the right with a smooth transition.
- The panel uses warm typography, generous spacing, and soft color treatments consistent
  with the Patina design language.

---

### REQ-CON-002 — Shared Business Logic Hooks

**Requirement:**

The ConciergePanel uses the same `useFlyoutState` and `useFlyoutLogic` hooks as the
standard flyout. No business logic is duplicated or modified. The ConciergePanel is a
presentation-layer replacement only.

**Acceptance Criteria:**
- ConciergePanel imports and consumes `useFlyoutState` and `useFlyoutLogic` directly.
- No new state management or resolution logic is introduced.
- All resolution actions (remove, swap, keep, accept partial) produce identical cart
  mutations whether executed from the ConciergePanel or the standard flyout.

---

### REQ-CON-003 — NLA Items: Warm "Sold Out" Treatment

**Requirement:**

NLA items in the ConciergePanel are shown with "Sold out" in muted italic text, not the
standard red "OUT OF STOCK" badge. The tone is informational and calm rather than alarming.

**Acceptance Criteria:**
- NLA status displays as muted italic "Sold out" text.
- No red badges, uppercase warnings, or exclamation marks appear.
- Product image, name, and original price are still clearly visible.

---

### REQ-CON-004 — Featured Alternative as "Our Recommendation"

**Requirement:**

When alternatives are available for an NLA or XBO item, the top-ranked alternative is
presented as a featured recommendation with the label "Our recommendation" and a primary
CTA button. This framing positions the alternative as a curated suggestion rather than a
fallback.

**Acceptance Criteria:**
- The first alternative is visually elevated with "Our recommendation" label.
- A primary CTA (e.g., "Choose this instead") is displayed for the featured alternative.
- The featured alternative shows product image, name, price, and delivery estimate.
- Clicking the primary CTA swaps the item (same behavior as standard flyout swap).

---

### REQ-CON-005 — Additional Alternatives as Thumbnail Row

**Requirement:**

Beyond the featured recommendation, remaining alternatives (up to 3 more) are displayed as
a compact thumbnail row under a "More options" label. This keeps the panel focused on the
recommended choice while still providing additional options.

**Acceptance Criteria:**
- Up to 3 additional alternatives appear as thumbnails below the featured recommendation.
- The section is labeled "More options."
- Clicking a thumbnail selects it and updates the swap CTA accordingly.
- Thumbnails show product image and price.

---

### REQ-CON-006 — Backorder Items: Calm Delivery Date Update

**Requirement:**

Backorder (XBO) items are presented with a calm delivery date update rather than a yellow
warning badge. The copy frames the delay as a delivery timeline update, not an error or
problem.

**Acceptance Criteria:**
- XBO status displays as a calm delivery date message (e.g., "Delivery now expected by
  [date]").
- No yellow warning badges, caution icons, or urgent language appear.
- The three resolution options (keep, swap, remove) are presented with warm, clear labels.

---

### REQ-CON-007 — Partial Stock: Solution-First Framing

**Requirement:**

Partial availability items are presented with solution-first language: "We have X of Y"
followed by the resolution options. The framing leads with what is available rather than
what is missing.

**Acceptance Criteria:**
- Partial stock message leads with available quantity (e.g., "We have 3 of the 5 you
  wanted").
- Resolution options are clearly presented: ship what we have, find a replacement, or remove.
- No deficit-focused language (e.g., "2 items short" or "insufficient stock").

---

### REQ-CON-008 — Multi-Item Flow with Soft Progress Indicator

**Requirement:**

When multiple items need resolution, the ConciergePanel walks through items one at a time
with a soft progress indicator (e.g., subtle dots or "1 of 3" text). The experience feels
like a guided conversation, not a queue of error dialogs.

**Acceptance Criteria:**
- Items are presented one at a time, not as a batch list.
- A progress indicator shows current position and total items (e.g., dots, step counter).
- The progress indicator uses muted, understated styling consistent with the Patina palette.
- After resolving one item, the panel transitions smoothly to the next.
- After the last item is resolved, the panel closes with a warm confirmation.

---

### REQ-CON-009 — Copy Sourced from patinaCopy Concierge Keys

**Requirement:**

All user-facing copy in the ConciergePanel is sourced from `getPatinaCopy` using
`concierge.*` keys. No copy is hardcoded in the component. This allows centralized copy
management and future localization.

**Acceptance Criteria:**
- Every label, heading, status message, and CTA in the ConciergePanel uses a
  `concierge.*` key from `getPatinaCopy`.
- No hardcoded strings appear in the ConciergePanel component source.
- Copy keys cover: greeting, NLA status, XBO status, partial status, recommendation label,
  more options label, resolution CTAs, progress text, and confirmation message.

---

### REQ-CON-010 — Dark Mode: Warm Charcoal Palette

**Requirement:**

When dark mode is active, the ConciergePanel renders with a warm charcoal palette instead
of cold gray or pure black. The dark treatment maintains the personal-shopper warmth of the
Patina design language.

**Acceptance Criteria:**
- Dark mode panel background uses warm charcoal tones (not cool gray or pure black).
- Text contrast meets WCAG 2.1 AA requirements against the dark background.
- All interactive elements (buttons, thumbnails, links) remain clearly visible and
  distinguishable.

---

### REQ-CON-011 — Mobile: Bottom Sheet Layout

**Requirement:**

On mobile viewports, the ConciergePanel renders as a bottom sheet, consistent with how
the standard flyout behaves on mobile. The bottom sheet slides up from the bottom of the
viewport.

**Acceptance Criteria:**
- On viewports narrower than the mobile breakpoint, the panel renders as a bottom sheet.
- The bottom sheet slides up from the viewport bottom.
- All resolution actions and alternatives are accessible within the bottom sheet layout.
- Scroll behavior works correctly for content that exceeds the sheet height.

---

### REQ-CON-012 — 1% Random Trigger Compatibility

**Requirement:**

The 1% random inventory trigger (used for demo/testing purposes) works identically with
the ConciergePanel. When in Patina mode and the random trigger fires, the ConciergePanel
renders instead of the standard flyout. No special handling is required.

**Acceptance Criteria:**
- Random trigger fires at the same 1% rate regardless of styling mode.
- In Patina mode, the random trigger renders the ConciergePanel.
- In Today, the random trigger renders the standard flyout.
- Resolution behavior is identical regardless of trigger source.

---

### REQ-CON-013 — Cart Updates After Resolution

**Requirement:**

After all decisions are applied through the ConciergePanel, the cart updates correctly.
Subtotal, tax, shipping, and promo eligibility are recalculated. This is guaranteed by
the shared `useFlyoutLogic` hooks and requires no ConciergePanel-specific logic.

**Acceptance Criteria:**
- Removing an item updates the cart total, tax, and shipping.
- Swapping an item updates the cart with the replacement item's price and delivery.
- Accepting a partial quantity adjusts the line item quantity and recalculates totals.
- Promo codes are re-evaluated against the updated cart contents.

---

### REQ-CON-014 — Standard Flyout Unchanged for Today

**Requirement:**

The standard flyout (Flyout.jsx, FlyoutContainer.jsx, and all child components) is
completely unchanged for Today styling mode. The ConciergePanel is
additive; it does not modify existing flyout behavior.

**Acceptance Criteria:**
- Today mode renders the standard flyout with no visual or behavioral changes.
- 
- No regressions in standard flyout functionality after ConciergePanel is added.

---

### REQ-CON-015 — Accessibility: ARIA Roles, Focus Management, Keyboard Navigation

**Requirement:**

The ConciergePanel meets WCAG 2.1 AA accessibility requirements. It uses proper ARIA
roles, manages focus correctly, and supports full keyboard navigation.

**Acceptance Criteria:**
- The panel has `role="dialog"` and `aria-modal="true"`.
- Focus is trapped within the panel while it is open (Tab/Shift+Tab cycle).
- Focus moves to the panel when it opens and returns to the trigger element when it closes.
- All interactive elements are reachable via keyboard (Tab, Enter, Space, Escape).
- Escape key closes the panel (if allowed by the resolution state).
- Screen readers announce the panel opening, item status, and resolution options.
- Color contrast ratios meet WCAG 2.1 AA minimums (4.5:1 for normal text, 3:1 for large).

---

## Dependencies

| Dependency | File | Notes |
|------------|------|-------|
| Flyout state management | `src/hooks/useFlyoutState.js` | Shared reducer with 28 fields; ConciergePanel consumes, does not modify |
| Flyout business logic | `src/hooks/useFlyoutLogic.js` | Trigger, navigate, resolve actions; ConciergePanel calls these directly |
| Concierge copy | `src/data/patinaCopy.js` | All `concierge.*` keys for warm, conversational UI text |
| Scenario data | `src/data/scenarios.js` | Pre-built carts (NLA, Backorder, Partial, Worst Case) |
| Alternatives data | `src/data/alternatives.js` | Replacement items keyed by itemNum |
| Design System | `src/utils/ds.js` | `DS.isPatina` / `DS.isWarm` gate the ConciergePanel rendering |
