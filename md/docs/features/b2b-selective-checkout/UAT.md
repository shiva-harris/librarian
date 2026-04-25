# UAT Script: B2B Selective Checkout

**Feature:** B2B Selective Checkout
**Date:** 2026-03-18
> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5
**Control Panel Setting:** `b2bSelectiveCheckout` (Cart Features)

---

## Prerequisites

- A **B2B account** must be active (`isB2B === true`) — sign in with a B2B test account from `b2bAccounts.js`
- Setting `b2bSelectiveCheckout` is **enabled** in Control Panel > Cart Features
- Cart contains 2+ items for meaningful selective checkout testing
- For mode testing: toggle Control Panel > General Layout between Today / Patina
- For dark mode testing: enable Patina mode, then toggle dark mode (Ctrl+Shift+M or Control Panel)

---

## Happy Path

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-HP-01 | Checkboxes appear on all items | 1. Sign in with a B2B account. <br> 2. Enable `b2bSelectiveCheckout` in Control Panel. <br> 3. Build a cart with 4+ items. <br> 4. Observe the cart page. | Every cart item row displays a checkbox on its left edge, before the product image. All checkboxes are checked by default. | |
| B2B-HP-02 | Bulk controls bar appears | 1. With B2B + setting enabled, observe the area above the delivery groups. | A bulk controls bar appears below the "Your Items" heading, showing a "Select All (N items)" checkbox on the left. | |
| B2B-HP-03 | All items checked by default | 1. Observe the state of all per-item checkboxes. <br> 2. Observe the Checkout button text. | All items are checked. Checkout button reads `CHECKOUT (N items)` where N is the total item count. | |
| B2B-HP-04 | Uncheck a single item | 1. Click the checkbox on one item to uncheck it. <br> 2. Observe the Checkout button. | The item's checkbox becomes unchecked. Checkout button updates to `CHECKOUT (N-1 of N items)`. | |
| B2B-HP-05 | Re-check a previously unchecked item | 1. Click the unchecked item's checkbox again. | The item's checkbox becomes checked. Checkout button count updates to reflect the new selected total. | |
| B2B-HP-06 | Checkout with partial selection | 1. Build a cart with 5 items. <br> 2. Uncheck 2 items. <br> 3. Click the Checkout button. <br> 4. Observe the checkout page. | Only the 3 selected items appear on the checkout page. The 2 unchecked items are not visible in the checkout order summary. Totals reflect only the selected items. | |
| B2B-HP-07 | Unchecked items remain after order | 1. With 3 of 5 items selected, complete the checkout and place the order. <br> 2. After order confirmation, navigate back to the cart. | The 2 unchecked items remain in the cart. The 3 ordered items are removed. All remaining items are checked by default (selection resets). | |

---

## Bulk Controls

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-BC-01 | Select All toggles all on | 1. Uncheck 3 items individually. <br> 2. Click the "Select All" checkbox. | All item checkboxes become checked. Checkout button shows full count `CHECKOUT (N items)`. | |
| B2B-BC-02 | Select All toggles all off | 1. With all items checked, click the "Select All" checkbox to uncheck it. | All item checkboxes become unchecked. Checkout button shows `CHECKOUT (0 items)` and is disabled. | |
| B2B-BC-03 | Select All indeterminate state | 1. With all items checked, uncheck one item. <br> 2. Observe the "Select All" checkbox. | The "Select All" checkbox reflects a partial/indeterminate state (not fully checked, not fully unchecked). | |
| B2B-BC-04 | "Move unchecked to Saved" appears | 1. Uncheck at least 1 item. <br> 2. Observe the bulk controls bar. | A "Move unchecked to Saved" link appears on the right side of the bulk controls bar. | |
| B2B-BC-05 | "Move unchecked to Saved" hidden when all checked | 1. Ensure all items are checked. <br> 2. Observe the bulk controls bar. | The "Move unchecked to Saved" link is not visible. Only the "Select All" checkbox is shown. | |
| B2B-BC-06 | Move unchecked to Saved for Later | 1. Uncheck 2 items. <br> 2. Click "Move unchecked to Saved". <br> 3. Observe the cart and Saved for Later section. | The 2 unchecked items are removed from the cart and appear in the Saved for Later section. Remaining cart items stay checked. Checkout button count updates. | |

---

