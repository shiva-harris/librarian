# UAT Script: Promotional Modes (Sale Mode + Holiday Mode)


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Configurable Sale Mode & Holiday Mode banners
**Initial Pilot Brand:** TBD (single brand rollout, then expansion to remaining brands)

---

## In This Release

### Release Notes

- **Sale Mode** now has configurable content: sale percentage (slider, 5-75%), event name (text input), optional promo code display, and auto-generated or custom description text.
- **Holiday Mode** now has configurable content: holiday name (text input) and order-by deadline date (text input).
- Both modes display banners on cart and checkout pages with time-sensitive offer or deadline messaging.
- Sub-settings for each mode are only visible when the parent mode toggle is enabled (conditional visibility).
- Sale banner adapts to both styling modes (Today, Patina) and dark mode.
- Holiday banner follows the same styling and dark mode rules.
- Cart Builder Quick Start presets ("Sale Event", "Holiday Rush") set realistic demo values for the new configurable settings.
- Sale and Holiday modes can be active simultaneously.

---

## User Scenarios: Sale Mode — Configurable Percentage

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Default sale percentage (40%)** | 1. Enable `saleMode` in the Control Panel. <br> 2. Verify the sale banner displays: "Up to 40% Off — Premiere Event" (default values). <br> 3. Verify the banner appears on the cart page. | |
| **Adjust sale percentage via slider** | 1. Enable `saleMode`. <br> 2. Locate the `salePercent` slider in the Control Panel sub-settings. <br> 3. Slide to 20%. <br> 4. Verify the banner updates in real-time to: "Up to 20% Off — Premiere Event". <br> 5. Slide to 75% (maximum). <br> 6. Verify the banner updates to: "Up to 75% Off — Premiere Event". <br> 7. Slide to 5% (minimum). <br> 8. Verify the banner updates to: "Up to 5% Off — Premiere Event". | |
| **Slider increments** | 1. Interact with the `salePercent` slider. <br> 2. Verify it increments in steps of 5 (5, 10, 15, 20, ..., 70, 75). <br> 3. Verify intermediate values (e.g., 12%) are not selectable. | |

---

## User Scenarios: Sale Mode — Event Name

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Default event name** | 1. Enable `saleMode`. <br> 2. Verify the default event name is "Premiere Event". <br> 3. Verify the banner reads "Up to 40% Off — Premiere Event". | |
| **Custom event name** | 1. Enable `saleMode`. <br> 2. Change the `saleEventName` text input to "Presidents Day Sale". <br> 3. Verify the banner updates to: "Up to 40% Off — Presidents Day Sale". | |
| **Various event names** | 1. Test with several event names: "Flash Sale", "Spring Refresh", "Memorial Day Weekend", "Warehouse Clearance". <br> 2. Verify each name renders correctly in the banner headline without truncation or overflow. | |

---

## User Scenarios: Sale Mode — Promo Code Display

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **No promo code (default)** | 1. Enable `saleMode`. <br> 2. Verify the `salePromoCode` field is empty by default. <br> 3. Verify the banner does NOT show a promo code line. | |
| **Promo code displayed** | 1. Enable `saleMode`. <br> 2. Enter "SPRING25" in the `salePromoCode` field. <br> 3. Verify the banner shows an additional line: "Use code SPRING25 at checkout" (or similar). | |
| **Promo code auto-applies** | 1. Set `salePromoCode` to a code that exists in the PROMO_CODES dictionary. <br> 2. Navigate to the cart or checkout promo code field. <br> 3. Enter the same code. <br> 4. Verify it is recognized and applies the expected discount. | |
| **Clear promo code** | 1. Enter a promo code, verify it displays in the banner. <br> 2. Clear the `salePromoCode` field (empty string). <br> 3. Verify the promo code line disappears from the banner. | |

---

## User Scenarios: Sale Mode — Description

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Auto-generated description (default)** | 1. Enable `saleMode` with `saleDescription` empty. <br> 2. Switch to Pottery Barn brand. <br> 3. Verify the description auto-generates with PB categories: "Save on select regular-priced furniture, bedding, and decor." (or similar brand-specific text). <br> 4. Switch to Williams Sonoma. <br> 5. Verify the description changes to WS categories (e.g., "kitchen and entertaining"). <br> 6. Switch to West Elm. <br> 7. Verify WE-specific categories (e.g., "modern furniture and home decor"). | |
| **Custom description** | 1. Enable `saleMode`. <br> 2. Enter a custom `saleDescription`: "Extra savings on bedroom and living room collections." <br> 3. Verify the banner displays the custom description instead of the auto-generated one. <br> 4. Verify the custom description persists across brand switches (does not auto-generate when a custom value is set). | |

---

## User Scenarios: Holiday Mode — Configurable Content

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Default holiday settings** | 1. Enable `holidayMode`. <br> 2. Verify the default holiday name is "Christmas" and deadline is "Dec. 20". <br> 3. Verify the delivery group headers show deadline copy: "Order by Dec. 20 for delivery by Christmas" (or similar). | |
| **Custom holiday name** | 1. Enable `holidayMode`. <br> 2. Change `holidayName` to "Valentine's Day". <br> 3. Verify the banner/deadline copy updates to reference "Valentine's Day". | |
| **Custom deadline date** | 1. Enable `holidayMode`. <br> 2. Change `holidayDeadline` to "Feb. 10". <br> 3. Verify the deadline copy updates: "Order by Feb. 10 for delivery by Valentine's Day". | |
| **Various holidays** | 1. Test with several holidays: "Mother's Day" / "May 8", "Father's Day" / "June 12", "Thanksgiving" / "Nov. 20", "New Year's" / "Dec. 28". <br> 2. Verify each combination renders correctly without text overflow or awkward wrapping. | |

