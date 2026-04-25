# Requirements: NLA / XBO Inventory Resolution in Checkout

**Epic:** Inventory Resolution Flyout
**Status:** Implemented
> Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5

---

## Ticket Summary

| Ticket | User Story | Priority |
|--------|-----------|----------|
| JIRA-001 | Flyout shell: blocking right-panel overlay | P0 |
| JIRA-002 | NLA item detection and display | P0 |
| JIRA-003 | NLA item removal | P0 |
| JIRA-004 | NLA item swap with in-stock alternative | P0 |
| JIRA-005 | XBO item detection and display | P0 |
| JIRA-006 | XBO item removal | P0 |
| JIRA-007 | XBO item swap with in-stock alternative | P0 |
| JIRA-008 | XBO item keep with extended delivery | P0 |
| JIRA-009 | Partial availability detection and display | P0 |
| JIRA-010 | Partial availability: accept reduced quantity | P0 |
| JIRA-011 | Partial availability: remove item | P0 |
| JIRA-012 | Partial availability: swap for alternative | P0 |
| JIRA-013 | Group summary screen for multiple affected items | P0 |
| JIRA-014 | Alternatives engine: sourcing and display | P0 |
| JIRA-015 | Express Checkout: trigger on page load | P0 |
| JIRA-016 | SPARC Checkout: trigger after shipping address | P0 |
| JIRA-017 | SPARC Checkout: re-trigger on quantity change | P1 |
| JIRA-018 | Toast notification after resolution | P1 |
| JIRA-019 | Order totals recalculation after resolution | P0 |
| JIRA-020 | Empty cart handling: all items removed | P1 |
| JIRA-021 | Single-brand pilot rollout and feature flag | P0 |

---

## Detailed Requirements

---

### JIRA-001 — Flyout Shell: Blocking Right-Panel Overlay

**User Story:** As a customer in checkout, I want to see a clear, focused panel when there are inventory issues with my order, so I can resolve them without distraction before completing my purchase.

**Requirements:**

1. When one or more items have inventory issues (NLA, XBO, or partial availability), a flyout panel slides in from the right side of the viewport.
2. The flyout is **blocking** — the customer cannot interact with the checkout page behind it. The background is visually dimmed or overlaid to indicate it is inactive.
3. There is no close button (X) on the flyout. The customer cannot dismiss it by clicking outside, pressing Escape, or any other means.
4. The only way to close the flyout is to resolve every affected item.
5. The flyout has a header area identifying the nature of the issue (e.g., "Items Needing Your Attention").
6. The flyout has a scrollable body area for item display and resolution controls.
7. The flyout has a footer area for primary action buttons (Remove, Swap, Keep, Accept).
8. The flyout must be accessible: keyboard-navigable, proper focus trapping, screen-reader-friendly labels.

**Acceptance Criteria:**
- Background checkout page is non-interactive while flyout is open.
- No mechanism exists to dismiss the flyout without resolving all items.
- Flyout content is scrollable when it exceeds the viewport height.

---

### JIRA-002 — NLA Item Detection and Display

**User Story:** As a customer, I want to be clearly informed when an item in my order is no longer available, so I understand why I need to take action before I can complete checkout.

**Requirements:**

1. When an inventory reservation response indicates an item is **No Longer Available (NLA)** — meaning zero units are available — the item is flagged for resolution.
2. The flyout displays the NLA item with:
   - Product image
   - Product name and SKU
   - Original price
   - A clear status message (e.g., "This item is no longer available")
3. The item's unavailable status is visually distinct (e.g., a badge, icon, or color treatment) so the customer immediately understands the problem.
4. If multiple items are NLA, all are collected and presented (see JIRA-013 for group summary).

**Acceptance Criteria:**
- NLA items returned from the inventory reservation API are correctly identified and displayed.
- Each NLA item shows product image, name, SKU, price, and an unavailable status message.
- The status is visually distinct from available items.

---

### JIRA-003 — NLA Item Removal

**User Story:** As a customer, I want to remove an out-of-stock item from my order, so I can continue checking out with my remaining items.

**Requirements:**

