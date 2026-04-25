# UAT Script: NLA / XBO Inventory Resolution in Checkout


> Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** NLA / XBO Inventory Resolution
**Initial Pilot Brand:** TBD (single brand rollout, then expansion to remaining brands)

---

## In This Release

### Release Notes

- When a customer is checking out and we attempt to reserve inventory, if one or more items in the order are **No Longer Available (NLA)**, **Extreme BackOrder (XBO)**, or only **partially available**, a right-panel flyout will appear requiring the customer to resolve each affected item before they can continue.
- The flyout is **blocking** — the customer cannot dismiss it or proceed with checkout until every affected item has been resolved.
- NLA items (out of stock) can be **removed** from the order or **swapped** with an in-stock alternative.
- XBO items (delivery date > 60 days out) can be **removed**, **swapped** with an in-stock alternative, or **kept** with the extended delivery timeline.
- Partially available items (e.g., customer ordered 5 but only 3 are in stock) can be **adjusted to the available quantity**, **removed** entirely, or **swapped** with a different in-stock item.
- Up to **4 in-stock alternative items** are presented in a vertical stacked list when swap is an option.
- When all items are resolved, the flyout closes automatically and a **toast notification** confirms the changes on the main checkout page.
- Removed items are **permanently removed** from the order (they are not moved to Save for Later).
- If every item in the order is NLA and the customer removes all of them, they will end up with an empty cart and be redirected to continue shopping.

### When Does the Flyout Trigger?

| Checkout Flow | Trigger Point |
|---------------|---------------|
| **Express Checkout** | On page load. We attempt to reserve inventory immediately to display delivery dates, so inventory issues surface as soon as the page renders. |
| **Regular (SPARC) Checkout** | After the customer submits their shipping address. Also re-triggers if the customer changes item quantities after the initial reservation. |

---

## User Scenarios: NLA (No Longer Available)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Single NLA item — Remove** | 1. Add items to cart, including at least one item that will be NLA at reservation time. <br> 2. Proceed to checkout. <br> 3. Observe the flyout slides in from the right, displaying the NLA item with a message that it is no longer available. <br> 4. Click **Remove** to remove the item from the order. <br> 5. Observe the flyout closes and a toast notification confirms the item was removed. <br> 6. Verify the item no longer appears in the order summary and totals are updated. <br><br> **Note:** The removed item is permanently deleted from the order — it does not move to Save for Later. | |
| **Single NLA item — Swap with alternative** | 1. Add items to cart, including at least one item that will be NLA at reservation time. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays the NLA item along with up to 4 in-stock alternative items in a vertical stacked list. <br> 4. Select one of the alternative items. <br> 5. Click **Swap** to replace the NLA item with the selected alternative. <br> 6. Observe the flyout closes and a toast notification confirms the swap. <br> 7. Verify the original item has been replaced by the alternative in the order summary, with updated pricing and delivery estimates. | |
| **Multiple NLA items — Group summary, then resolve individually** | 1. Add items to cart where multiple items will be NLA at reservation time. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays a **group summary** showing all NLA items at once. <br> 4. Click into the first NLA item to see its detail view with alternatives. <br> 5. Resolve the item (remove or swap). <br> 6. The flyout advances to the next unresolved item. <br> 7. Repeat until all NLA items are resolved. <br> 8. Observe the flyout closes and a toast notification summarizes the changes. <br> 9. Verify order summary reflects all removals and swaps. | |
| **NLA item with no alternatives available** | 1. Add an item to cart that will be NLA and has no suitable in-stock alternatives. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays the NLA item but the alternatives section is empty or shows a message indicating no alternatives are available. <br> 4. The only resolution option is **Remove**. <br> 5. Click Remove and verify the item is removed from the order. | |

---

## User Scenarios: XBO (Extreme BackOrder)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Single XBO item — Keep with extended delivery** | 1. Add items to cart, including at least one item that will be XBO (delivery date > 60 days) at reservation time. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays the XBO item with the extended delivery estimate clearly shown. <br> 4. Click **Keep** to accept the item with the long delivery timeline. <br> 5. Observe the flyout closes (or advances to the next item if there are more). <br> 6. Verify the item remains in the order with the extended delivery date displayed. | |
| **Single XBO item — Remove** | 1. Add items to cart, including at least one XBO item. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays the XBO item with the extended delivery estimate. <br> 4. Click **Remove** to remove the item from the order. <br> 5. Observe the flyout closes and a toast notification confirms the removal. <br> 6. Verify the item is no longer in the order summary. | |
| **Single XBO item — Swap with alternative** | 1. Add items to cart, including at least one XBO item. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays the XBO item along with up to 4 in-stock alternative items. <br> 4. Select an alternative item. <br> 5. Click **Swap** to replace the XBO item. <br> 6. Observe the flyout closes and a toast confirms the swap. <br> 7. Verify the replacement item appears in the order with a standard (non-delayed) delivery date. | |

---

