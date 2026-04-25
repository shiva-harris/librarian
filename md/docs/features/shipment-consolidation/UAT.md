# UAT Script: Shipment Consolidation

**Feature:** Shipment Consolidation
**Date:** 2026-03-18
> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5
**Control Panel Setting:** `shipmentConsolidation` (Cart Features)

---

## Prerequisites

- Setting `shipmentConsolidation` is **enabled** in Control Panel > Cart Features
- Cart contains 2+ parcel or White Glove items with delivery dates within 7 days of each other
- Use Cart Builder to create qualifying carts (e.g., "Living Room" preset with multiple Ship to Home items)
- For mode testing: toggle Control Panel > General Layout between Today / Patina
- For dark mode testing: enable Patina mode, then toggle dark mode (Ctrl+Shift+M or Control Panel)

---

## Happy Path

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| SC-HP-01 | Eligible cart shows consolidation strip | 1. Enable `shipmentConsolidation` in Control Panel. <br> 2. Build a cart with 3+ Ship to Home items that have delivery dates within 7 days of each other. <br> 3. Observe the cart page delivery group. | A consolidation strip appears between the delivery group header and the first item row, showing two radio options: "Ship all together" and "Ship as they're ready". A Package icon appears left of the label in brand accent color. | |
| SC-HP-02 | Default selection is "Ship as they're ready" | 1. With an eligible cart, observe the consolidation strip. | "Ship as they're ready" radio is selected by default. Items display their individual delivery windows. | |
| SC-HP-03 | Select "Ship all together" | 1. Click the "Ship all together" radio option. | Radio selection changes. Description reads "All items arrive by [latest date]. Single delivery." All items in the group update to display the widest consolidated delivery window (earliest start to latest end). A callout states "Items will be held until all are ready to ship together". | |
| SC-HP-04 | Switch back to "Ship as they're ready" | 1. After selecting "Ship all together", click "Ship as they're ready". | Radio selection changes. Items revert to displaying their individual delivery windows. Description reads "Items ship individually as they become available". | |
| SC-HP-05 | Choice persists to checkout | 1. Select "Ship all together" on the cart page. <br> 2. Click Checkout to proceed. <br> 3. Observe the checkout page delivery section. | Checkout page shows consolidated delivery windows for the group, reflecting the "together" choice made on the cart page. No re-selection UI appears on checkout. | |
| SC-HP-06 | Choice persists to confirmation | 1. With "Ship all together" selected, proceed through checkout and place the order. <br> 2. Observe the confirmation page. | Confirmation page displays the single consolidated delivery window for the group, consistent with the cart and checkout selection. | |
| SC-HP-07 | "As ready" choice persists to confirmation | 1. Leave the default "Ship as they're ready" selected. <br> 2. Proceed through checkout and place the order. <br> 3. Observe the confirmation page. | Confirmation page displays individual per-item delivery windows. | |

---

## Eligibility Rules

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| SC-EL-01 | Single item in group — no strip | 1. Build a cart with only 1 Ship to Home item (no other items in the same delivery group). <br> 2. Observe the delivery group. | No consolidation strip appears. Nothing to consolidate with a single item. | |
| SC-EL-02 | All items same delivery date — no strip | 1. Build a cart with 3+ Ship to Home items that all share the identical delivery window. <br> 2. Observe the delivery group. | No consolidation strip appears. Items already ship together since they share the same date. | |
| SC-EL-03 | Dates more than 7 days apart — no strip | 1. Build a cart with items whose delivery dates are more than 7 days apart (e.g., one arriving in 3 days, another in 14 days). <br> 2. Observe the delivery group. | No consolidation strip appears. Dates exceed the 7-day consolidation threshold. | |
| SC-EL-04 | Digital group excluded | 1. Build a cart that includes digital/e-gift items (Digital delivery group). <br> 2. Observe the Digital delivery group. | No consolidation strip appears on the Digital delivery group, regardless of item count. | |
| SC-EL-05 | Free Swatch group excluded | 1. Build a cart that includes free swatch items (Free Swatch delivery group). <br> 2. Observe the Free Swatch delivery group. | No consolidation strip appears on the Free Swatch delivery group, regardless of item count. | |
| SC-EL-06 | White Glove group eligible | 1. Build a cart with 2+ White Glove delivery items with delivery dates within 7 days of each other. <br> 2. Observe the White Glove delivery group. | Consolidation strip appears with both radio options. Selecting "Ship all together" consolidates to the widest delivery window across the White Glove items. | |
| SC-EL-07 | Feature toggled off — no UI | 1. Disable `shipmentConsolidation` in Control Panel. <br> 2. Observe the cart with an otherwise eligible delivery group. | No consolidation strip appears anywhere. Items display their individual delivery windows (default behavior). | |

---

