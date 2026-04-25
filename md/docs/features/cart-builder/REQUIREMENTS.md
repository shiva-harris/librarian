# Cart Builder — Requirements

> Feature: Full-screen modal overlay for composing custom demo carts
> Source: `src/components/cart-builder/CartBuilder.jsx`, `CartPreview.jsx`, `AttributePanel.jsx`, `ItemTypePicker.jsx`
> Data: `src/data/roomPresets.js` (42 presets), `src/data/itemTypes.js` (40 item types)

---

## Description

The Cart Builder is the primary tool for populating the cart with realistic WSI products
for demo and presentation purposes. It replaces manual item construction with a visual
overlay that supports two modes: Quick Start (preset-based) and Custom (item-by-item).
Opened from the Control Panel "Build Cart" button or the empty-cart CTA on CartPage.

The builder is lazy-loaded (code-split) and only fetched when opened.

---

## Requirements

### General

1. The Cart Builder renders as a full-screen modal overlay at `z-[400]`, above the Control Panel and SiteChrome.
2. Pressing Escape or clicking the close button dismisses the modal.
3. The builder inherits the active brand's `uiColor` for buttons, borders, and accent elements.
4. All interactive elements use luminance-based text color (`getTextColor()`) to ensure readability on any brand color.
5. The builder adapts to dark mode when an isDark patina is active (dark card backgrounds, light text, adapted border colors).
6. The builder must be accessible on mobile viewports — a sticky bottom bar replaces the right-panel CartPreview, with a slide-up overlay for full preview.

### Choice Screen

7. On open, the builder shows a choice screen with two large buttons: "Quick Start" and "Custom Cart".
8. Hovering a choice button applies the active brand color as the background.
9. Selecting "Quick Start" navigates to Room Mode (`mode='room'`).
10. Selecting "Custom Cart" navigates to Custom Mode (`mode='custom'`).

### Room Mode (Quick Start)

11. The left panel displays a grid of preset cards organized into 4 sections: Quick Builds, Rooms, Unique Rooms, and Events.
12. Presets are multi-selectable: clicking a preset adds its items; clicking again removes them (toggle behavior).
13. Selected presets show a checkmark badge.
14. The right panel shows a live CartPreview of accumulated items with running totals.
15. Presets that are irrelevant to the active brand are hidden (not disabled), controlled by the `brands[]` field on each preset.
16. Each preset card shows an emoji/icon, label, description, and item count text.
17. Item count text adapts to preset type: ranges for dynamic presets (`3-8 items`), exact counts for fixed presets.
18. Presets with `settingsOverride` (e.g., Sale Event, Holiday Event) apply those settings when loaded via `onSettingChange`.
19. The Holiday Event preset dynamically themes itself based on the next upcoming US retail holiday (computed from `getNextHoliday()`).
20. Presets with `preferCollection` attempt to match subsequent products from the same product collection line.
21. Presets with `maxTotal` trim items from the end to keep the displayed total under the cap.
22. Presets with `pickRange` or `pickCount` randomly sample items from their pool.
23. The "Gift Registry" preset stamps registry metadata (registrant name) on all built items.
24. Loading a cart fires `onLoadCart` which passes items to `cart.loadCart()` in App.jsx and navigates to CartPage.

### Custom Mode

25. The left panel shows an optional collapsible "Seed from Preset" section, then a two-step builder.
26. Step 1: ItemTypePicker displays a grid of 40 item type tiles organized by category (Furniture, Decor, Kitchen, Bed & Bath, Personalized, Special).
27. Step 2: AttributePanel lets the user configure the selected item's product, quantity (1-10), and attributes (sale, gift wrap, monogram, delivery type, etc.).
28. The attribute panel starts collapsed for speed; the user can expand to fine-tune.
29. After adding an item, the left panel scrolls back to the item grid for the next pick.
30. The right panel (CartPreview) shows all accumulated items with per-item details and a running subtotal.
31. Items can be removed individually from CartPreview.
32. Product selection uses the active brand's catalog — items are resolved via `getRandomProduct()` from `data/products/index.js`.

### Cart Preview

33. CartPreview displays each item with name, SKU, price, quantity, delivery type, and attribute badges.
34. A "Load Cart" CTA button at the bottom sends all items to the cart and closes the builder.
35. Totals include subtotal, estimated tax, and grand total.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| N/A | — | — | The Cart Builder has no dedicated setting key. It is opened via `window.__PATINA.openCartBuilder()` or the Control Panel button. |

The builder respects these ambient settings:
- `saleMode` — toggled by Sale Event preset's `settingsOverride`
- `holidayMode` — toggled by Holiday Event preset's `settingsOverride`
- `stylingMode` — dark mode and font inheritance from active patina

---

## Copy Keys

No patinaCopy keys. The Cart Builder is a developer/presenter tool, not a customer-facing surface. All copy is hardcoded in English.

---

## Screen IDs

| ID | Description |
|----|-------------|
| `MODAL-CART-BUILDER` | The Cart Builder modal overlay |

---

## Dark Mode Notes

- Card backgrounds switch to `#242120`, header to `#1a1714`, borders to `#3a3530`.
- Primary text uses `#f5f0eb`, secondary `#d4ccc4`, muted `#b8a99a`.
- Brand color accents remain unchanged (luminance-based text color handles readability).

---

## Mobile Notes

- On narrow viewports, the right-panel CartPreview is replaced by a sticky bottom bar showing item count and total.
- Tapping "View Cart" on the bottom bar opens a slide-up overlay with the full CartPreview.
- Preset cards and item type tiles reflow to fewer columns on narrow screens.

---

## Technical Notes

- Module-scoped `nextBuilderId` counter ensures unique item IDs across builder open/close cycles within a session.
- `buildPresetCart(preset, brandId)` in `roomPresets.js` resolves each item spec against the active brand's product catalog. Items are silently skipped if the brand has no products for that category.
- 42 presets span 4 sections with various generation strategies: fixed items, random sampling (`pickRange`/`pickCount`), dynamic generation (`isQuickCart`), holiday-themed (`isHolidayEvent`), and collection-matching (`preferCollection`).
- 40 item types define inherent category properties: delivery eligibility, gift wrap eligibility, monogram eligibility, BOPIS eligibility, warranty eligibility, price ranges, and special flags.
