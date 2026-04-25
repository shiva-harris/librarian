# UAT — NLA/XBO Inventory Resolution

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs nlaXbo`
> Last generated: 2026-04-04

**Summary:** 24 test cases (P1: 7, P2: 15, P3: 2, P4: 0)

---

## NLA Scenario — Setup

### TC-NLA-001 — Load NLA scenario — trigger button becomes enabled

**Priority:** P1
**Tags:** `smoke`, `flyout`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the NLA scenario via the Patina API | Flyout trigger button is visible after scenario loads |
| 2 | Verify the trigger button is enabled (not disabled) | Trigger button is enabled — scenario loaded cart items with availability issues |

**Notes:** The trigger button is disabled on an empty cart and enabled once a scenario with unavailable items is loaded. This test guards against regressions where the button stays disabled.

---

## NLA Scenario — Group Summary

### TC-NLA-002 — Trigger NLA flyout — group summary screen renders

**Priority:** P1
**Tags:** `smoke`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the NLA scenario | Trigger button is enabled |
| 2 | Click the Trigger Flyout button | Flyout panel is visible with group summary copy describing unavailable items |

**Notes:** The flyout slides in from the right. In grouped mode, the first screen is the group summary listing all NLA items before drilling into individual resolution.

---

## NLA Scenario — Item Detail

### TC-NLA-003 — Group summary → navigate to item detail screen

**Priority:** P1
**Tags:** `smoke`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered
- Flyout already triggered (group summary is visible)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load scenario and trigger flyout | Scenario loaded |
| 2 | Trigger the flyout | Group summary screen is showing |
| 3 | Click "See Alternatives" or "Resolve" to enter item detail view | Item detail screen is visible with the single NLA item displayed |

**Notes:** From the group summary, the user clicks a CTA to drill into individual item resolution. In grouped mode this is "See Alternatives" or "Resolve" in the footer.

---

## NLA Scenario — Alternatives

### TC-NLA-004 — Item detail — alternatives panel shows replacement products

**Priority:** P1
**Tags:** `smoke`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered
- Flyout triggered, item detail screen open

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load scenario, trigger flyout, navigate past group summary to item detail | Item detail or alternatives content is visible in the flyout |
| 2 | Verify at least one alternative product card is rendered | At least one alternative product with a selection button is visible |

**Notes:** The NLA item detail screen shows up to 4 in-stock alternatives in carousel/stacked/grid layout depending on the suggestionLayout setting. At least one must render.

---

## NLA Scenario — Resolution

### TC-NLA-005 — Select alternative — item swapped in cart

**Priority:** P1
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered
- Flyout open at item detail screen with alternatives visible

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the NLA flyout item detail screen | Alternative products with selection buttons are visible |
| 2 | Click the first alternative product to select it | Swap confirmation button becomes active after selecting an alternative |
| 3 | Confirm the swap | Item detail screen for the NLA item is no longer visible — swap completed |

**Notes:** After swapping, the flyout either advances to the next unresolved item or closes if all items are resolved. A toast notification confirms the swap.

---

### TC-NLA-006 — Remove NLA item from flyout

**Priority:** P1
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered
- Flyout open at item detail screen

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the NLA flyout | NLA flyout is visible |
| 2 | Click the Remove button in the flyout footer | NLA item detail screen is gone — item was removed and flyout advanced or closed |

**Notes:** Removed items are permanently deleted from the order — not moved to Save for Later. If this was the only unavailable item, the flyout closes automatically.

---

### TC-NLA-007 — Keep NLA item — reserve for when restocked

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered
- Flyout open at item detail screen

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the NLA flyout | NLA flyout is showing the out-of-stock item |
| 2 | Click "Keep" to reserve the item and accept the wait | Item detail screen advances or flyout closes — item retained in order |

**Notes:** NLA items can optionally have a Keep path depending on the ctaPriority setting. If "Keep" is not visible, use the Remove or Swap path instead.

---

### TC-NLA-008 — All NLA items resolved — flyout closes automatically

**Priority:** P1
**Tags:** `smoke`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded — exactly 1 NLA item
- Flyout is open at the NLA item detail screen

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the NLA flyout with 1 item to resolve | Flyout shows the single NLA item |
| 2 | Remove the NLA item (resolves the last outstanding item) | Flyout panel closes after the last item is resolved |

**Notes:** When every unavailable item has been resolved (removed, swapped, or kept), the flyout closes automatically without any explicit close action from the user.

---

## Backorder Scenario — Setup

### TC-NLA-009 — Load backorder scenario and trigger flyout

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Backorder scenario loaded (1 backorder item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `backorder`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the backorder scenario | Trigger button is enabled after backorder scenario loads |
| 2 | Trigger the backorder flyout | Backorder flyout shows copy about updated delivery timeline (positive tone) |

---

## Backorder Scenario — Copy

### TC-NLA-010 — Backorder item shows "REVISED ESTIMATE" badge — not "BACKORDERED"

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Backorder scenario loaded (1 backorder item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered
- Default backorderTone = "positive" (the Patina default)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `backorder`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the backorder flyout via screen ID | "REVISED ESTIMATE" badge is visible on the backorder item card |
| 2 | Verify the word "BACKORDERED" does not appear anywhere in the flyout | The word "BACKORDERED" is not visible in the flyout (positive tone active) |

**Notes:** The positive backorderTone (Patina default) replaces "BACKORDERED" with "REVISED ESTIMATE" and reframes all copy optimistically. The "standard" tone (shows "backordered") is only available via Control Panel toggle for demo contrast.

---

### TC-NLA-011 — Backorder item shows estimated restock date

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Backorder scenario loaded (1 backorder item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `backorder`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the backorder flyout at the item detail screen | An estimated restock or ship date is shown for the backorder item |

**Notes:** The backorder date is computed as an ISO timestamp ~75 days from "today" in scenarios.js using isoFromNow(). The rendered date is formatted as "Month Year" via formatBackorderDate().

---

## Backorder Scenario — Resolution

### TC-NLA-012 — Keep backordered item — commits to longer delivery wait

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Backorder scenario loaded (1 backorder item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `backorder`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the backorder flyout | Backorder flyout is showing the item with delivery estimate copy |
| 2 | Click "Keep" to accept the extended delivery timeline | Flyout advances or closes — item retained with extended delivery |

**Notes:** For the single-item backorder scenario, keeping the item resolves the flyout and the item stays in the cart with its updated delivery estimate.

---

### TC-NLA-013 — Remove backordered item from flyout

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Backorder scenario loaded (1 backorder item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `backorder`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the backorder flyout | Backorder flyout is visible |
| 2 | Click "Remove" to remove the backordered item | Flyout closes or advances after the backorder item is removed |

---

## Partial Availability Scenario — Setup

### TC-NLA-014 — Load partial scenario — flyout shows partial availability items

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Partial availability scenario loaded (1 partial item with qty=4, availableQty=2)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `partial`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the partial availability flyout via screen ID | Flyout shows copy indicating only partial quantity is available |

**Notes:** The partial scenario has an item ordered at qty=4 with availableQty=2. The flyout shows how many units are actually in stock.

---

## Partial Availability Scenario — Resolution

### TC-NLA-015 — Reserve partial quantity — qty updated in cart

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Partial availability scenario loaded (1 partial item with qty=4, availableQty=2)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `partial`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the partial availability flyout | Partial availability flyout is showing the item with reduced stock |
| 2 | Click "Update Qty" or "Take What's Available" to reserve the available quantity | Partial item detail screen closes — cart qty updated to available amount |

**Notes:** The reserve partial button text uses "Update Qty to X for $Y" format (where X is availableQty and Y is the updated price). After clicking, the item stays in the cart with the reduced quantity.

---

## Partial Availability Scenario — Copy

### TC-NLA-016 — Partial availability — warning shows full quantity unavailable

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Partial availability scenario loaded (1 partial item with qty=4, availableQty=2)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `partial`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the partial availability flyout | Warning copy explains the requested quantity cannot be filled in full
    > *Note: The partial scenario requests qty=4 but only 2 are in stock. The UI must clearly communicate the discrepancy.* |

---

## Worst Case Scenario

### TC-NLA-017 — Worst case — flyout shows mix of NLA and backorder items

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Worst case scenario loaded (4 NLA, 2 partial, 3 backorder, 4 available)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `worstCase`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the worst case flyout via screen ID | Flyout is open and shows inventory issues (NLA, backorder, or partial) |

**Notes:** Worst case loads 4 NLA + 2 partial + 3 backorder items. The flyout groups them: NLA first, then backorder, then partial. Test verifies the flyout renders without errors.

---

### TC-NLA-018 — Worst case — resolve NLA group, flyout advances to backorder group

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Worst case scenario loaded (4 NLA, 2 partial, 3 backorder, 4 available)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `worstCase`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the worst case flyout | Flyout starts at NLA group summary (NLA is processed first) |
| 2 | Click "Remove All" NLA items to clear the NLA group | Flyout advances to the backorder group after NLA items are resolved |

**Notes:** After removing all NLA items, the flyout automatically advances to the backorder group. The group navigation is sequential: NLA → Backorder → Partial.

---

### TC-NLA-019 — Worst case — resolve all items, flyout closes with confirmation toast

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item — simplest path to "all resolved")
- Flyout triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open NLA flyout (single item — quickest path to all-resolved) | NLA flyout is open |
| 2 | Remove the single NLA item to trigger all-resolved state | Confirmation toast appears after all items are resolved and flyout closes |

**Notes:** Using the single-item NLA scenario for this assertion because it reaches "all resolved" in the fewest steps. The worst-case scenario requires resolving 9 items across 3 groups — tested separately in TC-NLA-017 and TC-NLA-018.

---

## Confirmation Toasts

### TC-NLA-020 — Swap confirmation toast appears after item swap

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open NLA flyout at item detail screen | Alternative selection buttons visible |
| 2 | Select the first alternative | Swap CTA becomes active |
| 3 | Confirm the swap | Swap confirmation toast is visible after the swap completes |

---

### TC-NLA-021 — Remove confirmation toast appears after item removal

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded (1 NLA item, 3 available items)
- Styling mode: Patina
- Flyout has not yet been triggered

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open NLA flyout | NLA flyout is showing |
| 2 | Click Remove to remove the NLA item | Remove confirmation toast is visible after item is removed from order |

---

### TC-NLA-022 — Confirmation toast auto-dismisses after timeout

**Priority:** P2
**Tags:** `regression`, `flyout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA scenario loaded, flyout triggered and resolved (removed item)
- Confirmation toast is visible

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Trigger toast by removing the NLA item | Flyout is open |
| 2 | Remove the item to trigger the toast | Toast appears after removal |
| 3 | Wait for the toast auto-dismiss timeout (4 seconds) | Toast has auto-dismissed after 4 seconds
    > *Note: Toast timeout is approximately 4 seconds. Allow 4.5 seconds to avoid flakiness from minor timing variance.* |

---

## Edge Cases — Keyboard Navigation

### TC-NLA-023 — Escape key closes the flyout

**Priority:** P3
**Tags:** `flyout`, `a11y`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA flyout is open
- No alternative is selected (nothing partially committed)

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the NLA flyout | Flyout is open |
| 2 | Press Escape key | Flyout closes after Escape is pressed
    > *Note: The NLA flyout is technically blocking — Escape should not bypass resolution. If the flyout does NOT close on Escape (by design), update this test to VISIBLE and note the blocking behavior.* |

---

### TC-NLA-024 — Tab key cycles focus within flyout (focus trap)

**Priority:** P3
**Tags:** `flyout`, `a11y`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- NLA flyout is open
- Focus is inside the flyout panel

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Scenario: `nla`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the NLA flyout and wait for focus to land inside it | Flyout is open with focus inside the panel |
| 2 | Press Tab several times to cycle through interactive elements within the flyout | Focus remains inside the flyout panel — does not escape to the background page
    > *Note: WCAG 2.1 SC 2.1.2: No Keyboard Trap — focus must remain trapped inside the modal until dismissed. Use useFocusTrap.js which is implemented for all modals. Verify focus does not reach elements behind the flyout overlay.* |

---