1. Each NLA item in the flyout displays a **Remove** action button.
2. Clicking Remove permanently deletes the item from the order. The item is **not** moved to Save for Later.
3. After removal, the flyout either:
   - Advances to the next unresolved item (if others remain), or
   - Closes automatically (if this was the last/only item)
4. The order summary, subtotal, tax, and shipping are recalculated to reflect the removal (see JIRA-019).
5. A toast notification confirms the removal (see JIRA-018).

**Acceptance Criteria:**
- Clicking Remove deletes the item from the order permanently.
- Item does not appear in Save for Later after removal.
- Order totals update correctly after removal.
- Flyout advances to next item or closes if none remain.

---

### JIRA-004 — NLA Item Swap with In-Stock Alternative

**User Story:** As a customer, I want to replace an out-of-stock item with a similar in-stock product, so I can still get something I want without leaving checkout.

**Requirements:**

1. When alternatives are available for an NLA item, up to **4 in-stock alternatives** are displayed in a vertical stacked list below the NLA item's details (see JIRA-014 for alternatives sourcing).
2. The customer can select one alternative by clicking/tapping on it. The selected alternative is visually highlighted.
3. A **Swap** button becomes active once an alternative is selected.
4. Clicking Swap replaces the NLA item with the selected alternative in the order.
5. The replacement item inherits the original item's quantity (if the alternative has sufficient stock).
6. After swapping, the flyout advances to the next unresolved item or closes.
7. The order summary updates with the replacement item's price and delivery estimate.

**Acceptance Criteria:**
- Up to 4 alternatives display in a vertical stacked list.
- Selecting an alternative highlights it and activates the Swap button.
- Swap replaces the NLA item with the selected alternative in the order.
- Order totals and delivery estimates update to reflect the replacement.

---

### JIRA-005 — XBO Item Detection and Display

**User Story:** As a customer, I want to know when an item in my order is extremely backordered, so I can decide whether the extended wait time is acceptable.

**Requirements:**

1. When an inventory reservation response indicates an item is an **Extreme BackOrder (XBO)** — meaning the estimated delivery date is more than **60 days** from today — the item is flagged for resolution.
2. The flyout displays the XBO item with:
   - Product image
   - Product name and SKU
   - Price
   - The extended delivery estimate (e.g., "Estimated delivery: Jun 15 - Jul 2")
   - A clear status message (e.g., "This item is on extended backorder")
3. The extended delivery date is prominently displayed so the customer can make an informed decision.
4. XBO items offer three resolution options: Remove, Swap, or Keep (see JIRA-006, JIRA-007, JIRA-008).

**Acceptance Criteria:**
- Items with delivery dates > 60 days from today are correctly identified as XBO.
- The extended delivery date is clearly displayed.
- All three resolution options (Remove, Swap, Keep) are presented.

---

### JIRA-006 — XBO Item Removal

**User Story:** As a customer, I want to remove a backordered item from my order if I'm not willing to wait, so I can proceed with checkout.

**Requirements:**

1. Each XBO item in the flyout displays a **Remove** action button.
2. Behavior is identical to NLA removal (JIRA-003): permanent deletion, not Save for Later.
3. After removal, the flyout advances or closes; order totals recalculate.

**Acceptance Criteria:**
- Same as JIRA-003 acceptance criteria, applied to XBO items.

---

### JIRA-007 — XBO Item Swap with In-Stock Alternative

**User Story:** As a customer, I want to replace a backordered item with something similar that's available sooner, so I don't have to wait months for delivery.

**Requirements:**

1. When alternatives are available for an XBO item, up to **4 in-stock alternatives** are displayed (see JIRA-014).
2. Selection and swap behavior is identical to NLA swap (JIRA-004).
3. The replacement item should have a standard (non-delayed) delivery date, providing a clear improvement over the XBO timeline.

**Acceptance Criteria:**
- Same as JIRA-004 acceptance criteria, applied to XBO items.
- Replacement item shows a standard delivery date (not backordered).

---

### JIRA-008 — XBO Item Keep with Extended Delivery

**User Story:** As a customer, I want the option to keep a backordered item and accept the longer wait, so I can still get the exact product I originally chose.

**Requirements:**

