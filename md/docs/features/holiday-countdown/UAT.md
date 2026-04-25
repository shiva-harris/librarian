# Holiday Shipping Countdown Banner — UAT Test Plan

> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.0

Live countdown timer with holiday-aware colors, seasonal icons, and patina-integrated
copy. Replaces the static holiday banner with a premium urgency component.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Component:** `HolidayCountdownBanner.jsx`
**Data:** `roomPresets.js` (`US_HOLIDAYS`, `getNextHoliday()`, `PATINA_HOLIDAY_MAP`)
**Settings:** `holidayMode` (bool), `holidayName` (text), `holidayDeadline` (text), `holidayOverride` (dropdown), `holidayCountdownStyle` (`countdown` | `classic`)

---

## Prerequisites

All tests assume:
- `holidayMode` is **enabled** in Control Panel
- `holidayCountdownStyle` is `countdown` (default)
- Cart has items (use any Quick Start preset)
- Brand: Pottery Barn (unless noted)

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('holidayMode', true)
window.__PATINA.setSetting('holidayCountdownStyle', 'countdown')
window.__PATINA.goTo('cart')
```

---

## 1. Banner Visibility

### TC-1.1: Banner appears when Holiday Mode enabled
1. Enable `holidayMode`
2. Navigate to cart page

**Expected:** Holiday Countdown Banner visible above delivery groups. Shows holiday name, live countdown timer, body copy, and CTA button.

### TC-1.2: Banner hidden when Holiday Mode disabled
1. Disable `holidayMode`
2. Navigate to cart page

**Expected:** No holiday banner anywhere on the page.

### TC-1.3: Classic style shows old banner
1. Enable `holidayMode`
2. Set `holidayCountdownStyle` to `classic`

**Expected:** Original stone-colored static banner renders instead of the countdown banner.

### TC-1.4: Banner excluded for Rejuvenation brand
1. Enable `holidayMode`
2. Switch brand to Rejuvenation

**Expected:** No holiday banner — Rejuvenation doesn't carry holiday merchandise.

---

## 2. Holiday Detection

### TC-2.1: Auto-detect next holiday
1. Enable `holidayMode` with no override
2. Check the banner's holiday name

**Expected:** Banner shows the next upcoming US holiday from the 11-holiday calendar (New Year's, Valentine's Day, Easter, Mother's Day, Memorial Day, Father's Day, 4th of July, Labor Day, Halloween, Thanksgiving, Christmas).

### TC-2.2: Holiday override from Control Panel
1. Set `holidayOverride` to `halloween`
2. Verify banner

**Expected:** Banner shows "Halloween Shipping Countdown" with the Halloween palette (orange/purple), Ghost icon, and "Shop Spooky Season" CTA — regardless of the actual next holiday.

### TC-2.3: Patina-linked holiday detection
1. Set styling mode to `eggHunt` (no explicit override)
2. Verify banner

**Expected:** Banner auto-detects Easter via `PATINA_HOLIDAY_MAP` (eggHunt → easter). Shows Easter palette and copy.

### TC-2.4: Custom holiday name
1. Set `holidayName` to "Valentine's Day"
2. Verify banner title

**Expected:** Banner title shows "Valentine's Day Shipping Countdown" (custom name overrides auto-detected name).

---

## 3. Live Countdown Timer

### TC-3.1: Timer ticks in real time
1. Enable `holidayMode`
2. Watch the timer for 5 seconds

**Expected:** Seconds digit counts down every second. Timer format: `Xd : XXh : XXm : XXs`.

### TC-3.2: Timer uses correct deadline
1. Set `holidayDeadline` to a date 2 days in the future

**Expected:** Timer shows ~2d remaining. Deadline is 9:00 PM ET on the specified date.

### TC-3.3: Auto-computed deadline (no custom)
1. Clear `holidayDeadline` (leave blank)

**Expected:** Deadline auto-computes as 5 days before the holiday date, at 9:00 PM ET.

### TC-3.4: Less than 24 hours — days hidden
1. Set `holidayDeadline` to today's date

**Expected:** Timer shows only `XXh : XXm : XXs` (no days segment).

### TC-3.5: Less than 1 hour — urgent state
1. Set `holidayDeadline` to a time < 1 hour from now

**Expected:** Timer shows only `XXm : XXs`. Visual urgency styling (color shift or pulse).

### TC-3.6: Deadline passed
1. Set `holidayDeadline` to a past date

**Expected:** Banner shows "Deadline Passed" message with muted styling. No timer. No CTA.

### TC-3.7: Monospace timer prevents layout shift
1. Watch the timer as digits change (e.g., 10 → 09)

**Expected:** No horizontal layout shift — timer segments use `tabular-nums` or monospace font for stable digit widths.

---

## 4. Holiday Color Palettes

### TC-4.1: Each holiday has a unique palette
Test each holiday via `holidayOverride` and verify the banner colors match:

| Holiday | Override ID | Light Accent | Icon |
|---------|------------|-------------|------|
| New Year's | `newYear` | Gold/champagne | PartyPopper |
| Valentine's Day | `valentines` | Rose/blush | Heart |
| Easter | `easter` | Warm coral | HatchingChick |
| Mother's Day | `mothersDay` | Pink/coral | Flower2 |
| Memorial Day | `memorialDay` | Navy/red | Flag |
| Father's Day | `fathersDay` | Steel blue | Hammer |
| 4th of July | `july4th` | Red/blue | Sparkles |
| Labor Day | `laborDay` | Warm amber | Hammer |
| Halloween | `halloween` | Orange/purple | Ghost |
| Thanksgiving | `thanksgiving` | Burnt orange | Wheat |
| Christmas | `christmas` | Deep red | TreePine |

### TC-4.2: WCAG contrast in light mode
1. For each holiday palette, verify text is readable against the banner background

**Expected:** All text passes 5:1 contrast minimum against the banner `bg` color.

### TC-4.3: Dark mode palettes
1. Enable dark mode (Ctrl+Shift+M)
2. Cycle through holiday overrides

**Expected:** Each holiday has a distinct dark palette — darker background, lighter accent colors, warm text. Not just "same palette but darker."

---

## 5. Holiday-Specific CTA

### TC-5.1: CTA text matches holiday
Test each holiday and verify the CTA button text:

| Holiday | Expected CTA |
|---------|-------------|
| New Year's | "Start the Year Right" |
| Valentine's Day | "Send Something Special" |
| Easter | "Shop Easter Gifts" |
| Mother's Day | "Gift for Mom" |
| Memorial Day | "Shop the Weekend" |
| Father's Day | "Gift for Dad" |
| 4th of July | "Shop the Celebration" |
| Labor Day | "Shop the Weekend" |
| Halloween | "Shop Spooky Season" |
| Thanksgiving | "Set the Table" |
| Christmas | "Shop Holiday Gifts" |

### TC-5.2: CTA scrolls to checkout
1. Click the CTA button

**Expected:** Page scrolls to the first delivery group or checkout button.

### TC-5.3: Patina copy overrides CTA
1. Set a seasonal patina (e.g., `eggHunt`)
2. Verify CTA text

**Expected:** If the patina has a `holiday.ctaText` copy key in `patinaCopy.js`, that text is used instead of the default.

---

## 6. Patina Integration

### TC-6.1: Font inherits from patina
1. Set styling mode to `spookyNight` (EB Garamond heading font)
2. Verify banner typography

**Expected:** Banner title and body text use the patina's font family via `getToneStyle()`.

### TC-6.2: Patina copy overrides defaults
1. Set a patina that defines `holiday.countdownTitle` in `patinaCopy.js`
2. Verify banner title

**Expected:** Patina-specific title replaces the default "{Holiday} Shipping Countdown". The `{name}` placeholder is replaced with the holiday name.

### TC-6.3: Non-patina modes use defaults
1. Set styling mode to `patina`
2. Enable holiday mode

**Expected:** Default copy ("Easter Shipping Countdown", etc.) and system font. No patina overrides applied.

---

## 7. Dark Mode

### TC-7.1: Dark mode palette applied
1. Enable dark mode (Ctrl+Shift+M or use an isDarkFirst patina)
2. Verify banner

**Expected:** Banner uses the holiday's dark palette — darker `bg`, lighter text, adjusted accent colors. Readable contrast.

### TC-7.2: Timer readable in dark mode
1. Check countdown timer digits in dark mode

**Expected:** Timer text and segment separators are clearly visible against the dark banner background.

---

## 8. Holiday Preset Auto-Switch

### TC-8.1: Holiday event preset switches patina
1. Open Cart Builder → Quick Start → Events section
2. Load "Easter Event" preset

**Expected:** Styling mode auto-switches to `eggHunt`. Banner shows Easter palette. Gamification eggs appear (if enabled).

### TC-8.2: Non-holiday preset doesn't switch
1. Load a non-holiday preset (e.g., "Living Room")

**Expected:** Styling mode unchanged. No holiday auto-switch.

---

## 9. Reduced Motion

### TC-9.1: Timer updates without animation
1. Enable "Reduce motion" in OS accessibility settings
2. Watch the countdown timer

**Expected:** Timer digits update in place with no transition effects. No pulse animation on urgent state. Functionality preserved.

---

## 10. Edge Cases

### TC-10.1: Multiple banners don't stack
1. Enable both `holidayMode` and `saleMode`

**Expected:** Both banners render without overlapping. Holiday countdown banner and sale banner coexist cleanly.

### TC-10.2: Banner on empty cart
1. Enable `holidayMode`
2. Navigate to cart with zero items

**Expected:** Empty cart landing page renders. Holiday banner may or may not appear depending on implementation — verify it doesn't break the layout either way.

### TC-10.3: Brand switching preserves holiday
1. Enable `holidayMode` with `holidayOverride` = `christmas`
2. Switch brands (PB → WS → WE)

**Expected:** Banner retains Christmas palette and copy across all brands. Brand color doesn't override holiday palette.

### TC-10.4: Processing note
1. Check below the countdown timer

**Expected:** "Order before 9 PM ET for fastest processing" note visible in muted text.
