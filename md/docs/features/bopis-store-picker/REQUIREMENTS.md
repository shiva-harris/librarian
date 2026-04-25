# BOPIS Store Picker — Requirements

> Feature: bopis-store-picker | Source: PATINA-034 | Status: Done (v0.9.30+)

## Description

Right-sliding flyout that lets customers switch eligible items to in-store pickup. Triggered
by "Switch to In-Store Pickup" on ship-to-home items or "Change Store" on existing BOPIS items.
Shows nearby stores for the active brand with ZIP code search, mile-radius filtering, and
pickup availability indicators. Only brands with physical retail locations surface this option.

This is a presentation-layer simulation. Store inventory is not modeled — stores are listed
with static `pickupAvailable` flags rather than real-time stock checks.

---

## Requirements

### Store Data and Brand Support

1. Store data lives in `src/data/stores.js`, keyed by `brandId`. Each store record includes:
   `id`, `name`, `location`, `address`, `city`, `state`, `zip`, `phone`, `pickupAvailable`.
2. Brands with physical stores: PB (8), WS (9), WE (8), PBK (4), PBT (1), RJ (1).
3. Online-only brands (MG, GR, DM) return empty arrays — the BOPIS option never renders.
4. `getStoresForBrand(brandId)` returns the store array for a brand.
5. The flyout only appears for brands where `getStoresForBrand()` returns a non-empty array
   AND the brand's `features.bopis` flag is `true`.

### ZIP Code Search

6. Default ZIP is `94102` (San Francisco).
7. ZIP input accepts exactly 5 digits — non-numeric characters are stripped on input.
8. Search executes on Enter key or Search button click.
9. `calculateDistance(storeZip, searchZip)` produces plausible mile values using a
   heuristic based on ZIP numeric difference (not geographically accurate, but gives
   reasonable relative ordering for Bay Area ZIPs in the 94xxx-95xxx range).
10. Results are sorted by `sortStoresByDistance()`: pickup-available stores first, then
    by ascending distance.

### Mile-Radius Filtering

11. Four filter options: 10, 25, 50, 100 miles.
12. Default radius: 25 miles.
13. `filterByRadius(stores, maxMiles)` removes stores beyond the selected radius.
14. Changing the radius filter updates results immediately (no re-search needed).

### Store List Display

15. Each store card shows: store name, shopping center / location name, distance in miles.
16. Pickup-available stores show "Pickup: Today" with a "Free Store Pickup" CTA button.
17. Unavailable stores show "Store pickup not available." (italic, no CTA).
18. A "Current Brand" badge appears next to each store name.
19. Empty state: Store icon + "No stores found within {N} miles" + "Try increasing the
    search radius" hint.

### Store Selection

20. Clicking "Free Store Pickup" calls `onSelectStore(itemId, store)`.
21. The parent component (CartPage) handles the delivery method switch on the cart item.

### Flyout Shell

22. Flyout slides in from the right with `flyout-slide-in` CSS animation.
23. Width: `desktopWidth` vw on desktop (default 28%), 100vw on mobile.
24. Full-viewport height, pinned to the right edge.
25. Backdrop overlay (black/50 opacity) — click to close.
26. Escape key closes the flyout.
27. Close button (X) in the header.

### Product Context

28. The item being switched is displayed at the top of the flyout: product thumbnail
    (via `ProductImage`) and item name.

### Disclaimer

29. When stores are visible, a disclaimer appears at the bottom: availability cannot be
    guaranteed, prices and promotions may vary in stores.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode adaptation for flyout surfaces |
| `desktopWidth` | number | `28` | Flyout width as % of viewport on desktop |

## Copy Keys

| Key | Section | Default |
|-----|---------|---------|
| `modal.store.heading` | modal | "Find & Select a Store" |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |

---

## Dark Mode Notes

- Flyout container uses `DS?.modal?.flyoutContainer` token; falls back to white background.
- Header and body text switch to light colors via `isDark` conditional (`text-gray-100`).
- Border colors switch from `border-gray-200` to `border-gray-700`.
- CTA button uses `adaptedCtaColor` (dark brand color adaptation from DS).
- Store dividers use `divide-gray-700` in dark mode.

## Mobile Notes

- Flyout goes full-width (100vw) on mobile via `useMobileLayout()` hook.
- Product info section, search bar, and store list all stack naturally in the
  single-column flyout layout.
- Touch targets on CTA buttons are sized for mobile (minimum 44px tap area).

## Technical Notes

- **Component:** `src/components/cart-page/StorePickerFlyout.jsx` (lazy-loaded)
- **Data:** `src/data/stores.js` — `getStoresForBrand()`, `sortStoresByDistance()`, `filterByRadius()`
- **Distance calc:** Heuristic based on ZIP numeric difference, tuned for Bay Area
- **Patina copy:** Uses `getPatinaCopy(DS, 'modal.store.heading')` and `getToneStyle(DS)` for font/casing
- **Patina CTA:** Uses `getPatinaCtaColor(DS)` for button color in Atelier modes