## Checkout Button States

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-CB-01 | All items selected — button text | 1. With all items checked, observe the Checkout button. | Button text reads `CHECKOUT (N items)`. Button is enabled. | |
| B2B-CB-02 | Partial selection — button text | 1. Uncheck 2 of 7 items. <br> 2. Observe the Checkout button. | Button text reads `CHECKOUT (5 of 7 items)`. Button is enabled. | |
| B2B-CB-03 | Nothing selected — button disabled | 1. Uncheck all items (via Select All or individually). <br> 2. Observe the Checkout button. | Button text reads `CHECKOUT (0 items)`. Button is visually disabled (grayed out, not clickable). A message appears below: "Select at least one item to check out". | |
| B2B-CB-04 | Empty selection message styling | 1. With nothing selected, observe the warning message below the Checkout button. | Message text is `text-xs text-amber-600` in light mode. Text clearly communicates the requirement to select items. | |

---

## Activation and Deactivation

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-AD-01 | Non-B2B user — no checkboxes | 1. Sign in with a non-B2B account (or remain as guest). <br> 2. Enable `b2bSelectiveCheckout` in Control Panel. <br> 3. Observe the cart page. | No checkboxes appear on any cart items. No bulk controls bar. Checkout button shows normal `CHECKOUT` text without item count. | |
| B2B-AD-02 | B2B user, setting off — no checkboxes | 1. Sign in with a B2B account. <br> 2. Disable `b2bSelectiveCheckout` in Control Panel. <br> 3. Observe the cart page. | No checkboxes appear. No bulk controls bar. Standard checkout behavior. | |
| B2B-AD-03 | Toggle setting on while viewing cart | 1. Sign in as B2B. <br> 2. Build a cart with items. <br> 3. With setting off, observe no checkboxes. <br> 4. Enable `b2bSelectiveCheckout`. | Checkboxes appear on all items immediately. Bulk controls bar appears. All items are checked by default. Checkout button text updates to include count. | |
| B2B-AD-04 | Toggle setting off while viewing cart | 1. With B2B + setting on, uncheck 2 items. <br> 2. Disable `b2bSelectiveCheckout`. | All checkboxes and bulk controls disappear immediately. Checkout button reverts to standard `CHECKOUT` text. Previous selection state is discarded. | |
| B2B-AD-05 | Setting visible to non-B2B users | 1. Sign in as a non-B2B user. <br> 2. Open Control Panel > Cart Features. | The `b2bSelectiveCheckout` toggle is visible and can be toggled, but has no effect on the UI since the B2B account condition is not met. | |

---

## Edge Cases

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-EC-01 | Donation items have no checkbox | 1. Build a cart that includes a donation item (via donation widget). <br> 2. Observe the donation item row. | The donation item does not display a checkbox. Donation items always follow the order automatically and cannot be deselected. | |
| B2B-EC-02 | Single item in cart | 1. Build a cart with exactly 1 item. <br> 2. Observe the item row. | Checkbox renders on the single item. B2B users may choose to defer ordering a single item. | |
| B2B-EC-03 | Gift items have checkboxes | 1. Build a cart with items marked as gifts (gift checkbox enabled). <br> 2. Observe the gift item rows. | Gift items display checkboxes normally. Gift flag is independent of the checkout selection. | |
| B2B-EC-04 | Protection plan follows item | 1. Build a cart with an item that has an Allstate Protection Plan attached. <br> 2. Uncheck the item. <br> 3. Proceed to checkout with remaining items. | The protection plan is excluded from checkout along with its parent item. The plan should not appear independently in the checkout. | |
| B2B-EC-05 | Adding new item to cart | 1. With 3 items checked and 2 unchecked, add a new item via Cart Builder. <br> 2. Observe the new item. | The new item appears in the cart with its checkbox checked by default. Previously unchecked items remain unchecked. Selection state is preserved for existing items. | |
| B2B-EC-06 | Removing a checked item | 1. With 3 of 5 items checked, remove one of the checked items. <br> 2. Observe the Checkout button. | Button count updates to `CHECKOUT (2 of 4 items)`. Remaining items retain their checked/unchecked state. | |
| B2B-EC-07 | Furniture checkout routing with partial selection | 1. In Patina mode, build a cart with White Glove items and parcel items. <br> 2. Uncheck all White Glove items, leaving only parcel items checked. <br> 3. Click Checkout. | Standard checkout renders (not Furniture Checkout), because the selected items contain no White Glove items. Routing evaluates selected items only, not the full cart. | |
| B2B-EC-08 | Furniture checkout routing — WG items selected | 1. In Patina mode, build a cart with White Glove and parcel items. <br> 2. Uncheck all parcel items, leaving only White Glove items checked. <br> 3. Click Checkout. | Furniture Checkout renders, because the selected items contain White Glove items. | |

