# Config Export/Import — Requirements

> Feature: Save and restore complete demo configurations as JSON files
> Source: `src/utils/configSchema.js`, `src/components/controls/ControlPanel.jsx`

---

## Description

The Config Export/Import system snapshots Patina's full state into a portable JSON file
with four layers: meta, settings, cart, and availability. This enables saving, sharing,
and restoring complete demo configurations — a presenter can set up a specific brand,
cart, and settings combination, export it, and another person can import it to see the
exact same state.

Export triggers a browser file download. Import reads a JSON file via a hidden file input
and restores the brand, all settings, and cart contents.

---

## Requirements

### Export

1. The "Export Config" button in the Control Panel's Debug Tools section triggers a JSON file download.
2. The exported file is named `checkout-config-YYYY-MM-DD.json` with the current date.
3. The JSON file contains four layers:
   - **meta**: config version, name, description, brand ID, creation timestamp, prototype version, optional share URL.
   - **settings**: complete copy of all Control Panel toggle values.
   - **cart**: normalized array of all active cart items (both scenario and builder shapes unified into canonical format).
   - **availability**: per-item availability overrides (only items that aren't "available").
4. Cart items from either shape (scenario items with `itemNum` or builder items with `productSku`) are normalized into a canonical format via `normalizeCartItem()`.
5. The canonical cart item format includes: name, itemNum, itemTypeId, image, price, salePrice, qty, delivery window, deliveryType, attributes, brandId, availability, availableQty, backorderDate, giftWrapEligible.
6. Sale prices are calculated from discount attributes (onSale, clearance with $.97 rounding, outlet).
7. Delivery windows are generated as realistic date ranges 2-6 weeks from today.
8. The config version is `1.0` (stored in `CONFIG_VERSION` constant).

### Import

9. The "Import Config" button in the Control Panel triggers a hidden file input for JSON selection.
10. `importConfig()` validates the JSON structure: requires `meta` and `settings` objects.
11. Imported settings are merged with `DEFAULT_SETTINGS` — unknown keys are ignored, missing keys get default values.
12. Only keys that exist in `defaultSettings` are imported (prevents injection of arbitrary state).
13. The brand ID from `meta.brandId` is restored.
14. Cart items from `cart[]` are restored.
15. Availability overrides from `availability{}` are applied to matching items.
16. Invalid or malformed JSON returns `null` and the import is silently rejected.
17. On successful import, the app updates brand, settings, and cart to match the imported config.

### TSV Export

18. A secondary `exportConfigTSV()` function exports settings as a tab-separated values format for spreadsheet consumption.

---

## Setting Keys

No dedicated setting key. The export/import buttons are always available in the Control Panel's Debug Tools section.

---

## Copy Keys

No patinaCopy keys. The export/import system is a developer tool with hardcoded English labels.

---

## Screen IDs

No dedicated screen ID. The export/import buttons render within the Control Panel.

---

## Dark Mode Notes

Not applicable — the Control Panel has its own fixed styling independent of the active patina's dark mode.

---

## Mobile Notes

The export/import buttons are accessible in the Control Panel on all viewports. File picker dialogs are handled by the browser natively.

---

## Technical Notes

- `configSchema.js` exports: `createMetaJson()`, `createSettingsJson()`, `normalizeCartItem()`, `createCartJson()`, `createAvailabilityJson()`, `exportConfig()`, `importConfig()`.
- `exportConfig()` bundles all four layers, generates the filename, creates a Blob, and triggers a download via a temporary `<a>` element.
- `importConfig()` takes parsed JSON and `defaultSettings`, validates, and returns `{ brandId, settings, cartItems }` or `null`.
- Builder items (from `useCart`/`CartBuilder`) have `productSku`; scenario items (from `scenarios.js`) have `itemNum`. The normalizer detects which shape and converts accordingly.
- Clearance pricing uses $.97 rounding: `Math.round(basePrice * (1 - clearance/100)) - 0.03` — a real WSI business rule.
- The `PROTOTYPE_VERSION` constant in `configSchema.js` should match the current version in `App.jsx` (currently hardcoded, may drift).
- The ControlPanel wires `onExportConfig` and `onImportConfig` callbacks from App.jsx. The import handler uses a hidden `<input type="file" accept=".json">` triggered by the button click, reads the file with `FileReader`, parses JSON, and calls `onImportConfig(json)`.
