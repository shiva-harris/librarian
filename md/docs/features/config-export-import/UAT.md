# Config Export/Import — UAT Test Cases

> Feature: Save and restore complete demo configurations as JSON files
> Source: `src/utils/configSchema.js`, `src/components/controls/ControlPanel.jsx`

---

## Prerequisites

- Patina running locally or on GitHub Pages
- Control Panel open in dev mode (Debug Tools section visible)

---

## Test Cases

### 1. Export

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Export with default settings | Click "Export Config" in Debug Tools. | JSON file downloads named `checkout-config-YYYY-MM-DD.json` with today's date. |
| 1.2 | File structure | Open the exported JSON file. | Contains `meta`, `settings`, `cart`, and `availability` top-level keys. |
| 1.3 | Meta layer | Inspect `meta` in the JSON. | Contains `configVersion` ("1.0"), `name`, `brandId` (active brand), `createdAt` (ISO timestamp), `prototypeVersion`. |
| 1.4 | Settings layer | Inspect `settings` in the JSON. | Contains all Control Panel settings as key-value pairs matching current state. |
| 1.5 | Cart layer (empty) | Export with an empty cart. | `cart` is an empty array `[]`. |
| 1.6 | Cart layer (with items) | Build a cart, then export. | `cart` contains normalized item objects with name, itemNum, price, qty, delivery, attributes, etc. |
| 1.7 | Availability layer | Load an NLA scenario, export. | `availability` contains overrides for items that aren't "available" (e.g., `{ "ITEM123": { "status": "notAvailable" } }`). |
| 1.8 | Export with modified settings | Change several settings (saleMode on, brand to WE, dark mode), then export. | Exported JSON reflects all modified settings. |

### 2. Cart Item Normalization

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Builder items | Build a custom cart via Cart Builder, export. | Items have `itemNum` (from productSku), normalized price, delivery window, and attributes. |
| 2.2 | Scenario items | Load NLA scenario, export. | Scenario items retain their `itemNum`, availability status, and backorder dates. |
| 2.3 | Sale pricing | Add items on sale (via Cart Builder sale attribute). Export. | `salePrice` is calculated from base price and discount percentage. |
| 2.4 | Clearance pricing | Add clearance items. Export. | `salePrice` uses $.97 rounding (price ends in .97). |
| 2.5 | Delivery window | Export any cart. | Each item has a `delivery` field with a realistic date range (e.g., "Mar. 15 - Mar. 22"). |

### 3. Import

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Import valid config | Click "Import Config." Select a previously exported JSON file. | Brand switches to the imported brand. Settings update to match. Cart populates with imported items. |
| 3.2 | Brand restoration | Export with WS, switch to PB, import the WS config. | Brand switches back to Williams Sonoma. Logo, colors, navigation all update. |
| 3.3 | Settings restoration | Export with saleMode on, holidayMode on. Reset settings. Import. | Both saleMode and holidayMode are restored to on. |
| 3.4 | Cart restoration | Export with 5 items. Clear cart. Import. | Cart repopulates with the same 5 items. |
| 3.5 | Unknown keys ignored | Manually add `"fakeKey": true` to the settings object in a JSON file. Import. | Import succeeds. `fakeKey` is silently ignored. App state is not affected by unknown keys. |
| 3.6 | Missing keys get defaults | Export, then remove `saleMode` from the settings object. Import. | `saleMode` gets its default value (false) instead of being undefined. |

### 4. Import Validation

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | Invalid JSON | Try to import a non-JSON file (e.g., a text file). | Import fails silently. No changes to app state. |
| 4.2 | Missing meta | Import a JSON file with `settings` but no `meta` key. | Import fails. No changes. |
| 4.3 | Missing settings | Import a JSON file with `meta` but no `settings` key. | Import fails. No changes. |
| 4.4 | Empty object | Import `{}`. | Import fails. No changes. |
| 4.5 | Null input | Import is called with null. | Returns null. No changes. |

### 5. Round-Trip

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Full round-trip | Set brand to MG. Enable saleMode, holidayMode. Build a 6-item cart. Export. Reset everything. Import. | App state matches the original: MG brand, sale mode on, holiday mode on, same 6 items in cart. |
| 5.2 | Cross-session round-trip | Export a config. Close the browser. Reopen Patina. Import the config. | State restores correctly even across sessions. |
| 5.3 | Cross-machine sharing | Export on one machine. Copy the JSON file to another machine running Patina. Import. | Config restores on the second machine (assuming same version). |

### 6. Availability Round-Trip

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | NLA items preserved | Load NLA scenario. Export. Clear cart. Import. | NLA items restore with `availability: 'notAvailable'` status. |
| 6.2 | Backorder items preserved | Load Backorder scenario. Export. Clear. Import. | Backorder items restore with backorder dates. |
| 6.3 | Partial items preserved | Load Partial scenario. Export. Clear. Import. | Partial items restore with `availableQty` values. |

### 7. Edge Cases

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Export empty state | Fresh Patina load, no changes. Export. | Valid JSON with default settings, empty cart, empty availability. |
| 7.2 | Very large cart | Build a cart with 50+ items. Export and reimport. | Round-trip succeeds without data loss. All items preserved. |
| 7.3 | Version mismatch | Edit the JSON to change `meta.prototypeVersion` to an older version. Import. | Import succeeds gracefully. Unknown keys ignored, missing keys get defaults. |
