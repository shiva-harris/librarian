# Holiday Shipping Countdown Banner — Requirements

> Feature ID: HCB-001 through HCB-010
> Status: Implemented | Priority: High
> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.0

---

## Problem

The current Holiday Mode banner is a muted stone-colored static card with a left border
accent. It tells users "Order by {date} for delivery by {holiday}" but doesn't create
urgency, doesn't stand out from surrounding cart content, and doesn't give users a reason
to act *right now*. The shipping cutoff deadline is buried in prose — there's no live
countdown making the deadline feel real. The colors are neutral regardless of which holiday
is active, so an Easter banner looks identical to a Christmas banner.

## Solution

Replace the static holiday banner with a **Holiday Shipping Countdown Banner** — a
visually prominent, holiday-aware component with a live countdown timer, seasonal color
palette, and clear call-to-action. The banner should feel urgent without feeling cheap,
and should unmistakably belong to the holiday it represents.

---

## Requirements

### HCB-001: Live Countdown Timer

The banner must display a live countdown timer showing days, hours, minutes, and seconds
until the shipping cutoff deadline. The timer ticks every second and updates in real time.

- **Format:** `Xd Xh Xm Xs` — compact, scannable, no colons or full words
- **Deadline source:** `holidayDeadline` setting if configured, otherwise auto-computed
  as 5 days before the next holiday (existing logic in `getNextHoliday()`)
- **Deadline time:** 9:00 PM ET (21:00 Eastern) — matches the existing "Order before
  9 PM ET" processing note
- **Edge cases:**
  - When deadline has passed: show "Deadline Passed" with muted styling (no timer)
  - When < 24 hours remain: hide the days segment, show hours/minutes/seconds only
  - When < 1 hour remains: hide days and hours, show minutes/seconds — add visual
    urgency (pulsing or color shift)

### HCB-002: Holiday-Aware Color Palette

Each holiday gets its own color palette applied to the banner background, text, accents,
and countdown timer segments. Colors should feel seasonal and festive while maintaining
WCAG 5:1 contrast for all text.

| Holiday | Light Mode Palette | Dark Mode Palette |
|---------|-------------------|-------------------|
| New Year's | Gold/champagne on cream | Gold on dark charcoal |
| Valentine's Day | Rose/blush on soft pink | Rose on dark plum |
| Easter | Pastel lavender/mint/pink on white | Soft pastels on dark |
| Mother's Day | Soft pink/coral on cream | Coral on dark |
| Memorial Day | Navy/red/white | Red/white on dark navy |
| Father's Day | Steel blue/slate on light gray | Steel blue on dark |
| 4th of July | Red/white/blue | Red/white on dark navy |
| Labor Day | Warm amber/brown on cream | Amber on dark |
| Halloween | Orange/purple/black | Orange/purple on dark |
| Thanksgiving | Burnt orange/cranberry/gold | Warm tones on dark |
| Christmas | Red/green/gold on cream | Red/gold on dark forest |

Each palette defines: `bannerBg`, `bannerBorder`, `accentColor`, `titleColor`,
`bodyColor`, `timerBg`, `timerText`, `ctaBg`, `ctaText`.

### HCB-003: Visual Prominence

The banner must be visually distinct from surrounding cart content — it should be the
first thing a user notices on the cart page.

- **Full-width layout** — spans the entire content column, not indented or bordered
- **Taller than current** — minimum 80px height to give the content room to breathe
- **Holiday emoji** — displayed prominently alongside the holiday name (already available
  from `US_HOLIDAYS` data)
- **Gradient or tinted background** — not flat solid colors; subtle gradient adds depth
- **Icon from holiday data** — use the existing Lucide icon mapping (`HOLIDAY_ICONS`)
- **Dark mode support** — distinct dark palette per holiday, not just "slightly darker stone"

### HCB-004: Actionable CTA

The banner must include a clear call-to-action that drives the user toward completing
their purchase.

