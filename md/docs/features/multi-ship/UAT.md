# UAT: Multi-Ship

**Feature:** Multi-Ship (Per-Item Address Assignment)
**Key:** MSH
**Status:** Implemented
> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.5

---

## Overview

Multi-ship allows customers to ship different items in their cart to different addresses.
Each shippable item displays a product thumbnail and an address dropdown. When items are
assigned to 2+ unique addresses, a shipping summary groups items by destination with delivery
estimates and subtotals. NLA items are automatically excluded from shipping assignment.

### Setup

```js
// Load a cart with 3+ items and navigate to checkout
window.__PATINA.loadPreset('quickCart')
window.__PATINA.goTo('checkout')
// Sign in first if not already signed in
```

---

## Test Cases -- Panel Display (REQ-MSH-001)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-001 | Multi-ship panel opens | Signed-in checkout, 2+ items | 1. Click "Ship to Multiple Addresses" link. | MultiShipPanel slides in from the right. Header shows "Ship to Multiple Addresses" with brand CTA color background. Close (X) button in top-right. |
| TC-MSH-002 | Desktop panel width | Desktop viewport (>768px) | 1. Open multi-ship panel. | Panel width is `desktopWidth` (default 28vw). |
| TC-MSH-003 | Panel z-index layering | Panel open | 1. Observe panel and backdrop. | Panel has z-index 200. Backdrop at z-150 with bg-black/50 overlay. |
| TC-MSH-004 | Header uses brand CTA color | PB brand, panel open | 1. Observe header bar. | Header background uses brand CTA color. White text for "Ship to Multiple Addresses" title. |
| TC-MSH-005 | Close via X button | Panel open | 1. Click X button in top-right. | Panel closes. |
| TC-MSH-006 | Close via backdrop click | Panel open | 1. Click on the backdrop overlay. | Panel closes. |
| TC-MSH-007 | Scrollable body | Panel open, many items | 1. Add 8+ items to cart. 2. Open panel. | Body section is scrollable (flex-1 overflow-y-auto). Header and footer remain fixed. |
| TC-MSH-008 | Footer Apply button | Panel open | 1. Observe footer. | Full-width "Apply" button with brand CTA styling. |
| TC-MSH-009 | Apply button action | Panel open, addresses assigned | 1. Click "Apply" button. | Address assignments are committed. Panel closes. |

---

## Test Cases -- Per-Item Address Assignment (REQ-MSH-002)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-010 | Item row displays product info | Panel open, items in cart | 1. Observe any item row. | Shows: 80x80px product thumbnail, product name (truncated if long), quantity badge. |
| TC-MSH-011 | Ship to label above dropdown | Panel open | 1. Observe item row. | "Ship to:" label appears above the address dropdown. |
| TC-MSH-012 | Dropdown shows first 10 addresses | Panel open | 1. Open address dropdown for any item. | Populated with first 10 addresses from the address pool. |
| TC-MSH-013 | Address option format | Panel open, dropdown open | 1. Observe dropdown options. | Each option shows: name + street + city + state + zip. |
| TC-MSH-014 | Registry address display | Panel open, registry address in pool | 1. Observe address dropdown option for a registrant. | Shows "Registry Address" instead of the street address. |
| TC-MSH-015 | Default selection is primary address | Panel open | 1. Observe default selection in each dropdown. | All items default to the cart's primary selected address. |
| TC-MSH-016 | Change address for one item | Panel open, 3 items | 1. Change Item 2's dropdown to a different address. | Item 2 shows new address. Items 1 and 3 retain original address. |
| TC-MSH-017 | onAddressChange fires on selection | Panel open | 1. Change an item's address. | `onAddressChange(itemKey, addressId)` callback fires with correct item key and selected address ID. |
| TC-MSH-018 | Multiple items to different addresses | Panel open, 3 items | 1. Assign each item to a different address. | Each item shows its unique address. |

---

