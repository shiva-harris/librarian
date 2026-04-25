# BOPIS Store Picker — UAT Test Cases

> Feature: bopis-store-picker | Source: PATINA-034 | Status: Done

---

## Prerequisites

- Load a cart with BOPIS-eligible items (use Cart Builder Quick Start preset "Living Room"
  or any preset with parcel items for a brand that has stores).
- Set brand to one with physical stores: PB, WS, WE, PBK, PBT, or RJ.
- Navigate to the cart page.

---

## Test Cases

### TC-001: Flyout Opens from Cart Item

1. On a ship-to-home item, click "Switch to In-Store Pickup."
2. **Expected:** Store picker flyout slides in from the right. Product image and name
   are displayed at the top. Default ZIP (94102) is populated. Stores are listed with
   distances and pickup status.

### TC-002: ZIP Code Search — Valid Input

1. Clear the ZIP field and type `94304` (Palo Alto).
2. Click the Search button (or press Enter).
3. **Expected:** Store list updates with new distances calculated from 94304. Stores
   nearest to Palo Alto appear first (Stanford Shopping Center stores should be closest).

### TC-003: ZIP Code Search — Invalid Input

1. Type `ABC` or `123` (fewer than 5 digits) in the ZIP field.
2. Click Search.
3. **Expected:** Nothing happens — the 5-digit validation prevents the search from
   executing. Previous results remain displayed.

### TC-004: ZIP Code Input Sanitization

1. Type `9a4b3c0d4e` into the ZIP field.
2. **Expected:** Non-numeric characters are stripped on input. The field shows `94304`.

### TC-005: Mile-Radius Filter — 10 Miles

1. Search with ZIP `94102`.
2. Change the Miles dropdown to 10.
3. **Expected:** Only stores within 10 miles appear. Distant stores (Roseville,
   Sacramento) are filtered out.

### TC-006: Mile-Radius Filter — 100 Miles

1. Change the Miles dropdown to 100.
2. **Expected:** All stores for the brand appear, including distant locations.

### TC-007: Empty State — No Stores in Radius

1. Set Miles to 10.
2. Search with a ZIP far from any stores (e.g., `10001` for NYC on a CA-only brand).
3. **Expected:** Empty state with Store icon, "No stores found within 10 miles" heading,
   and "Try increasing the search radius" subtext.

### TC-008: Pickup Available vs Unavailable

1. Search with default ZIP on Pottery Barn.
2. **Expected:** Available stores show "Pickup: Today" with a "Free Store Pickup" button.
   Stores with `pickupAvailable: false` (e.g., PB Valley Fair, PB Emeryville) show
   "Store pickup not available." in italic with no button.

### TC-009: Store Sort Order

1. Search with default ZIP.
2. **Expected:** Pickup-available stores appear above unavailable stores. Within each
   group, stores are sorted by ascending distance.

### TC-010: Select a Store

1. Click "Free Store Pickup" on any available store.
2. **Expected:** Flyout closes. The cart item's delivery method switches to BOPIS with
   the selected store name displayed.

### TC-011: Close via Backdrop

1. Open the store picker flyout.
2. Click the dark backdrop area outside the flyout panel.
3. **Expected:** Flyout closes. No store selection is made.

### TC-012: Close via Escape Key

1. Open the store picker flyout.
2. Press the Escape key.
3. **Expected:** Flyout closes.

### TC-013: Close via X Button

1. Open the store picker flyout.
2. Click the X button in the flyout header.
3. **Expected:** Flyout closes.

### TC-014: Online-Only Brand — No BOPIS Option

1. Switch brand to Mark and Graham (MG) or Green Row (GR).
2. Load a cart with items.
3. **Expected:** No "Switch to In-Store Pickup" link appears on any cart item. The
   store picker is unreachable for online-only brands.

### TC-015: Mobile Viewport

1. Enable Device Preview (mobile, 375px).
2. Open the store picker flyout.
3. **Expected:** Flyout takes full viewport width (100vw). All content is readable
   and scrollable. No horizontal overflow.

### TC-016: Dark Mode

1. Enable dark mode (Ctrl+Shift+M) in Patina mode.
2. Open the store picker flyout.
3. **Expected:** Flyout background adapts to dark surface. Text is light-colored and
   readable. Borders use dark-mode gray tones. CTA button uses adapted brand color.

### TC-017: Atelier Patina — Copy and Tone

1. Set styling mode to an Atelier patina (e.g., Neon, Meadow, Wasteland).
2. Open the store picker flyout.
3. **Expected:** Flyout heading uses patina-specific copy from `getPatinaCopy()`.
   Font family and text casing match the patina's tone style. CTA button color
   uses patina's adapted CTA color.

### TC-018: Disclaimer Text

1. Open the store picker with stores visible.
2. Scroll to the bottom of the store list.
3. **Expected:** Disclaimer text appears: "Prices and promotions may vary in stores..."

### TC-019: Brand Switch — Store List Updates

1. Open the store picker on PB brand.
2. Note the stores listed.
3. Close the flyout, switch brand to WS, open the store picker again.
4. **Expected:** Store list shows WS store locations, not PB locations.

### TC-020: Screen ID Badge

1. Enable Screen IDs in the control panel.
2. Open the store picker flyout.
3. **Expected:** `FLYOUT-STORE-PICKER` badge is visible on the flyout.