---

## Mode Switching

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-MS-01 | Today rendering | 1. Set styling mode to Today. <br> 2. Observe the per-item checkboxes and bulk controls bar. | Checkbox border is `border-gray-300`. Checked fill uses brand `uiColor`. Checkmark is white. No rounded corners on checkbox or container. | |
| B2B-MS-03 | Patina rendering | 1. Set styling mode to Patina. <br> 2. Observe the per-item checkboxes and bulk controls. | Checkbox has warm border tone. Checked fill uses brand `uiColor`. No rounded corners (sharp edges). Warm typographic styling on bulk controls bar. | |
| B2B-MS-04 | Switching modes preserves selection | 1. In Today, uncheck 2 items. <br> 2. Switch to Patina. | The checked/unchecked state of all items persists across mode changes. Visual styling updates but selection state is preserved. | |

---

## Dark Mode

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-DM-01 | Dark mode — unchecked checkbox | 1. Enable Patina dark mode. <br> 2. Observe an unchecked item's checkbox. | Checkbox border is `#4a4543`. Clearly visible against the dark card surface. | |
| B2B-DM-02 | Dark mode — checked checkbox | 1. In Patina dark mode, observe a checked item's checkbox. | Checkbox fill uses the brand's dark accent color (via `getDarkBrandColor().cta`). White checkmark is clearly visible against the fill color. | |
| B2B-DM-03 | Dark mode — empty selection message | 1. In Patina dark mode, uncheck all items. <br> 2. Observe the warning message below the Checkout button. | Message text is `#ff6b6b` (dark mode variant). Text is legible against the dark surface with adequate contrast. | |
| B2B-DM-04 | Dark mode — bulk controls bar | 1. In Patina dark mode, observe the bulk controls bar. | "Select All" label and "Move unchecked to Saved" link are legible. All text passes WCAG AA contrast (4.5:1 minimum). | |
| B2B-DM-05 | Dark mode across brands | 1. In Patina dark mode, switch between PB, WE, and WS brands. <br> 2. Observe the checked checkbox fill color. | Checkbox fill color adapts per brand. Near-black brands (PB, WE) use warm complementary dark colors rather than their standard `uiColor`, which would be invisible against the dark surface. | |

---

## Integration

| ID | Description | Steps | Expected Result | Pass/Fail |
|----|-------------|-------|-----------------|-----------|
| B2B-IN-01 | Shipment consolidation interaction | 1. Enable both `b2bSelectiveCheckout` and `shipmentConsolidation`. <br> 2. Build a cart with eligible items for both features. <br> 3. Uncheck some items. <br> 4. Observe consolidation eligibility. | Consolidation eligibility is evaluated against all cart items (not just selected ones). Consolidation strip appears if the delivery group qualifies regardless of checkbox state. | |
| B2B-IN-02 | NLA/XBO flyout interaction | 1. With B2B selective checkout enabled, load an NLA scenario. <br> 2. Uncheck some items. <br> 3. Trigger the flyout. | The flyout evaluates all cart items for inventory issues, not just selected ones. After resolution, selection state re-initializes to include all remaining items. | |
| B2B-IN-03 | Order summary reflects selection | 1. Build a cart with 5 items totaling $1,500. <br> 2. Uncheck 2 items worth $600. <br> 3. Observe the order summary sidebar. | Order summary totals reflect only the 3 selected items ($900). Tax and shipping recalculate based on selected items. | |
| B2B-IN-04 | Config export does not include selection | 1. Uncheck 3 items. <br> 2. Export the configuration. <br> 3. Import the configuration on a fresh load. | The `b2bSelectiveCheckout` setting is restored. The per-item selection state is NOT restored (it is ephemeral UI state). All items default to checked after import. | |
| B2B-IN-05 | Brand switching preserves selection | 1. With B2B + setting enabled, uncheck 2 items. <br> 2. Switch brand from PB to WS. | Selection state persists through brand changes. Checkbox styling updates to the new brand's `uiColor`. | |
| B2B-IN-06 | Saved for Later layout interaction | 1. Build a cart with 5 items. <br> 2. Move 2 unchecked items to Saved for Later. <br> 3. Toggle `savedForLaterDisplay` between 'rows' and 'cards'. | Moved items appear correctly in both Saved for Later layout modes. Items can be moved back to cart, where they appear with checkboxes checked by default. | |