## Test Cases -- NLA Item Exclusion (REQ-MSH-003)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-019 | NLA items excluded from panel | Cart with 4 items, 1 NLA | 1. Load scenario or inject NLA on one item. 2. Open multi-ship panel. | Only 3 items appear in the panel. The NLA item is filtered out. |
| TC-MSH-020 | Item count reflects shippable only | Cart with 5 items, 2 NLA | 1. Open multi-ship panel. | Panel header or count shows 3 items (5 total minus 2 NLA). |
| TC-MSH-021 | All items NLA edge case | Cart where all items are NLA | 1. Attempt to open multi-ship panel. | Panel shows no items (empty state or panel does not open). |

---

## Test Cases -- Shipping Summary (REQ-MSH-004)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-022 | Summary appears with 2+ unique addresses | Panel open, 2 items assigned to different addresses | 1. Assign Item 1 to Address A, Item 2 to Address B. | Shipping summary section appears below the item list. |
| TC-MSH-023 | Summary hidden with 1 address | Panel open, all items same address | 1. Keep all items on the same address. | No shipping summary section. Guidance text shown instead. |
| TC-MSH-024 | Address group shows recipient name | Summary visible, 2 groups | 1. Observe each address group. | Each group shows the recipient's name. |
| TC-MSH-025 | Address group shows full address | Summary visible | 1. Observe address group details. | Each group shows the full address (street, city, state, zip). |
| TC-MSH-026 | Registry address shows gift icon | Summary visible, registry address group | 1. Assign item to a registry address. 2. Observe summary. | Registry address group shows "Registry Address" label with a gift icon next to the recipient's name. |
| TC-MSH-027 | Item count per address group | Summary visible, 2 items to Address A, 1 to Address B | 1. Observe item counts. | Address A shows 2 items. Address B shows 1 item. |
| TC-MSH-028 | Delivery date estimates | Summary visible | 1. Observe delivery dates per group. | Each group shows an estimated delivery date, rotating through 4 simulated windows (Feb. 18-22, Feb. 25-Mar. 1, Mar. 3-8, Mar. 10-15). |
| TC-MSH-029 | Subtotal per address group | Summary visible | 1. Observe subtotals. | Each group shows a subtotal calculated from item prices times quantities for items in that group. |

---

## Test Cases -- Item Key Resolution (REQ-MSH-005)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-030 | Scenario item uses itemNum | Scenario cart loaded, panel open | 1. Load scenario. 2. Open multi-ship panel. 3. Change address for an item. | Item keyed by `itemNum`. Address assignment persists across panel open/close. |
| TC-MSH-031 | Builder item uses id | Builder cart, panel open | 1. Build cart via Cart Builder. 2. Open multi-ship panel. 3. Change address. | Item keyed by `id`. Assignment persists. |
| TC-MSH-032 | Fallback index key | Item with neither itemNum nor id | 1. Open multi-ship panel. | Item keyed by `'item-' + idx`. Still functions correctly. |
| TC-MSH-033 | Keys stable across open/close | Panel open, addresses assigned | 1. Assign addresses. 2. Close panel. 3. Reopen panel. | Address assignments persist in `itemAddressMap`. Same selections shown. |

---

## Test Cases -- Dark Mode (REQ-MSH-006)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-034 | Dark mode panel background | Dark mode enabled | 1. Open multi-ship panel. | Panel background is `#1a1714` (dark canvas). |
| TC-MSH-035 | Dark mode item card styling | Dark mode, panel open | 1. Observe item cards. | Item card backgrounds: `#242120` with `#3a3530` borders. |
| TC-MSH-036 | Dark mode text colors | Dark mode, panel open | 1. Observe text throughout panel. | Text uses warm dark palette. Guidance text in `text-gray-400`. Item names and addresses readable. |
| TC-MSH-037 | Dark mode dropdown styling | Dark mode, panel open | 1. Observe and open address dropdown. | Dropdown uses `#2e2a27` background with `#3a3530` borders. Text is readable. |
| TC-MSH-038 | Dark mode header uses adapted CTA | Dark mode, panel open | 1. Observe header bar. | Header uses adapted CTA color via `DS.darkColors.brandCta`. |
| TC-MSH-039 | Dark mode divider | Dark mode, panel open | 1. Observe dividers between items. | Divider uses `DS.patina.divider` token when available. |

---

