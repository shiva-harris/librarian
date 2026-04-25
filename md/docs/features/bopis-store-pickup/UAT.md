# UAT: BOPIS Store Pickup

**Feature:** BOPIS (Buy Online, Pick Up In Store) Store Picker Flyout
**Status:** Implemented
> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.2

---

## Overview

The StorePickerFlyout is a right-sliding panel that lets customers select a nearby store
for in-store pickup. It supports search-by-ZIP and distance filtering (10, 25, 50, 100
miles). Stores are sorted by distance with pickup-available stores shown first. The flyout
is triggered when switching an item to in-store pickup or changing the store for an
existing BOPIS item.

### Brand Store Support

| Brand | Store Count | Notes |
|-------|-------------|-------|
| Pottery Barn | 8 | 6 pickup-available, 2 unavailable |
| Williams Sonoma | 9 | 8 pickup-available, 1 unavailable |
| West Elm | 8 | 7 pickup-available, 1 unavailable |
| PB Kids | 4 | 3 pickup-available, 1 unavailable |
| PB Teen | 1 | 1 pickup-available |
| Rejuvenation | 1 | 1 pickup-available |
| Mark and Graham | 0 | Online-only, no stores |
| Green Row | 0 | Online-only, no stores |
| Dormify | 0 | Online-only, no stores |

### Setup (all test cases)

```js
// Set a brand with stores
window.__PATINA.setBrand('pottery-barn')

// Load a cart with BOPIS-eligible items
window.__PATINA.loadPreset('quickBuild-livingRoom')

// Navigate to cart
window.__PATINA.goTo('cart')
```

---

