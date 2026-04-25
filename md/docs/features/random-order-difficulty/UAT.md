# UAT Script: Random Order Difficulty

> Created: 2026-03-29 | Feature key: ROD

**Feature:** Random Order Difficulty (1% Flyout Trigger)
**Components:** `src/App.jsx` (maybeInjectOrderDifficulty), `src/data/scenarios.js` (generateRandomDifficulty, ORDER_DIFFICULTY_PROBABILITY)
**Dev API:** N/A (probabilistic trigger on Proceed to Checkout)

---

## Overview

Random Order Difficulty introduces a ~1% chance that clicking "Proceed to Checkout" (or completing checkout sign-in gate) triggers the NLA/XBO inventory resolution flyout, even without loading a scenario preset. This simulates the real-world experience where items become unavailable between adding to cart and checking out. When triggered, 1-3 cart items receive randomly injected availability problems (NLA, backorder, or partial) and the flyout opens on the checkout page. Only fires for non-scenario carts with 2+ items when no flyout is already active.

---

## Test Cases

### Trigger Conditions

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-001 | 1% probability trigger | Cart built via Cart Builder (no scenario), 2+ items, signed in | 1. Build a cart with 3+ items via Cart Builder <br> 2. Click "Proceed to Checkout" 100+ times (or patch ORDER_DIFFICULTY_PROBABILITY to 1.0 for testing) | Approximately 1 in 100 attempts triggers the flyout instead of normal checkout navigation |
| TC-ROD-002 | Flyout appears on checkout page | Trigger fires | 1. When the 1% roll succeeds | Page navigates to checkout, then after ~100ms delay the NLA/XBO flyout opens with injected availability problems |
| TC-ROD-003 | Cart items receive availability problems | Trigger fires | 1. Observe flyout items | 1-3 cart items have been injected with NLA, backorder, or partial availability. At least 1 item remains unaffected (available) |
| TC-ROD-004 | Normal checkout on 99% | Cart has items, signed in | 1. Click "Proceed to Checkout" (typical case) | Checkout page loads normally without flyout. No items have availability changes |

### Guard Conditions (Should NOT Trigger)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-005 | Scenario cart — no injection | NLA/Backorder/Partial/Worst Case scenario loaded | 1. Load scenario via `__PATINA.loadScenario('nla')` <br> 2. Click Proceed to Checkout | Random difficulty does NOT trigger (scenario carts have their own flyout triggers). `activeScenarioId` is truthy, so maybeInjectOrderDifficulty returns false |
| TC-ROD-006 | Flyout already showing — no injection | Flyout is currently open | 1. Have the flyout open <br> 2. Somehow re-trigger checkout | Does not inject. `flyoutState.showFlyout` is true, so function returns false |
| TC-ROD-007 | Flyout already triggered — no injection | Flyout was previously triggered | 1. Already triggered flyout (flyoutTriggered = true) | Does not re-inject. Guard prevents double-trigger |
| TC-ROD-008 | Single item cart — no injection | Cart has only 1 item | 1. Build cart with 1 item <br> 2. Click Proceed to Checkout (even with probability = 1.0) | Never triggers. `generateRandomDifficulty` requires at least 2 items (1 to break, 1 to remain available). Returns null |
| TC-ROD-009 | Empty cart — no injection | Cart is empty | 1. Click Proceed to Checkout | Cannot proceed (no items). Function never called |

### Injection Types

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-010 | NLA injection | Trigger fires | 1. Observe injected items in flyout | Some items marked as "No Longer Available" — can be removed or swapped |
| TC-ROD-011 | Backorder injection | Trigger fires | 1. Observe injected items | Some items marked as backordered with extended delivery date — can be removed, swapped, or kept |
| TC-ROD-012 | Partial availability injection | Trigger fires | 1. Observe injected items | Some items show partial availability (e.g., "Only 2 of 4 available") — can accept reduced qty, remove, or swap |
| TC-ROD-013 | Eligible items only | Trigger fires, cart has donations and items with existing availability | 1. Observe which items were affected | Only items without existing availability problems and not donations are eligible for injection |