## Test Cases -- Mobile Layout (REQ-MSH-007)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-040 | Mobile full-width bottom sheet | Mobile viewport (<768px) | 1. Enable device preview mobile. 2. Open multi-ship panel. | Panel renders at 100vw width. |
| TC-MSH-041 | Mobile panel height | Mobile viewport | 1. Observe panel height. | Panel is 95vh, positioned at bottom of viewport. |
| TC-MSH-042 | Mobile full-screen backdrop | Mobile viewport, panel open | 1. Observe backdrop. | Backdrop covers full screen. |
| TC-MSH-043 | Mobile same content and interactions | Mobile viewport | 1. Change addresses, observe summary. | Same item rows, dropdowns, and summary as desktop. All interactions work. |
| TC-MSH-044 | Mobile touch-friendly dropdowns | Mobile viewport | 1. Tap address dropdown. | Dropdown opens correctly. Options are touch-friendly (adequate tap target size). |

---

## Test Cases -- Patina Tone Styling (REQ-MSH-008)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-045 | Patina tone font family | Patina mode with custom font tone | 1. Open multi-ship panel. | Header title and section headings use `tone.fontFamily` from `getToneStyle(DS)`. |
| TC-MSH-046 | Patina tone uppercase casing | Patina mode with uppercase tone | 1. Observe headings. | Headings apply `textTransform: uppercase` when `tone.casing === 'uppercase'`. |
| TC-MSH-047 | Patina CTA color on button | Patina mode | 1. Observe "Apply" button and header. | CTA uses Patina-specific color via `getPatinaCtaColor(DS)` when available. |

---

## Test Cases -- ScreenID Badge (REQ-MSH-009)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-048 | ScreenID badge visible | `showScreenIds` enabled, panel open | 1. Enable screen IDs. 2. Open multi-ship panel. | Badge "FLYOUT-MULTISHIP" visible on the panel. |
| TC-MSH-049 | ScreenID hidden when disabled | `showScreenIds` disabled | 1. Open multi-ship panel. | No screen ID badge. |
| TC-MSH-050 | ScreenID hidden in demo mode | `demoMode` enabled | 1. Open multi-ship panel. | Badge hidden in demo mode. |

---

## Test Cases -- Styling Modes

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-051 | Current Design mode | `stylingMode = 'currentDesign'` | 1. Open multi-ship panel. | Flat styling, no rounded corners, standard borders, bold headings. |
| TC-MSH-052 | Trendy mode | `stylingMode = 'trendy'` | 1. Open multi-ship panel. | Rounded corners on cards and buttons. Shadows applied. |
| TC-MSH-053 | Patina mode | `stylingMode = 'patina'` | 1. Open multi-ship panel. | Warm Patina styling. Light heading weights, warm borders. No rounded corners. |

---

## Test Cases -- Edge Cases

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-MSH-054 | Single item cart | Cart with 1 item | 1. Open multi-ship panel. | Panel shows 1 item with address dropdown. No shipping summary (only 1 address possible). |
| TC-MSH-055 | Large cart (10+ items) | Cart with 12 items | 1. Open multi-ship panel. | All items visible with scrollable body. Performance acceptable. |
| TC-MSH-056 | Brand switch with panel open | Panel open, switch brand | 1. Open multi-ship panel. 2. Switch brand via dev API. | Header color updates to new brand CTA. Button color updates. |
| TC-MSH-057 | Assign all items to same address | 3 items, all to Address A | 1. Assign all to same address. | Functionally equivalent to single-ship. Summary section hidden (only 1 unique address). |
| TC-MSH-058 | Guest checkout -- no multi-ship | Guest checkout flow | 1. Navigate to checkout as guest. | No "Ship to multiple addresses" link. Guest users have no saved address book. |
| TC-MSH-059 | Order confirmation with multi-ship | Multi-ship addresses applied, order placed | 1. Assign items to different addresses. 2. Place order. 3. View confirmation. | Confirmation page shows items grouped by shipping address with delivery addresses displayed. |

---

*59 test cases covering panel display, per-item assignment, NLA exclusion, shipping summary, item key resolution, dark mode, mobile, Patina tone, ScreenID, styling modes, and edge cases.*
