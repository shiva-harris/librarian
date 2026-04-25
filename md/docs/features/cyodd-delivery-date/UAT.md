# CYODD Delivery Date Picker — UAT Test Cases

> Feature: cyodd-delivery-date | Source: PATINA-083 | Status: Done

---

## Prerequisites

- Set brand to Williams Sonoma (only brand with perishable food items).
- Load a cart with perishable items (use Cart Builder, select "Perishable Food" item type,
  or use a Quick Start preset that includes WS perishables).
- Navigate to checkout.
- Ensure `cyoddDisplay` is set to `'on'` in the Control Panel.

---

## Test Cases

### TC-001: Calendar Renders for Perishable Items

1. Load a cart with at least one WS perishable food item.
2. Navigate to checkout.
3. **Expected:** An inline calendar appears within the perishable delivery group. Header
   shows Snowflake icon + "Schedule Delivery" title. Route label visible (e.g.,
   "Route: Mon, Wed, Fri").

### TC-002: Route-Filtered Available Dates — MWF

1. Set shipping ZIP to `94110` (San Francisco, MWF route).
2. Open the CYODD calendar.
3. **Expected:** Only Mondays, Wednesdays, and Fridays are selectable (sky-blue text).
   All other days are disabled (gray text, not clickable).

### TC-003: Route-Filtered Available Dates — TTS

1. Set shipping ZIP to `94001` (Peninsula, TTS route).
2. **Expected:** Only Tuesdays, Thursdays, and Saturdays are selectable.

### TC-004: Route-Filtered Available Dates — Daily

1. Set shipping ZIP to `10001` (NYC Manhattan, daily route).
2. **Expected:** Monday through Saturday are all selectable. Only Sundays are disabled.

### TC-005: Minimum Lead Time — 2 Days

1. Open the calendar on any route.
2. **Expected:** Today and tomorrow are disabled regardless of route schedule. The
   earliest selectable date is at least 2 days from today.

### TC-006: Past Dates Disabled

1. Navigate to the current month.
2. **Expected:** All dates before today are disabled with `text-gray-200` styling.
   They are not clickable.

### TC-007: Future Date Boundary — 2 Months

1. Navigate forward through months.
2. **Expected:** Cannot navigate beyond 2 months from today. The forward arrow becomes
   disabled. Dates beyond the 2-month window are not selectable.

### TC-008: Select a Delivery Date

1. Click on an available (sky-blue) date.
2. **Expected:** The date cell gets a sky-blue background (`#0284c7`) with white text.
   Confirmation text appears below: "Delivery scheduled for {Day}, {Month} {Date}"
   (e.g., "Delivery scheduled for Wed, Apr 2").

### TC-009: Change Selected Date

1. Select one available date.
2. Click a different available date.
3. **Expected:** The first date loses its highlight. The new date gets the sky-blue
   background. Confirmation text updates to the new date.

### TC-010: Today Indicator

1. View the current month.
2. **Expected:** Today's date has a subtle ring indicator (`border-sky-300`) when not
   selected. If today is selected, the ring is replaced by the full sky-blue background.

### TC-011: Month Navigation — Forward

1. Click the right chevron arrow.
2. **Expected:** Calendar advances to the next month. Available dates update for the
   new month. Selected date (if in a different month) retains its selection state.

### TC-012: Month Navigation — Backward

1. Navigate forward one month, then click the left chevron.
2. **Expected:** Calendar returns to the current month. Cannot go before the current month.

### TC-013: Month Navigation — Boundaries

1. Navigate to the current month.
2. **Expected:** Left chevron is disabled (cannot go before current month).
3. Navigate to today + 2 months.
4. **Expected:** Right chevron is disabled (cannot go beyond the window).

### TC-014: Unknown ZIP Fallback

1. Set shipping ZIP to `00000` or any ZIP not in the route map.
2. **Expected:** Calendar defaults to MWF route (Mon, Wed, Fri). Route label shows
   "Route: Mon, Wed, Fri."

### TC-015: CYODD Display Setting — Off

1. Set `cyoddDisplay` to `'off'` in the Control Panel.
2. Navigate to checkout with perishable items.
3. **Expected:** No CYODD calendar renders. Perishable delivery group shows standard
   delivery window text without the calendar picker.

### TC-016: CYODD Display Setting — On

1. Set `cyoddDisplay` to `'on'`.
2. **Expected:** CYODD calendar renders inline within the perishable delivery group.

### TC-017: Per-Item Calendar

1. Load a cart with 2+ perishable items.
2. Open the calendar for the first perishable item.
3. **Expected:** Only one calendar is open at a time (tracked by `openCYODDPicker` state).
   Each perishable item has its own "Schedule Delivery" trigger.

### TC-018: Non-WS Brand — No CYODD

1. Switch brand to Pottery Barn or any non-WS brand.
2. Load a cart (perishable items are WS-only).
3. **Expected:** No perishable items appear in the cart. CYODD calendar is unreachable.

### TC-019: Hint Text

1. View the calendar container.
2. **Expected:** Below the calendar, hint text reads: "Perishable items require scheduled
   delivery on designated route days."

### TC-020: Empty Cells — Month Start Padding

1. View a month that starts on a Wednesday (or any day after Sunday).
2. **Expected:** Empty cells fill the Sunday-Tuesday positions in the first row. No
   visual artifacts or misaligned cells.

### TC-021: Mobile Viewport

1. Enable Device Preview (mobile, 375px).
2. View the CYODD calendar in checkout.
3. **Expected:** Calendar fits within the 375px viewport. Day cells are touch-friendly
   (minimum 44px). No horizontal overflow. Month navigation arrows are tappable.

### TC-022: Dark Mode — Calendar Contrast

1. Enable dark mode in Patina mode.
2. View the CYODD calendar.
3. **Expected:** Calendar container adapts to page background. Sky-blue accent colors
   remain visible. Selected date contrast is sufficient. Disabled dates are distinguishable
   from enabled dates.

### TC-023: Route Label Accuracy

1. Test with ZIP `94110` (SF, MWF), `94001` (Peninsula, TTS), `95001` (San Jose, MT).
2. **Expected:** Route label in the calendar header matches the expected schedule for
   each ZIP prefix. Available dates in the grid match the labeled route days.

### TC-024: Date Format

1. Select any available date.
2. **Expected:** Confirmation text formats the date as "Day, Mon Date" (e.g.,
   "Wed, Apr 2") via `formatDeliveryDate()`. No year shown.