1. Each XBO item displays a **Keep** action button (in addition to Remove and Swap).
2. Clicking Keep confirms that the customer accepts the extended delivery timeline.
3. The item remains in the order with the XBO delivery date displayed.
4. After keeping, the flyout advances to the next unresolved item or closes.
5. No changes are made to the item's price, quantity, or other attributes.

**Acceptance Criteria:**
- Clicking Keep retains the item in the order with the extended delivery date.
- No price or quantity changes occur.
- Flyout advances or closes appropriately.

**Note:** The Keep option is **not** available for NLA items (zero stock means the item cannot be fulfilled at all). Keep is exclusive to XBO.

---

### JIRA-009 — Partial Availability Detection and Display

**User Story:** As a customer, I want to know when only some of my requested quantity is available, so I can decide how to adjust my order.

**Requirements:**

1. When an inventory reservation response indicates an item is **partially available** — the customer requested N units but only M are in stock (where 0 < M < N) — the item is flagged for resolution.
2. The flyout displays the partially available item with:
   - Product image, name, SKU, price
   - The requested quantity vs. available quantity (e.g., "You requested 5 — only 3 are available")
   - A clear visual indicator of the shortfall
3. Partial availability items offer three resolution options: Accept reduced quantity, Remove, or Swap (see JIRA-010, JIRA-011, JIRA-012).

**Acceptance Criteria:**
- Items where available quantity < requested quantity are correctly identified.
- Both the requested and available quantities are clearly displayed.
- All three resolution options are presented.

---

### JIRA-010 — Partial Availability: Accept Reduced Quantity

**User Story:** As a customer, I want to accept whatever quantity is available rather than lose the item entirely, so I can still get some of what I ordered.

**Requirements:**

1. A clearly labeled **Accept** (or "Continue with [N] available") button is displayed.
2. Clicking Accept updates the item's quantity to the available amount.
3. The order subtotal, tax, and shipping recalculate based on the new quantity.
4. The flyout advances or closes after acceptance.

**Acceptance Criteria:**
- Item quantity is updated to the available amount after acceptance.
- Order totals reflect the reduced quantity.
- Flyout advances or closes.

---

### JIRA-011 — Partial Availability: Remove Item

**User Story:** As a customer, I want to remove a partially available item entirely if the reduced quantity doesn't meet my needs, so I can move on with the rest of my order.

**Requirements:**

1. A **Remove** button is displayed alongside the Accept option.
2. Behavior is identical to NLA/XBO removal (JIRA-003): permanent deletion, order recalculation, flyout advance/close.

**Acceptance Criteria:**
- Same as JIRA-003, applied to partially available items.

---

### JIRA-012 — Partial Availability: Swap for Alternative

**User Story:** As a customer, I want to swap a partially available item for a similar product that has full stock, so I can get the quantity I originally wanted.

**Requirements:**

1. When alternatives are available, up to 4 in-stock alternatives are displayed (see JIRA-014).
2. Selection and swap behavior is identical to JIRA-004.
3. The replacement item should be evaluated against the customer's original requested quantity to confirm availability.

**Acceptance Criteria:**
- Same as JIRA-004, applied to partially available items.

---

### JIRA-013 — Group Summary Screen for Multiple Affected Items

**User Story:** As a customer with multiple inventory issues in my order, I want to see all affected items at a glance before resolving them one by one, so I understand the full scope of the problem.

**Requirements:**

1. When 2 or more items have inventory issues, the flyout first displays a **group summary screen** listing all affected items.
2. Items are organized by issue type (NLA, XBO, Partial Availability).
3. Each item in the summary shows: product thumbnail, name, and issue type badge.
4. The customer clicks into an individual item to see its detail view with resolution options.
5. After resolving one item, the flyout advances to the next unresolved item's detail view.
6. A progress indicator shows how many items remain (e.g., "Resolving 2 of 4 items").
7. When all items are resolved, the flyout closes automatically.

**Acceptance Criteria:**
- Group summary displays when 2+ items have issues.
- Items are grouped by issue type.
- Clicking an item opens its detail/resolution view.
- Progress indicator reflects current state.
- Flyout closes after the last item is resolved.