- **CTA button:** "Shop Now" or holiday-specific variant (e.g., "Send a Gift" for
  Mother's Day, "Deck the Halls" for Christmas)
- **CTA behavior:** Scrolls to the first delivery group or checkout button on the page
- **CTA styling:** Uses the holiday accent color with high contrast text
- **Patina copy support:** CTA text goes through `getPatinaCopy(DS, 'holiday.ctaText')`
  so each patina can override the CTA voice

### HCB-005: Timer Segment Design

The countdown timer segments (days, hours, minutes, seconds) should be individually
styled boxes or pills, not raw text.

- Each segment gets its own container with the timer value and a small label beneath
  (e.g., "d", "h", "m", "s")
- Segments use the holiday palette's `timerBg` and `timerText` colors
- Separator between segments: subtle dot or thin divider, not colons
- Font: monospace or tabular-nums to prevent layout shift as digits change
- Compact sizing: segments should be proportional to the banner, not oversized

### HCB-006: Patina Integration

The banner must respect the active patina's visual identity.

- **Font family:** Inherits from the patina's font (via DS or `getToneStyle()`)
- **Copy:** Holiday headline and body text go through `getPatinaCopy()` with keys:
  - `holiday.countdownTitle` — e.g., "Easter Shipping Countdown"
  - `holiday.countdownBody` — e.g., "Order now for delivery by Easter"
  - `holiday.ctaText` — e.g., "Complete Your Order"
- **Rounded corners:** Only in patinas that include rounding in their layout slots
- **Dark mode:** Uses patina's dark palette when `DS.isDark` is true

### HCB-007: Exclusions

- **Rejuvenation brand** — excluded (they don't carry holiday merchandise). Existing rule.
- **Today mode** — excluded (production mode, no promotional banners). Existing rule.
- **Deadline passed** — show "expired" state, no CTA, muted colors

### HCB-008: Control Panel Settings

Reuse the existing `holidayMode` toggle and config fields. Add one new setting:

| Setting | Default | Values | Purpose |
|---------|---------|--------|---------|
| `holidayCountdownStyle` | `'countdown'` | `'countdown'` / `'classic'` | Toggle between new countdown banner and original static banner |

This lets users compare the old and new designs side by side. The classic style renders
the existing stone-colored banner. The countdown style renders the new holiday-aware
countdown banner.

### HCB-009: Animation and Motion

- **Timer tick:** Digits transition smoothly (opacity fade or subtle slide)
- **Urgency pulse:** When < 1 hour remains, the timer segments pulse gently
- **Reduced motion:** All animations respect `prefers-reduced-motion` — timer still
  updates but without transitions or pulses
- **No confetti, no shake, no bounce** — urgency through color and countdown, not
  distraction

### HCB-010: Holiday Preset → Patina Auto-Switch

When a user loads a holiday event preset from the Cart Builder (e.g., "Easter Event"),
the app automatically switches to the corresponding seasonal patina for full visual
immersion.

- **Mapping:** `HOLIDAY_PATINA_MAP` in `roomPresets.js` maps holiday IDs to patina IDs
  (e.g., `easter → eggHunt`). Only holidays with a matching patina trigger the switch.
- **Trigger:** Both Room mode (toggle) and Custom mode (append) paths in `CartBuilder.jsx`
  check for `preset.isHolidayEvent` and call `onSettingChange('stylingMode', patinaId)`.
- **Graceful fallback:** If no patina exists for the current holiday, the preset loads
  normally without switching modes.
- **All 11 holidays wired:** All US holidays have matching seasonal patinas registered
  in `HOLIDAY_PATINA_MAP`.

---

## Out of Scope

- Per-item countdown timers (item-level urgency stays in CartItemRow as-is)
- Push notifications or browser alerts for approaching deadlines
- Countdown on checkout or confirmation pages (cart page only for v1)
- Custom holiday creation (uses the existing 11 US holidays)

---

## Technical Notes

- Component: `src/components/cart-page/HolidayCountdownBanner.jsx` (new file)
- Holiday data: `src/data/roomPresets.js` (`US_HOLIDAYS`, `getNextHoliday()`)
- Holiday colors: New `HOLIDAY_COLORS` map in the banner component or in roomPresets.js
- Timer: `useEffect` with 1-second `setInterval`, cleaned up on unmount
- Deadline computation: reuse existing logic from CartPage.jsx lines 6331-6336, add
  time component (9 PM ET = `setHours(21, 0, 0, 0)` in ET)
- Patina copy keys: `holiday.countdownTitle`, `holiday.countdownBody`, `holiday.ctaText`