### Trigger Points

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-014 | Trigger on signed-in Proceed to Checkout | Signed in, cart has 2+ builder items | 1. Click "Proceed to Checkout" | maybeInjectOrderDifficulty is called. If roll succeeds, flyout opens on checkout |
| TC-ROD-015 | Trigger on checkout gate sign-in | Not signed in, cart has items | 1. Click "Proceed to Checkout" (opens sign-in gate) <br> 2. Sign in via the gate | After sign-in, maybeInjectOrderDifficulty is called. If roll succeeds, flyout opens instead of normal navigation |
| TC-ROD-016 | Trigger on checkout gate guest | Not signed in, cart has items | 1. Click "Proceed to Checkout" <br> 2. Choose "Guest Checkout" | After guest checkout selection, maybeInjectOrderDifficulty is called. If roll succeeds, flyout opens |

### Flyout Resolution After Random Difficulty

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-017 | Resolve all items — continue checkout | Flyout opened via random difficulty | 1. Resolve each affected item (remove, swap, or keep) | Flyout closes. Toast notification summarizes changes. Checkout page is usable with updated cart |
| TC-ROD-018 | Remove all affected items | Flyout opened, all items NLA | 1. Remove all affected items | If cart still has items, continue normally. If cart is empty, redirect to empty cart |
| TC-ROD-019 | Swap affected items | Flyout opened | 1. Swap each affected item with an alternative | Original items replaced. Checkout continues with replacement items |

### Furniture Checkout Routing

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-020 | Random difficulty with furniture routing | Patina mode, cart has White Glove items | 1. Click Proceed to Checkout (no random trigger) | If random difficulty does NOT fire, routes to furniture checkout automatically. Only if the random difficulty check returns false does the routing logic proceed |
| TC-ROD-021 | Random difficulty overrides furniture routing | Patina mode, cart has White Glove items, random trigger fires | 1. Click Proceed to Checkout (1% fires) | Navigates to standard checkout page with flyout. Random difficulty always navigates to 'checkout' regardless of cart contents. |

### Probability Constant

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-022 | ORDER_DIFFICULTY_PROBABILITY value | N/A | 1. Inspect `src/data/scenarios.js` | Constant is `0.01` (1 in 100) |
| TC-ROD-023 | Roll mechanics | N/A | 1. Read code: `Math.random() > ORDER_DIFFICULTY_PROBABILITY` | When Math.random() returns a value <= 0.01, the difficulty triggers. This happens ~1% of the time |

### Edge Cases

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-024 | All eligible items already have availability | Cart items all have existing availability issues | 1. Manually set availability on all items <br> 2. Trigger with probability = 1.0 | `generateRandomDifficulty` filters to eligible items. If none are eligible, returns null. No flyout triggered |
| TC-ROD-025 | Cart with only donations | Cart has 3 donation items | 1. Trigger with probability = 1.0 | Donations are excluded from injection. No eligible items. Returns null |
| TC-ROD-026 | Mixed eligible and ineligible | Cart has 5 items: 2 donations, 3 regular | 1. Trigger fires | Only the 3 regular items are eligible for injection. 1-3 of them receive problems |
| TC-ROD-027 | Scroll to top after trigger | Trigger fires | 1. Observe page position | `window.scrollTo(0, 0)` is called after navigating to checkout, before flyout opens |

---

## Technical Notes

- The probability constant `ORDER_DIFFICULTY_PROBABILITY` is exported from `src/data/scenarios.js` and set to `0.01`
- `generateRandomDifficulty(cartItems)` requires at least 2 items, filters out donations and items with existing availability, randomly selects 1-3 items, and assigns random availability types (NLA, backorder, partial)
- The flyout is triggered via `flyoutLogic.triggerFlyout()` with a 100ms delay after `setCurrentPage('checkout')` to allow cart state to settle
- The function is called at three points: signed-in Proceed to Checkout, checkout gate sign-in, and checkout gate guest checkout

---