**Note:** When only a single item has an issue, the flyout skips the group summary and goes directly to the item's detail view.

---

### JIRA-014 — Alternatives Engine: Sourcing and Display

**User Story:** As a customer, I want to see relevant, in-stock alternatives to my unavailable item, so I have good options to choose from without searching the catalog myself.

**Requirements:**

1. For each NLA, XBO, or partially available item, the system sources up to **4 in-stock alternative products**.
2. Alternatives are displayed in a **vertical stacked list** within the item's detail view.
3. Each alternative card shows:
   - Product image
   - Product name
   - Price (and sale price if applicable)
   - Availability / delivery estimate
4. Alternatives should be relevant to the original item (same category, similar style/function, comparable price range).
5. If no alternatives are available, the alternatives section shows a message (e.g., "No similar items currently in stock") and the only resolution option is Remove (for NLA) or Remove/Keep (for XBO).
6. Alternatives must be genuinely in stock — do not show items that are themselves NLA or XBO.

**Acceptance Criteria:**
- Up to 4 alternatives are shown per item in a vertical stacked list.
- Each alternative shows image, name, price, and delivery estimate.
- Alternatives are in stock and deliverable within a standard timeline.
- When no alternatives exist, a clear message is shown and swap is unavailable.

---

### JIRA-015 — Express Checkout: Trigger on Page Load

**User Story:** As a customer using Express Checkout, I want inventory issues to surface immediately when the page loads, so I'm not surprised by problems late in the checkout flow.

**Requirements:**

1. In Express Checkout, inventory reservation happens automatically on page load to populate delivery date estimates.
2. If the reservation response contains NLA, XBO, or partial availability items, the flyout triggers immediately.
3. The flyout appears before the customer interacts with any checkout fields.
4. After resolving all items, checkout proceeds normally with the corrected order.

**Acceptance Criteria:**
- Flyout triggers automatically on Express Checkout page load when inventory issues exist.
- Customer resolves items before interacting with checkout.
- Checkout proceeds normally after resolution.

---

### JIRA-016 — SPARC Checkout: Trigger After Shipping Address

**User Story:** As a customer in regular checkout, I want to know about inventory issues as soon as my shipping address is submitted, so I can resolve them before entering payment information.

**Requirements:**

1. In SPARC (regular) checkout, inventory reservation occurs after the customer submits their shipping address.
2. If the reservation response contains NLA, XBO, or partial availability items, the flyout triggers immediately after address submission.
3. The customer resolves all items before proceeding to the payment step.
4. If the initial reservation is clean (no issues), checkout proceeds normally.

**Acceptance Criteria:**
- Flyout triggers after shipping address submission when inventory issues exist.
- Customer resolves all items before reaching the payment step.
- Clean reservations proceed without interruption.

---

### JIRA-017 — SPARC Checkout: Re-Trigger on Quantity Change

**User Story:** As a customer who changes item quantities during checkout, I want to be informed if my new quantities exceed available stock, so I can adjust before placing my order.

**Requirements:**

1. If a customer increases the quantity of an item after the initial successful reservation, a new reservation check is performed.
2. If the updated quantity exceeds available stock, the flyout re-triggers showing the affected item as partially available.
3. The customer resolves the partial availability using the standard options (accept reduced qty, remove, or swap).
4. Decreasing quantity does not trigger the flyout (only increases that exceed stock).

**Acceptance Criteria:**
- Increasing quantity beyond stock triggers the flyout with partial availability.
- Decreasing quantity does not trigger the flyout.
- Resolution options are identical to the initial partial availability flow.

---

### JIRA-018 — Toast Notification After Resolution

**User Story:** As a customer, I want a brief confirmation after I've resolved inventory issues, so I know my changes were applied and I can continue with confidence.

**Requirements:**

1. After the last item is resolved and the flyout closes, a **toast notification** appears on the checkout page.
2. The toast confirms the changes made (e.g., "Your cart has been updated to reflect available inventory").
3. The toast auto-dismisses after a reasonable duration (e.g., 5 seconds).
4. The toast does not block any checkout interactions.
5. For multiple resolutions, a single summary toast is shown (not one per item).

