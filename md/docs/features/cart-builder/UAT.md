# UAT — Cart Builder

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs cartBuilder`
> Last generated: 2026-04-04

**Summary:** 17 test cases (P1: 5, P2: 10, P3: 2, P4: 0)

---

## Cart Builder — Opening

### TC-CB-001 — Cart Builder opens via screen ID

**Priority:** P1
**Tags:** `smoke`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- On the cart page (empty or with items)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to the Cart Builder overlay via goToScreenId | Cart Builder overlay is visible with its heading |

**Notes:** The Cart Builder is a full-screen overlay. It contains two tabs: Quick Start (default) and Custom.

---

### TC-CB-002 — Cart Builder overlay closes after preset selection

**Priority:** P1
**Tags:** `smoke`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- On the cart page (empty or with items)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the Cart Builder | Cart Builder is open |
| 2 | Select any preset (e.g., "Kitchen Essentials") | Cart Builder overlay is no longer visible after preset selection |

**Notes:** The Cart Builder auto-closes after any preset is selected. Users are returned directly to the cart page with the new items loaded.

---

## Cart Builder — Quick Start

### TC-CB-003 — Quick Start tab shows preset sections

**Priority:** P1
**Tags:** `smoke`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- On the cart page (empty or with items)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the Cart Builder | Cart Builder opens on the Quick Start tab by default |
| 2 | Verify preset section headings are visible | At least one of the 4 preset section headings is visible (Quick Carts, Rooms, Unique Rooms, Events) |

**Notes:** 42 presets are organized into 4 sections: Quick Carts (12), Rooms (11), Unique Rooms (5), Events (14). The headings label each group.

---

### TC-CB-004 — Load a Quick Start preset — cart is populated

**Priority:** P1
**Tags:** `smoke`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Empty cart (no items loaded)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the Cart Builder overlay | Cart Builder overlay is open |
| 2 | Click on the "Living Room" preset card | Cart now contains items — qty stepper is visible (Cart Builder closed and cart was populated) |

**Notes:** Clicking a preset card calls buildPresetCart(preset, brandId) under the hood and populates the cart. The Cart Builder overlay closes automatically after a preset is selected.

---

## Cart Builder — Quick Start Presets

### TC-CB-005 — "Living Room" preset loads furniture and decor items

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Living Room" preset selected
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the Living Room preset via the API and navigate to cart | Cart contains items (qty stepper visible) |
| 2 | Verify the cart contains at least one White Glove delivery item (sofa or chair) | Cart contains a furniture or White Glove delivery item from the Living Room preset |

**Notes:** The Living Room preset includes furniture (sofa, accent chair) and decor. White Glove items in this preset trigger the Furniture Checkout routing when mode is Patina.

---

### TC-CB-006 — "Kitchen Essentials" preset loads Williams-Sonoma items

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Brand set to Williams-Sonoma
- Cart Builder "Kitchen Essentials" preset selected

**Setup:**
- Brand: `williams-sonoma`
- Mode: `patina`
- Cart preset: "Kitchen Essentials"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the Kitchen Essentials preset with Williams-Sonoma brand | Cart contains Williams-Sonoma kitchen items |

**Notes:** The Kitchen Essentials preset is tagged for WS specifically (stand mixer, blender, etc.). Items include electrics that are eligible for Allstate protection plans.

---

### TC-CB-007 — "Primary Bedroom" preset loads bedroom furniture with White Glove delivery

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Primary Bedroom" preset selected
- Styling mode: Patina (to enable Furniture Checkout routing)

**Setup:**
- Mode: `patina`
- Cart preset: "Primary Bedroom"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the Primary Bedroom preset and navigate to cart | Cart contains bedroom furniture with White Glove delivery designation |
| 2 | Click Proceed to Checkout to verify furniture checkout routing fires | Furniture Checkout page loads (Patina mode + White Glove items triggers auto-routing) |

**Notes:** In Patina mode, any cart containing White Glove delivery items routes to the Furniture Checkout. The Primary Bedroom preset always includes at least one WG item (bed frame).

---

### TC-CB-008 — "Nursery" preset loads Pottery Barn Kids items

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Brand set to Pottery Barn Kids
- Cart Builder "Nursery" preset selected

**Setup:**
- Brand: `pottery-barn-kids`
- Mode: `patina`
- Cart preset: "Nursery"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the Nursery preset with PBK brand | Cart contains PBK nursery items |

**Notes:** The Nursery preset maps to baby/nursery item types (cribs, dressers, towels). PBK has dedicated products for these categories in pottery-barn-kids.js.

---

### TC-CB-009 — "Complete the Registry" preset auto signs in as Nadia

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder "Complete the Registry" preset selected
- User was not previously signed in

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the registry preset and navigate to cart | Cart shows registry items and the signed-in account is Nadia (registry owner) |

**Notes:** The Registry preset calls the isRegistry flag, which stamps items with registrant metadata and auto-signs in as Nadia (the persona used for registry demos). See PERSONAS.md for Nadia's account details.

---

## Cart Builder — Custom Mode

### TC-CB-010 — Custom tab is accessible in the Cart Builder

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- On the cart page (empty or with items)
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the Cart Builder | Cart Builder is open on Quick Start tab |
| 2 | Click the "Custom" tab to switch to custom item-by-item mode | Custom mode is active — item type selector or category grid is visible |

**Notes:** Custom mode allows building a cart one item type at a time. The item type picker shows 40 categories from itemTypes.js.

---

### TC-CB-011 — Custom mode — add a furniture item to the cart

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder open on Custom tab

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open Cart Builder and switch to Custom tab | Cart Builder opens |
| 2 | Click the Custom tab | Custom mode is active |
| 3 | Click on a furniture item type (e.g., Sofa) | Item is added to the custom cart preview |

**Notes:** In Custom mode, clicking a category tile adds one item of that type to the cart preview (right panel). The item resolves to a real product from the active brand's catalog.

---

### TC-CB-012 — Custom mode — add multiple items with quantities

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder open on Custom tab
- No items yet added to the custom cart

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open Cart Builder on Custom tab | Cart Builder is open |
| 2 | Switch to Custom tab | Custom mode is active |
| 3 | Add a candle item | Candle item appears in the cart preview |
| 4 | Add a vase item | Cart preview panel shows multiple items and Build Cart button is available |

**Notes:** Items accumulate in the cart preview panel on the right as the user clicks category tiles. Quantities can be adjusted via the qty stepper in the preview panel.

---

### TC-CB-013 — Cart preview panel updates as items are added

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder open on Custom tab

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open Cart Builder and switch to Custom tab | Cart Builder opens |
| 2 | Switch to Custom tab and add a pillow item | Custom tab active |
| 3 | Click Pillow item type | Cart preview panel immediately reflects the added pillow item
    > *Note: The preview panel is the right column of the Cart Builder. It updates in real time without requiring an explicit "Add" confirmation.* |

---

### TC-CB-014 — Attribute panel toggles apply to custom-mode items

**Priority:** P2
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder open on Custom tab
- At least one item added to the custom cart preview

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open Cart Builder, switch to Custom tab, add an item | Cart Builder opens |
| 2 | Switch to Custom tab and add a throw blanket | Custom tab is active |
| 3 | Click "Throw Blanket" item type to add it | Attribute toggle panel appears for the added item |
| 4 | Toggle the "Sale" attribute on for the item | Sale attribute checkbox is checked — item will be built with a sale price |

**Notes:** The AttributePanel.jsx component provides per-item toggles for: sale price, backorder availability, personalization, gift wrapping, White Glove delivery, and BOPIS eligibility.

---

## Cart Builder — Edge Cases

### TC-CB-015 — Loading a new preset resets the existing cart

**Priority:** P3
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart already has items loaded (Living Room preset)
- Cart Builder is about to load a different preset

**Setup:**
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Verify cart has Living Room items before loading a new preset | Cart has items from the Living Room preset |
| 2 | Open the Cart Builder and select the Kitchen Essentials preset | Cart Builder opens (existing cart items are still there behind the overlay) |
| 3 | Click the "Kitchen Essentials" preset | Living Room items are no longer in the cart — preset replaced the previous cart contents
    > *Note: The Cart Builder replaces (not appends to) the existing cart when a preset is selected. This is intentional behavior: each preset is a complete cart scenario, not additions to an existing one.* |

---

### TC-CB-016 — Cart preview panel shows item count

**Priority:** P3
**Tags:** `regression`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder open on Quick Start tab

**Setup:**
- Mode: `patina`
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open Cart Builder and hover over the Living Room preset to see the preview | Cart Builder is open |
| 2 | Hover over a preset card to see item count in preview | Item count is visible on the preset card or in the preview panel
    > *Note: Preset cards show a count of how many item types will be added. The preview panel on the right also shows a running total as items are selected in Custom mode.* |

---

## Screen ID Smoke Tests

### TC-CB-017 — MODAL-CART-BUILDER renders without errors

**Priority:** P1
**Tags:** `smoke`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart Builder overlay open

**Setup:**
- Screen ID: `MODAL-CART-BUILDER`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to MODAL-CART-BUILDER via goToScreenId and confirm the page renders | Page renders without console errors |

---