## Additional Test Cases -- Weighted Difficulty Profiles (REQ-ROD-006)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-028 | DIFFICULTY_WEIGHTS has 6 profiles | N/A | 1. Inspect `DIFFICULTY_WEIGHTS` in scenarios.js. | 6 profiles defined: NLA (35%), backorder (30%), partial (20%), NLA+backorder (8%), NLA+partial (4%), backorder+partial (3%). Weights sum to 1.0. |
| TC-ROD-029 | Single-type NLA profile | Trigger fires, NLA profile selected | 1. Force NLA profile (patch for testing). | Exactly 1 item gets `availability: 'nla'`. No backorder or partial on other items. |
| TC-ROD-030 | Single-type backorder profile | Trigger fires, backorder profile | 1. Force backorder profile. | Exactly 1 item gets `availability: 'backorder'` with `backorderDate` 30-90 days out. |
| TC-ROD-031 | Single-type partial profile | Trigger fires, partial profile, item qty > 1 | 1. Force partial profile. | Exactly 1 item gets `availability: 'partial'` with `availableQty` at ~50% of ordered qty. |
| TC-ROD-032 | Combination NLA+backorder profile | Trigger fires, NLA+backorder selected | 1. Force combination profile. Cart has 4+ items. | 1-2 items affected: one with NLA, one with backorder. Mixed types in same flyout. |
| TC-ROD-033 | Combination NLA+partial profile | Trigger fires, NLA+partial | 1. Force combination profile. | 1-2 items affected with mixed NLA and partial availability. |
| TC-ROD-034 | Combination backorder+partial profile | Trigger fires, backorder+partial | 1. Force combination profile. | 1-2 items affected with mixed backorder and partial. |
| TC-ROD-035 | pickWeighted uses cumulative weights | N/A | 1. Inspect `pickWeighted()` logic. | Uses cumulative weight comparison: random value compared against running sum of weights. First profile whose cumulative weight exceeds the random value is selected. |

---

## Additional Test Cases -- Partial Fallback to NLA (REQ-ROD-009)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-036 | Partial on qty=1 falls back to NLA | Cart with item at qty 1, partial profile forced | 1. Force partial difficulty on a qty-1 item. | Item gets `availability: 'nla'` instead of partial (partial is meaningless at qty 1). |
| TC-ROD-037 | Partial on qty=2 works normally | Cart with item at qty 2, partial forced | 1. Force partial on qty-2 item. | Item gets `availability: 'partial'` with `availableQty: 1` (max(1, floor(2*0.5)) = 1). |
| TC-ROD-038 | Partial on qty=5 | Cart with item at qty 5 | 1. Force partial. | `availableQty: 2` (max(1, floor(5*0.5)) = 2). |

---

## Additional Test Cases -- Affected Item Count (REQ-ROD-011)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-039 | Single-type affects exactly 1 item | Single-type profile, 5 items in cart | 1. Trigger fires with NLA profile. | Exactly 1 item affected. 4 items remain available. |
| TC-ROD-040 | Combination affects 1-2 items | Combination profile, 5 items | 1. Trigger fires with NLA+backorder. | 1 or 2 items affected (randomly). Remaining items available. |
| TC-ROD-041 | maxAffected respects cart size | 2 items in cart, combination profile | 1. Trigger fires. | Maximum 1 item affected (cartItems.length - 1 = 1). Cannot affect both items. |
| TC-ROD-042 | maxAffected respects eligible count | 4 items in cart, 2 are donations, combination profile | 1. Trigger fires. | Maximum 2 eligible items. At most 1 can be affected (eligible.length - 1 is not the limit; it is min(types.length, eligible.length, cartItems.length - 1)). At least 1 item remains available. |
| TC-ROD-043 | Eligible items shuffled randomly | 5 identical eligible items | 1. Trigger multiple times (patch probability). | Different items are selected each time due to random shuffling before selection. |

---

## Additional Test Cases -- Backorder Date (REQ-ROD-008)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-044 | Backorder date format | Item injected with backorder | 1. Observe backorder date in flyout. | Date formatted as "Mon. Day, Year" (e.g., "Jun. 15, 2026"). |
| TC-ROD-045 | Backorder date range 30-90 days | Multiple backorder injections | 1. Trigger backorder multiple times. | Dates range from 30 to 90 days in the future from today. |

---

## Additional Test Cases -- Cart Update and Flyout Trigger (REQ-ROD-010)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| TC-ROD-046 | Cart items replaced with injected versions | Trigger fires | 1. Observe cart state after injection. | `cart.setItems()` called with updated items containing availability fields. Original items replaced. |
| TC-ROD-047 | Page navigates to checkout | Trigger fires | 1. Observe current page. | `setCurrentPage('checkout')` called. Page shows checkout content. |
| TC-ROD-048 | Window scrolls to top | Trigger fires | 1. Observe scroll position. | `window.scrollTo(0, 0)` called after navigation. Page starts at top. |
| TC-ROD-049 | 100ms delay before flyout | Trigger fires | 1. Observe timing. | Cart state settles for 100ms before `flyoutLogic.triggerFlyout()` is called. Flyout does not open before cart is updated. |
| TC-ROD-050 | Callback returns true | Trigger fires | 1. Check return value. | `maybeInjectOrderDifficulty` returns `true` to signal the checkout transition was intercepted. Normal navigation does not proceed. |