## Edge Cases

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| SC-EC-01 | Adding item makes group eligible | 1. Start with a cart that has only 1 Ship to Home item (no consolidation strip). <br> 2. Use Cart Builder to add a second Ship to Home item with a delivery date within 7 days of the first. | Consolidation strip appears in the delivery group after the new item is added. Default selection is "Ship as they're ready". | |
| SC-EC-02 | Removing item makes group ineligible | 1. Start with an eligible group (2+ items, consolidation strip visible). <br> 2. Select "Ship all together". <br> 3. Remove items until only 1 item remains in the group. | Consolidation strip disappears. The remaining item displays its individual delivery window. The previous "together" choice is cleared silently. | |
| SC-EC-03 | Cart change resets eligibility | 1. With an eligible group, select "Ship all together". <br> 2. Add or remove a different item in the cart (any delivery group). <br> 3. Observe the consolidation strip. | Eligibility is re-evaluated. If the group still qualifies, the strip remains (choice may reset). If the group no longer qualifies, the strip disappears. | |
| SC-EC-04 | Multiple delivery groups — independent choices | 1. Build a cart with eligible items in both Ship to Home and White Glove delivery groups. <br> 2. Select "Ship all together" for Ship to Home and leave "Ship as they're ready" for White Glove. | Each delivery group maintains its own independent consolidation choice. Choices do not affect each other. | |
| SC-EC-05 | Rush shipping excludes items | 1. With an eligible group, enable rush/next-day shipping. <br> 2. Observe the delivery group. | Rush items are excluded from consolidation. If excluding rush items leaves fewer than 2 items eligible, the consolidation strip disappears. | |

---

## Mode Switching

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| SC-MS-01 | Today rendering | 1. Set styling mode to Today. <br> 2. Observe the consolidation strip on an eligible group. | Strip container has `bg-gray-50`, `border border-gray-200`, sharp edges (no rounded corners). Label is `text-xs font-semibold uppercase tracking-wide text-gray-700`. Radio buttons use native HTML with brand `accentColor`. | |
| SC-MS-03 | Patina rendering | 1. Set styling mode to Patina. <br> 2. Observe the consolidation strip. | Strip container has `bg-stone-50`, a left accent border in brand color, sharp edges (no rounded corners). Description text uses warm tones. | |
| SC-MS-04 | Switching modes preserves choice | 1. In Today, select "Ship all together" on an eligible group. <br> 2. Switch styling mode to Patina. | The consolidation choice ("Ship all together") persists across mode changes. Visual styling updates but the selected radio option does not reset. | |

---

## Dark Mode

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| SC-DM-01 | Dark mode contrast — container | 1. Enable Patina mode and dark mode. <br> 2. Observe the consolidation strip. | Container background is `#2e2a27` with border `#4a4543`. Visually distinct from the page canvas (`#1a1714`). | |
| SC-DM-02 | Dark mode contrast — text | 1. In Patina dark mode, observe the strip label and option text. | Label text is `#d4ccc4`. Selected option text is `#f5f0eb`. Description text is `#b8a99a`. All pass WCAG AA (4.5:1 minimum contrast ratio against the container background). | |
| SC-DM-03 | Dark mode — radio interaction | 1. In Patina dark mode, toggle between both radio options. | Radio buttons are clearly visible and interactive. Selected state is distinguishable from unselected. Brand accent color is adapted for dark surfaces via `getDarkBrandColor()`. | |
| SC-DM-04 | Dark mode across brands | 1. In Patina dark mode, switch between PB, WE, and WS brands. <br> 2. Observe the consolidation strip each time. | Strip renders correctly for all three brands. Brand accent colors on the icon and left border adapt appropriately (near-black brand colors like PB/WE use warm complementary dark colors rather than disappearing into the dark canvas). | |

---

## Integration

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| SC-IN-01 | Furniture checkout with consolidation | 1. In Patina mode, build a cart with 2+ White Glove items (delivery dates within 7 days). <br> 2. Select "Ship all together" on the cart page. <br> 3. Proceed to checkout (auto-routes to Furniture Checkout). | Furniture Checkout displays consolidated delivery windows consistent with the "together" choice. | |
| SC-IN-02 | Order summary totals unchanged | 1. Select "Ship all together" on an eligible group. <br> 2. Observe the order summary sidebar. | Subtotal, tax, and shipping do not change based on consolidation choice (consolidation affects delivery timing, not pricing). | |
| SC-IN-03 | NLA/XBO flyout interaction | 1. Build an eligible cart. Select "Ship all together". <br> 2. Load an NLA scenario to trigger the flyout. <br> 3. Resolve items in the flyout (remove/swap). | After flyout resolution, consolidation eligibility is re-evaluated based on the updated cart. If the group still qualifies, the strip remains. If items were removed making the group ineligible, the strip disappears. | |
| SC-IN-04 | Save for Later interaction | 1. Build an eligible cart with 3 items. Select "Ship all together". <br> 2. Save one item for later. | Eligibility is re-evaluated with remaining items. If 2+ items still qualify, the strip remains. If only 1 item remains in the group, the strip disappears and the choice is cleared. | |
| SC-IN-05 | Brand switching | 1. Build an eligible cart under Pottery Barn. <br> 2. Observe the consolidation strip (PB brand color on icon/border). <br> 3. Switch brand to Williams-Sonoma. | Strip re-renders with WS brand accent color on the Package icon and left accent border (in Patina mode). Functionality is unchanged. | |
| SC-IN-06 | Config export/import | 1. Enable `shipmentConsolidation`, select "Ship all together". <br> 2. Export the configuration. <br> 3. Reload the page and import the configuration. | The `shipmentConsolidation` setting is restored. The consolidation choice is ephemeral cart state and may not persist through export/import (this is expected). | |