## User Scenarios: Partial Availability

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Partial availability — Accept reduced quantity** | 1. Add an item to cart with a quantity higher than what is currently in stock (e.g., request 5, only 3 available). <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays the item with a message indicating partial availability (e.g., "Only 3 of 5 are available"). <br> 4. Click **Accept** (or equivalent) to proceed with the available quantity. <br> 5. Observe the flyout closes and a toast notification confirms the quantity adjustment. <br> 6. Verify the item quantity in the order is updated to the available amount and the totals reflect the change. | |
| **Partial availability — Remove item entirely** | 1. Add an item to cart with a quantity higher than what is in stock. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays partial availability for the item. <br> 4. Click **Remove** to remove the item entirely from the order. <br> 5. Verify the item is gone from the order and totals are updated. | |
| **Partial availability — Swap for a different item** | 1. Add an item to cart with a quantity higher than what is in stock. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays partial availability along with up to 4 in-stock alternatives. <br> 4. Select an alternative and click **Swap**. <br> 5. Verify the original item is replaced by the alternative at the desired quantity (subject to the alternative's own stock levels). | |

---

## User Scenarios: Mixed / Compound Cases

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Mixed cart — NLA + XBO + Partial** | 1. Add items to cart where the order will contain a mix of NLA, XBO, and partially available items. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays a group summary showing all affected items, organized by issue type. <br> 4. Resolve each item individually: remove, swap, keep (XBO), or accept partial quantity. <br> 5. Verify the flyout advances through each item and closes after the last one is resolved. <br> 6. Verify the toast notification summarizes all changes and the order reflects every resolution. | |
| **All items in cart are NLA** | 1. Add items to cart where every item will be NLA at reservation time. <br> 2. Proceed to checkout. <br> 3. Observe the flyout displays all items as NLA. <br> 4. Remove (or swap) each item. If all items are removed: <br> 5. Observe the customer is redirected to an empty cart state with an option to continue shopping. <br><br> **Note:** If the customer swaps at least one item, checkout continues normally with the replacement(s). | |
| **Flyout is blocking — cannot dismiss** | 1. Trigger the flyout with one or more NLA/XBO/partial items. <br> 2. Attempt to interact with the checkout page behind the flyout (click buttons, scroll, etc.). <br> 3. Verify the flyout **cannot be dismissed** — there is no close/X button, clicking outside does not close it, and the background checkout page is not interactive. <br> 4. The only way to proceed is to resolve every affected item. | |

---

## User Scenarios: Trigger Points

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Express Checkout — Flyout on page load** | 1. Add items to cart (including items that will have inventory issues). <br> 2. Navigate to **Express Checkout**. <br> 3. Observe the flyout appears automatically as the page loads, since inventory reservation happens immediately to populate delivery dates. <br> 4. Resolve all items before interacting with the rest of checkout. | |
| **Regular (SPARC) Checkout — Flyout after shipping address** | 1. Add items to cart (including items that will have inventory issues). <br> 2. Navigate to **regular checkout**. <br> 3. Enter or select a shipping address and submit. <br> 4. Observe the flyout appears after the shipping address is submitted and inventory reservation returns issues. <br> 5. Resolve all items and continue with checkout. | |
| **Regular Checkout — Re-trigger on QTY change** | 1. Complete a successful inventory reservation (no issues on initial check). <br> 2. While still in checkout, increase the quantity of an item that now exceeds available stock. <br> 3. Observe the flyout re-triggers with the newly affected item showing partial availability. <br> 4. Resolve the item and continue. | |

---

## User Scenarios: Alternatives Display

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Alternatives shown in vertical stacked list** | 1. Trigger the flyout with an NLA or XBO item that has alternatives. <br> 2. Observe the alternatives are displayed in a **vertical stacked list** (not a horizontal carousel or grid). <br> 3. Each alternative shows the product image, name, price, and availability status. <br> 4. Verify up to **4 alternatives** are shown. | |
| **Selecting an alternative** | 1. In the item detail view, click/tap on one of the alternative items. <br> 2. Observe the selected alternative is visually highlighted. <br> 3. The **Swap** button becomes active. <br> 4. Click Swap to confirm the replacement. | |

---

## User Scenarios: Confirmation & Post-Resolution

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Toast notification after resolution** | 1. Resolve one or more items in the flyout (any combination of remove/swap/keep/accept partial). <br> 2. After the last item is resolved, observe the flyout closes automatically. <br> 3. A **toast notification** appears on the main checkout page confirming that quantities and items were updated to reflect the customer's choices. <br> 4. Verify the toast auto-dismisses after a few seconds. | |
| **Order totals update correctly after resolution** | 1. Note the order subtotal before the flyout triggers. <br> 2. Resolve items in the flyout (e.g., remove a $200 item, swap a $150 item for a $180 alternative, reduce quantity from 5 to 3). <br> 3. After the flyout closes, verify: <br> &nbsp;&nbsp;&nbsp;&nbsp;a. Subtotal reflects all removals, swaps, and quantity changes. <br> &nbsp;&nbsp;&nbsp;&nbsp;b. Tax is recalculated. <br> &nbsp;&nbsp;&nbsp;&nbsp;c. Shipping costs are recalculated if applicable. <br> &nbsp;&nbsp;&nbsp;&nbsp;d. Any promos or discounts still apply correctly to the updated items. | |