**Acceptance Criteria:**
- Toast appears on the checkout page after the flyout closes.
- Toast auto-dismisses after ~5 seconds.
- Toast does not block checkout interactions.
- A single toast summarizes all changes.

---

### JIRA-019 — Order Totals Recalculation After Resolution

**User Story:** As a customer, I want my order totals to be accurate after inventory changes, so I know exactly what I'm paying before I place my order.

**Requirements:**

1. After any resolution action (remove, swap, accept partial qty), the order is immediately recalculated:
   - **Subtotal** reflects added/removed/swapped items and quantity changes.
   - **Tax** is recalculated based on the updated subtotal and items.
   - **Shipping** is recalculated if the item mix or delivery methods changed.
   - **Promos and discounts** are re-evaluated against the updated items (a promo may no longer apply if the qualifying item was removed).
2. Recalculation happens before the flyout advances to the next item (so running totals are always accurate).
3. The checkout order summary reflects the final state after all resolutions.

**Acceptance Criteria:**
- Subtotal, tax, shipping, and promos are all recalculated after each resolution.
- Order summary on the checkout page shows correct totals after the flyout closes.
- Promos that no longer qualify are removed; newly qualifying promos are applied.

---

### JIRA-020 — Empty Cart Handling: All Items Removed

**User Story:** As a customer who had to remove all items due to inventory issues, I want a clear path to continue shopping, so I'm not stuck on a broken checkout page.

**Requirements:**

1. If the customer removes every item in the order via the flyout (and does not swap any), the flyout closes and the customer is redirected to the **empty cart page**.
2. The empty cart page displays a message and a "Continue Shopping" (or equivalent) call to action.
3. If the customer swaps at least one item, checkout continues normally with the replacement(s) — this scenario does not apply.
4. Edge case: if the order contained a single item and it was NLA, the flyout shows that single item. Removing it results in redirect to empty cart.

**Acceptance Criteria:**
- Removing all items redirects to the empty cart page.
- Empty cart page has a clear "Continue Shopping" action.
- Swapping at least one item keeps the customer in checkout.

---

### JIRA-021 — Single-Brand Pilot Rollout and Feature Flag

**User Story:** As a product team, we want to launch this feature on a single brand first, so we can measure adoption and identify friction before rolling out to all brands.

**Requirements:**

1. The inventory resolution flyout is gated behind a **feature flag** that can be enabled per brand.
2. Initial launch enables the feature for **one pilot brand** (TBD).
3. For non-enabled brands, the existing inventory handling behavior remains unchanged.
4. The feature flag can be toggled without a code deployment (e.g., via configuration service).
5. After the pilot brand validates the feature (adoption metrics, error rates, customer feedback), the flag is progressively enabled for remaining brands.

**Acceptance Criteria:**
- Feature flag controls per-brand enablement.
- Pilot brand experiences the full flyout flow.
- Non-pilot brands are unaffected.
- Flag can be toggled without deployment.

---

## Dependencies

| Ticket | Depends On | Notes |
|--------|-----------|-------|
| JIRA-003, JIRA-004 | JIRA-001, JIRA-002 | Remove/Swap require the flyout shell and NLA detection |
| JIRA-006, JIRA-007, JIRA-008 | JIRA-001, JIRA-005 | XBO resolution requires flyout shell and XBO detection |
| JIRA-010, JIRA-011, JIRA-012 | JIRA-001, JIRA-009 | Partial resolution requires flyout shell and partial detection |
| JIRA-004, JIRA-007, JIRA-012 | JIRA-014 | All swap actions require the alternatives engine |
| JIRA-013 | JIRA-002, JIRA-005, JIRA-009 | Group summary requires all three detection types |
| JIRA-015, JIRA-016 | JIRA-001 | Trigger points require the flyout shell |
| JIRA-017 | JIRA-016, JIRA-009 | QTY re-trigger requires SPARC trigger and partial detection |
| JIRA-019 | JIRA-003, JIRA-004, JIRA-010 | Recalculation is needed by all resolution actions |
| JIRA-020 | JIRA-003, JIRA-006, JIRA-011 | Empty cart handling is needed by all remove actions |
| JIRA-021 | All tickets | Feature flag gates the entire feature |