## Test Cases — Flyout Display

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-001 | Store picker flyout opens | Cart has BOPIS-eligible item | 1. Click "Switch to In-Store Pickup" or "Change Store" on an item. | StorePickerFlyout slides in from the right. Shows: header ("Find & Select a Store"), product info area (item image + name), ZIP search bar, miles dropdown, and store results list. |
| TC-BOP-002 | Flyout shows product info | Flyout open for a specific item | 1. Check the product info section. | Shows the item's image (16x16 container, rounded, with ProductImage component), and item name in bold uppercase text. |
| TC-BOP-003 | Default ZIP pre-filled | Flyout open; defaultZip = '94102' | 1. Check ZIP input field. | Pre-filled with "94102" (or the customer's ZIP if set). |
| TC-BOP-004 | Store results for default ZIP | Flyout open; ZIP = 94102 | 1. Observe store list. | Shows nearby stores for the current brand, sorted by distance. Pickup-available stores appear first. Each store shows: name, location, distance in miles, and pickup status. |
| TC-BOP-005 | Backdrop click closes flyout | Flyout open | 1. Click on the semi-transparent backdrop. | Flyout closes. Control returns to the cart page. |
| TC-BOP-006 | Escape key closes flyout | Flyout open | 1. Press Escape. | Flyout closes. |
| TC-BOP-007 | Close button closes flyout | Flyout open | 1. Click the X button in the flyout header. | Flyout closes. Close button has `aria-label="Close store picker"`. |

---

## Test Cases — Search and Filtering

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-008 | Search by ZIP code | Flyout open | 1. Clear the ZIP field. 2. Type "94304" (Palo Alto). 3. Click "Search" or press Enter. | Store list updates to show stores sorted by distance from 94304. Nearest stores (like Palo Alto Stanford Shopping Center) appear first. |
| TC-BOP-009 | ZIP validation: only 5 digits | Flyout open | 1. Type "abc123" in ZIP field. | Input strips non-digits and limits to 5 characters. Only "12300" is retained (or fewer digits). |
| TC-BOP-010 | ZIP search requires 5 digits | Flyout open | 1. Type "941" (only 3 digits). 2. Click Search. | Search does not execute (guarded by `searchZip.length === 5 && /^\d{5}$/`). Store list remains unchanged. |
| TC-BOP-011 | Enter key triggers search | Flyout open; valid 5-digit ZIP entered | 1. Type "94108". 2. Press Enter. | Search executes (handleKeyDown calls handleSearch on Enter key). Store list updates. |
| TC-BOP-012 | Miles filter: 10 miles | Flyout open | 1. Select "10 Miles" from the dropdown. | Only stores within 10 miles of the active ZIP are shown. Farther stores are filtered out. |
| TC-BOP-013 | Miles filter: 25 miles (default) | Flyout open | 1. Check default dropdown value. | "25 Miles" is selected by default. Store results filtered to 25-mile radius. |
| TC-BOP-014 | Miles filter: 50 miles | Flyout open | 1. Select "50 Miles". | More stores appear as the radius expands. |
| TC-BOP-015 | Miles filter: 100 miles | Flyout open | 1. Select "100 Miles". | Maximum radius. All or nearly all brand stores visible. |
| TC-BOP-016 | No stores found within radius | Flyout open; narrow radius + distant ZIP | 1. Enter ZIP "10001" (NYC) and select "10 Miles". 2. For a CA-only brand. | Empty state: Store icon, "No stores found within 10 miles" message, "Try increasing the search radius" hint. |

---

## Test Cases — Store Selection

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-017 | Select a store with pickup available | Store with `pickupAvailable: true` | 1. Click "Free Store Pickup" button on an available store. | `onSelectStore(itemId, store)` is called. Flyout closes (or remains open per implementation). Item updates to BOPIS delivery with the selected store. |
| TC-BOP-018 | Store with pickup unavailable | Store with `pickupAvailable: false` (e.g., PB Santa Clara) | 1. Locate a store marked unavailable. | Shows "Store pickup not available." in italic gray text. No "Free Store Pickup" button. |
| TC-BOP-019 | Pickup available label | Available store | 1. Check the store entry. | Shows "Pickup: Today" in bold text above the "Free Store Pickup" button. |
| TC-BOP-020 | "Current Brand" badge | Any store in the list | 1. Check the store name area. | Each store shows a small "Current Brand" badge next to the store name (bordered, uppercase, small text). |
| TC-BOP-021 | Store distance display | Stores listed | 1. Check distance values. | Each store shows distance in miles (e.g., "3.2 miles"). Distance is calculated using the fake heuristic based on ZIP numeric difference. |

---

## Test Cases — Brand Variations

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-022 | Pottery Barn stores | Brand: PB | 1. `window.__PATINA.setBrand('pottery-barn')`. 2. Open store picker. | Shows up to 8 PB stores (Corte Madera, Walnut Creek, Palo Alto, Burlingame, San Ramon, Roseville, Santa Clara, Emeryville). |
| TC-BOP-023 | Williams Sonoma stores | Brand: WS | 1. `window.__PATINA.setBrand('williams-sonoma')`. 2. Open store picker. | Shows up to 9 WS stores including Union Square and Sacramento. |
| TC-BOP-024 | West Elm stores | Brand: WE | 1. `window.__PATINA.setBrand('west-elm')`. 2. Open store picker. | Shows up to 8 WE stores (Emeryville, Mill Valley, San Mateo, San Ramon, Campbell, Roseville, Sacramento, Vacaville). |
| TC-BOP-025 | PB Kids stores (smaller set) | Brand: PBK | 1. `window.__PATINA.setBrand('pottery-barn-kids')`. 2. Open store picker. | Shows 4 PBK stores only (Palo Alto, San Ramon, Roseville, Corte Madera). |
| TC-BOP-026 | PB Teen: single store | Brand: PBT | 1. `window.__PATINA.setBrand('pottery-barn-teen')`. 2. Open store picker. | Shows only 1 store (Mill Valley Strawberry Village). |
| TC-BOP-027 | Rejuvenation: single store | Brand: RJ | 1. `window.__PATINA.setBrand('rejuvenation')`. 2. Open store picker. | Shows only 1 store (Berkeley Fourth Street). |
| TC-BOP-028 | Online-only brand: no stores | Brand: Mark and Graham | 1. `window.__PATINA.setBrand('mark-and-graham')`. 2. Attempt to open store picker. | Either the store picker button is hidden (no stores for brand), or if flyout opens, it shows the empty state immediately. `getStoresForBrand('mark-and-graham')` returns `[]`. |
| TC-BOP-029 | Green Row: no stores | Brand: Green Row | 1. `window.__PATINA.setBrand('green-row')`. | Same as TC-BOP-028: empty store list. |

---

## Test Cases — Store Sorting

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-030 | Available stores sorted before unavailable | Brand with mixed availability (e.g., PB) | 1. Open store picker. | Pickup-available stores appear first in the list, then unavailable stores. Within each group, sorted by distance ascending. |
| TC-BOP-031 | Distance sorting within availability group | Multiple stores at different distances | 1. Open store picker with ZIP 94102 (SF). | Among pickup-available stores, closest store appears first. Among unavailable stores, closest first. |

---

## Test Cases — Flyout Width

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-032 | Desktop flyout width | Desktop viewport (>768px); `desktopWidth = 28` | 1. Open store picker on desktop. | Flyout width is 28% of viewport width (or as set by `desktopWidth` prop). |
| TC-BOP-033 | Mobile flyout width | Mobile viewport (<768px) or mobile layout | 1. Enable mobile preview. 2. Open store picker. | Flyout takes 100% of viewport width (`100vw`) on mobile. |

---

## Test Cases — Disclaimer

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-034 | Disclaimer text shown | Store results visible (>0 stores) | 1. Scroll to bottom of store list. | Shows disclaimer: "Prices and promotions may vary in stores. We make every effort to give you current product availability information..." |
| TC-BOP-035 | Disclaimer hidden when no stores | No stores found | 1. Search with a ZIP that returns 0 stores within radius. | Disclaimer text is not rendered when `visibleStores.length === 0`. |

---

## Mode and Theme Variations

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-036 | Store picker in dark mode | Dark mode patina active | 1. Switch to dark mode. 2. Open store picker. | Dark flyout background. Light text for store names and addresses. Header border uses dark adaptation (`border-gray-700`). Search input adapts to dark theme. CTA buttons use adapted dark brand colors. |
| TC-BOP-037 | Store picker in Patina mode | `stylingMode = 'patina'` | 1. `window.__PATINA.setSetting('stylingMode', 'patina')`. 2. Open store picker. | Patina copy variants for heading ("Find & Select a Store" or patina override). CTA uses patina CTA color. DS tokens applied for inputs and buttons. |
| TC-BOP-038 | Store picker in Trendy mode | `stylingMode = 'trendy'` | 1. `window.__PATINA.setSetting('stylingMode', 'trendy')`. 2. Open store picker. | Flyout container and buttons may have rounded corners per Trendy DS. Close button has rounded-full style. |
| TC-BOP-039 | Store picker on mobile viewport | Mobile preview (375px) | 1. Enable mobile preview. 2. Open store picker. | Flyout takes full width. ZIP input, miles dropdown, and Search button stack or fit within narrow space. Store cards are fully visible. Scroll works on touch. |

---

## Accessibility

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-040 | Close button aria-label | Flyout open | 1. Inspect close button. | Has `aria-label="Close store picker"`. |
| TC-BOP-041 | Screen ID badge | `showScreenIds = true` | 1. Enable screen IDs. 2. Open store picker. | Shows "FLYOUT-STORE-PICKER" debug badge. |
| TC-BOP-042 | Keyboard navigation | Flyout open | 1. Tab through flyout elements. | Focus moves through: close button, ZIP input, miles dropdown, Search button, store pickup buttons. All interactive elements reachable via keyboard. |
| TC-BOP-043 | Escape key closes flyout | Flyout open; focus inside flyout | 1. Press Escape. | Flyout closes via the `handleKey` event listener. Works from any focused element within the flyout. |

---

## Test Cases -- BOPIS Delivery Group (REQ-BOP-009)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-044 | BOPIS items grouped separately in cart | Cart has 1 BOPIS item + 1 Ship-to-Home item | 1. Assign one item to in-store pickup. 2. Observe cart page delivery groups. | BOPIS item appears in a "Pick Up In Store" delivery group. Ship-to-Home item in its own group. |
| TC-BOP-045 | BOPIS group shows store details | BOPIS item assigned to a store | 1. Observe the BOPIS delivery group. | Group shows the selected store name and address within the delivery group header/body. |
| TC-BOP-046 | BOPIS delivery is $0 shipping | Cart with BOPIS items | 1. Observe order summary shipping line. | BOPIS items contribute $0 to shipping total. `FREE_DELIVERY_TYPES` includes "bopis". |
| TC-BOP-047 | BOPIS items ineligible for rush | BOPIS item in cart | 1. Attempt to enable rush shipping for BOPIS item. | Rush option unavailable for BOPIS items. Blocker reason provided (in `RUSH_INELIGIBLE_TYPES`). |
| TC-BOP-048 | BOPIS group icon distinct | Cart with BOPIS + Ship-to-Home groups | 1. Observe delivery group icons. | "Pick Up In Store" group has a dedicated BOPIS icon distinct from standard delivery type icons. |
| TC-BOP-049 | BOPIS group on checkout page | Checkout page with BOPIS items | 1. `window.__PATINA.goTo('checkout')`. 2. Observe delivery groups. | BOPIS items appear in their own delivery group on checkout with store details visible. |
| TC-BOP-050 | Multiple BOPIS items same store | 2 items assigned to same store | 1. Assign 2 items to the same store. | Both items grouped in one "Pick Up In Store" group for that store. |

---

## Test Cases -- Quick Start BOPIS Preset (REQ-BOP-010)

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-051 | BOPIS preset in Quick Builds section | Cart builder open | 1. Open cart builder. 2. Navigate to Quick Start / Quick Builds. | "BOPIS Order" preset visible in the preset list. |
| TC-BOP-052 | Preset loads items for current brand | Brand = PB, cart builder | 1. Click the BOPIS Order preset. | Cart loads with PB-appropriate items for in-store pickup. |
| TC-BOP-053 | Preset items pre-assigned to stores | BOPIS preset loaded | 1. Observe cart items after preset loads. | Items are pre-assigned to a nearby store. BOPIS delivery group visible immediately. |
| TC-BOP-054 | Preset works with WS brand | Brand = WS | 1. `window.__PATINA.setBrand('williams-sonoma')`. 2. Load BOPIS preset. | Loads WS-appropriate items assigned to WS stores. |
| TC-BOP-055 | Preset works with WE brand | Brand = WE | 1. `window.__PATINA.setBrand('west-elm')`. 2. Load BOPIS preset. | Loads WE-appropriate items assigned to WE stores. |

---

## Test Cases -- Change Store Flow

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-056 | Change store for existing BOPIS item | Item already assigned to Store A | 1. Click "Change Store" on the BOPIS item. | StorePickerFlyout opens showing the item info. Current store may be pre-highlighted. |
| TC-BOP-057 | Select different store | Change store flyout open | 1. Select Store B (different from current). | Item's store assignment updates from Store A to Store B. Delivery group updates with new store info. |
| TC-BOP-058 | Switch BOPIS item back to shipping | BOPIS item in cart | 1. Click "Switch to Ship to Home" on the BOPIS item. | Item moves from "Pick Up In Store" group back to standard Ship-to-Home delivery group. Store assignment removed. |

---

## Test Cases -- Edge Cases

| TC | Description | Preconditions | Steps | Expected Result |
|----|-------------|---------------|-------|-----------------|
| TC-BOP-059 | All items BOPIS | Cart with 3 items, all assigned to stores | 1. Assign all items to in-store pickup. | All items in "Pick Up In Store" group. Shipping total is $0 for entire order. |
| TC-BOP-060 | Mix of BOPIS and multiple delivery types | Cart with BOPIS, White Glove, and standard items | 1. Observe cart page. | Three delivery groups: "Pick Up In Store", "White Glove Delivery", and "Ship to Home". Each with appropriate items. |
| TC-BOP-061 | Sacramento ZIP store search | Flyout open, ZIP = 95814 | 1. Enter "95814" (Sacramento). 2. Search. | Sacramento stores appear at top of list (nearest). SF stores appear farther away. |
