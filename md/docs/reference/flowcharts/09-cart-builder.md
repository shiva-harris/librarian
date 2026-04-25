# Cart Builder Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

9 diagrams covering the cart builder: Quick Start presets (Living Room, Furniture Only, Sale Event, Holiday Rush), custom mode item picking and cycling, brand switching mid-build, preset deselection, and closing without loading.

**Source:** `src/components/cart-builder/CartBuilder.jsx`, `src/data/roomPresets.js`

---

### 9.1 Quick Start -- Living Room Preset

```mermaid
flowchart LR
    A([Cart Builder: Choice Screen]) --> B[Click Quick Start]
    B --> C([Room Mode: Preset Grid])
    C --> D["Click Living Room preset"]
    D --> E["buildPresetCart(preset, brandId)"]
    E --> F[Items generated from pool]
    F --> G([CartPreview: items listed])
    G --> H[Click Load Cart]
    H --> I([Cart Page: Living Room items])
```

### 9.2 Quick Start -- Furniture Only Preset

```mermaid
flowchart LR
    A([Preset Grid]) --> B[Click Furniture Only]
    B --> C[All WG-eligible items generated]
    C --> D([CartPreview: furniture items])
    D --> E[Load Cart]
    E --> F([Cart: furniture items ready for Furniture Checkout])
```

### 9.3 Quick Start -- Sale Event Preset (with Settings Overrides)

```mermaid
flowchart LR
    A([Preset Grid]) --> B[Click Sale Event]
    B --> C{Preset has settingsOverride?}
    C -->|Yes| D["onSettingChange('saleMode', true)"]
    D --> E[Sale items generated]
    E --> F([CartPreview: sale-priced items])
    F --> G[Load Cart]
    G --> H([Cart: sale banners active])
```

### 9.4 Quick Start -- Holiday Rush Preset

```mermaid
flowchart LR
    A([Preset Grid]) --> B[Click Holiday Rush]
    B --> C{settingsOverride: holidayMode}
    C -->|Yes| D["onSettingChange('holidayMode', true)"]
    D --> E[Holiday items from HOLIDAY_ITEM_POOLS]
    E --> F([CartPreview: holiday items])
    F --> G[Load Cart]
    G --> H([Cart: holiday banners + delivery cutoffs])
```

### 9.5 Custom Mode -- Pick Item Type and Add

```mermaid
flowchart LR
    A([Cart Builder: Choice Screen]) --> B[Click Custom Cart]
    B --> C([Custom Mode])
    C --> D([ItemTypePicker: 40 tile grid])
    D --> E[Click item type tile]
    E --> F["getRandomProduct(brand, type)"]
    F --> G([AttributePanel: product preview + toggles])
    G --> H[Set qty, toggle attributes]
    H --> I[Click Add to Cart]
    I --> J[Item appended to builderItems]
    J --> K([CartPreview updates])
    K --> L[Repeat or Load Cart]
```

### 9.6 Custom Mode -- Cycle Product

```mermaid
flowchart LR
    A([AttributePanel: product shown]) --> B[Click Next Product]
    B --> C["handleCycleProduct()"]
    C --> D[New random product from same type]
    D --> E([AttributePanel: updated product])
```

### 9.7 Custom Mode -- Change Brand Mid-Build

```mermaid
flowchart LR
    A([Custom Mode: building items]) --> B[Change brand in Control Panel]
    B --> C[New brand applied]
    C --> D[Next getRandomProduct uses new brand catalog]
    D --> E([Items resolve from new brand])
```

### 9.8 Quick Start -- Deselect Preset

```mermaid
flowchart LR
    A([Preset Grid: preset already loaded]) --> B[Click same preset tile again]
    B --> C{Preset in loadedPresetIds?}
    C -->|Yes| D[Remove preset items from builderItems]
    D --> E([CartPreview: items removed])
```

### 9.9 Cart Builder -- Close Without Loading

```mermaid
flowchart LR
    A([Cart Builder: any mode]) --> B[Click X or press Escape]
    B --> C["onClose()"]
    C --> D([Cart Builder closes: no cart changes])
```