---

## User Scenarios: Conditional Sub-Settings Visibility

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Sale sub-settings hidden when off** | 1. Ensure `saleMode` is OFF in the Control Panel. <br> 2. Verify the sale sub-settings (`salePercent`, `saleEventName`, `salePromoCode`, `saleDescription`) are NOT visible in the Control Panel. | |
| **Sale sub-settings visible when on** | 1. Enable `saleMode`. <br> 2. Verify the sale sub-settings appear below the Sale Mode toggle. <br> 3. Verify all four settings are accessible: slider for percent, text input for event name, text input for promo code, text input for description. | |
| **Holiday sub-settings hidden when off** | 1. Ensure `holidayMode` is OFF. <br> 2. Verify `holidayName` and `holidayDeadline` settings are NOT visible. | |
| **Holiday sub-settings visible when on** | 1. Enable `holidayMode`. <br> 2. Verify `holidayName` and `holidayDeadline` inputs appear below the Holiday Mode toggle. | |

---

## User Scenarios: Both Modes Active Simultaneously

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Sale + Holiday together** | 1. Enable both `saleMode` and `holidayMode`. <br> 2. Navigate to the cart page. <br> 3. Verify the sale banner appears (above items or in its standard position). <br> 4. Verify the holiday deadline appears in the delivery group headers. <br> 5. Verify both banners coexist without visual conflict or overlap. | |
| **Sale + Holiday on checkout** | 1. Enable both modes. <br> 2. Navigate to checkout. <br> 3. Verify both promotional elements render correctly on the checkout page. | |
| **Sale + Holiday on furniture checkout** | 1. Enable both modes, set Patina styling, load White Glove items. <br> 2. Navigate to furniture checkout. <br> 3. Verify both modes render correctly within the furniture checkout layout. | |

---

## User Scenarios: Styling Modes

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Today — Sale banner** | 1. Set styling mode to "Today". <br> 2. Enable `saleMode`. <br> 3. Verify the banner renders with flat, minimal styling: no rounded corners, no shadows, no decorative elements. <br> 4. Verify the banner is visible on the cart page (not hidden in Today). | |
| **Patina — Sale banner** | 1. Set styling mode to "Patina". <br> 2. Enable `saleMode`. <br> 3. Verify the banner renders with Patina conventions: warm tones, sharp edges (no rounded corners), brand-tinted, elegant appearance. <br> 4. Verify amber accents on the percentage icon. | |
| **Dark mode — Sale banner (Patina only)** | 1. Set styling mode to "Patina" and enable dark mode. <br> 2. Enable `saleMode`. <br> 3. Verify the sale banner renders with dark warm background. <br> 4. Verify all text passes WCAG AA contrast (4.5:1 minimum). <br> 5. Verify amber accents remain visible against the dark surface. | |
| **Dark mode — Holiday banner (Patina only)** | 1. Set styling mode to "Patina" and enable dark mode. <br> 2. Enable `holidayMode`. <br> 3. Verify the holiday deadline copy is legible against dark delivery group headers. <br> 4. Verify WCAG AA contrast compliance. | |

---

## User Scenarios: Cart Builder Preset Overrides

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Sale Event preset** | 1. Open the Cart Builder. <br> 2. Select the "Sale Event" Quick Start preset. <br> 3. Verify `saleMode` is enabled automatically. <br> 4. Verify `salePercent`, `saleEventName`, and `salePromoCode` are set to realistic demo values (not defaults). <br> 5. Verify the sale banner reflects the preset values. | |
| **Holiday Rush preset** | 1. Open the Cart Builder. <br> 2. Select the "Holiday Rush" Quick Start preset. <br> 3. Verify `holidayMode` is enabled automatically. <br> 4. Verify `holidayName` and `holidayDeadline` are set to realistic demo values. <br> 5. Verify the holiday deadline copy reflects the preset values. | |
| **Preset values can be overridden** | 1. Load a Quick Start preset that sets sale/holiday values. <br> 2. Open the Control Panel. <br> 3. Modify the preset values (e.g., change `salePercent` from the preset value to a different number). <br> 4. Verify the banner updates to reflect the manual override. <br> 5. Verify the preset values are not "locked" — they serve as starting points that can be freely edited. | |

---

## User Scenarios: Banner Rendering

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Banner on cart page** | 1. Enable `saleMode`. <br> 2. Navigate to the cart page. <br> 3. Verify the sale banner is visible in its expected position. <br> 4. Verify the banner content matches the configured settings (percentage, event name, promo code, description). | |
| **Banner on standard checkout** | 1. Enable `saleMode`. <br> 2. Navigate to standard checkout. <br> 3. Verify the sale banner renders on the checkout page. | |
| **Banner on furniture checkout** | 1. Enable `saleMode`, set Patina mode, load White Glove items. <br> 2. Navigate to furniture checkout. <br> 3. Verify the sale banner renders within the furniture checkout layout. | |
| **Banner updates in real-time** | 1. Have the cart page visible. <br> 2. Open the Control Panel and change `salePercent` from 40 to 25. <br> 3. Verify the banner updates immediately without requiring a page refresh. <br> 4. Change `saleEventName` to a new value. <br> 5. Verify the headline updates in real-time. | |
| **Long event name handling** | 1. Enter a very long event name (e.g., "End of Season Warehouse Clearance Extravaganza Sale"). <br> 2. Verify the banner handles long text gracefully: wrapping, truncation, or layout adaptation without breaking. | |
