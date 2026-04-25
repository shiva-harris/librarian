# UAT — Skin Rendering

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs skinRendering`
> Last generated: 2026-04-04

**Summary:** 23 test cases (P1: 10, P2: 13, P3: 0, P4: 0)

---

## Dark Mode — Visual Integrity

### TC-SKIN-001 — Patina dark mode: primary text is light (not black-on-dark)

**Priority:** P1
**Tags:** `smoke`, `dark`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina
- Dark mode enabled (Ctrl+Shift+M or darkMode=true in setup)
- Cart loaded with Living Room preset

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`
- Dark mode: enabled

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart in Patina dark mode | Cart page loads in Patina dark mode |
| 2 | Verify primary text color is light (not dark gray or black) | Primary text is #f5f0eb or similarly light — not #1a1714 (dark) which would be invisible on the dark canvas
    > *Note: Automated: getComputedStyle on cart item name elements. Assert R+G+B values sum > 600 (light color). Black text on dark background = invisible = critical failure. Target: #f5f0eb (13.2:1 on #1a1714 canvas).* |

---

### TC-SKIN-002 — Galleria dark mode: gradient background is visible (not blocked by solid color)

**Priority:** P1
**Tags:** `regression`, `dark`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Galleria
- Dark mode enabled
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `galleria`
- Cart preset: "Living Room"
- Starting page: `cart`
- Dark mode: enabled

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Galleria patina and enable dark mode | Galleria patina activates without errors |
| 2 | Enable dark mode in Galleria | Cart renders in Galleria dark mode |
| 3 | Verify gradient background is visible — page is not a flat white or black | Background gradient is visible. The background chain (pageBg, App wrapper, DS.page.bgColor) is transparent so the .galleria-dark::after gradient shows through. No solid white or black covers it.
    > *Note: Critical regression: Galleria gradient was blocked by solid bg on App.jsx wrapper multiple times. Automated: page.evaluate — check body/wrapper background-color is not rgb(255,255,255) and not rgb(0,0,0); check for CSS gradient via background-image. See CLAUDE.md isDarkFirst checklist.* |

---

### TC-SKIN-003 — Always-dark patinas (Neon, Nice City, Wasteland etc.): white text on dark canvas

**Priority:** P1
**Tags:** `smoke`, `dark`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Neon (an always-dark / isDarkFirst patina)
- Cart loaded with items
- Dark mode is NOT manually enabled — Neon is dark by default

**Setup:**
- Brand: `pottery-barn`
- Mode: `neon`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Neon patina | Neon patina switches without errors |
| 2 | Navigate to cart and verify text is light-colored on the dark background | Cart page heading is visible in Neon dark mode |
| 3 | Verify product text is light (not black) against the dark background | Cart item names and prices render in a light color on the Neon dark canvas. Black text (#000 or near-black) must not appear on dark backgrounds.
    > *Note: Applies to all 9 isDarkFirst patinas: neon, niceCity, shadows, mainframe, wasteland, gotham, castIron, tarnished, tr808. Run this flow for each. Automated: getComputedStyle on first cart item name — assert RGB sum > 600 (light text).* |

---

### TC-SKIN-004 — isDarkFirst patinas: dark mode is on by default (no toggle needed)

**Priority:** P1
**Tags:** `smoke`, `dark`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Wasteland (isDarkFirst)
- Dark mode toggle is OFF (not manually enabled)
- Cart loaded with items

**Setup:**
- Brand: `west-elm`
- Mode: `wasteland`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Wasteland patina with dark mode toggle off | Wasteland patina activates |
| 2 | Ensure darkMode setting is false (should still render dark) | darkMode setting is explicitly off |
| 3 | Verify the page background is dark despite darkMode=false | Page renders with dark background automatically — Wasteland is always dark regardless of the toggle
    > *Note: isDarkFirst patinas apply dark mode via CSS class on the wrapper (not via the darkMode setting). The dark canvas must appear even when darkMode=false. Automated: assert body/wrapper background-color RGB sum < 200 (dark).* |

---

## Layout Slot Rendering

### TC-SKIN-005 — Galleria CartItemRow renders with gallery-style layout (not default CD layout)

**Priority:** P1
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Galleria
- Cart loaded with Living Room preset (multiple items)

**Setup:**
- Brand: `pottery-barn`
- Mode: `galleria`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Galleria patina | Galleria patina activates |
| 2 | Navigate to cart and verify layout slot component rendered | Cart renders in Galleria mode with gallery-style layout |
| 3 | Verify the Galleria layout slot is active — not the default CD cart item rows | Galleria CartItemRow layout slot loaded — page contains galleria-specific classes or structure distinct from the default cart item row layout
    > *Note: Automated: assert document HTML contains "galleria" CSS classes. Or assert that the layout structure differs from currentDesign baseline (e.g., different grid ratios for product image vs details). Layout slots are in src/layouts/galleria/.* |

---

### TC-SKIN-006 — Meadow patina renders without console errors on cart page

**Priority:** P1
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Meadow
- Cart loaded with Living Room preset

**Setup:**
- Brand: `pottery-barn`
- Mode: `meadow`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Meadow patina and navigate to cart | Meadow patina activates without errors |
| 2 | Navigate to cart and capture any console errors | Cart page loads in Meadow mode |
| 3 | Confirm zero console errors after full render | No JavaScript errors in console after Meadow cart fully renders
    > *Note: Spot-check patina. Together with Zen and Leather (TC-SKIN-007, TC-SKIN-008) this verifies three representative non-dark, non-flagship patinas render cleanly.* |

---

### TC-SKIN-007 — Zen patina renders without console errors on cart page

**Priority:** P1
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Zen
- Cart loaded with Living Room preset

**Setup:**
- Brand: `pottery-barn`
- Mode: `zen`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Zen patina | Zen patina activates |
| 2 | Navigate to cart | Cart renders in Zen mode |
| 3 | Confirm zero console errors | No errors — Zen renders cleanly |

---

### TC-SKIN-008 — Leather patina renders without console errors on cart page

**Priority:** P1
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Leather
- Cart loaded with Living Room preset

**Setup:**
- Brand: `pottery-barn`
- Mode: `leather`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Leather patina | Leather patina activates |
| 2 | Navigate to cart | Cart renders in Leather mode |
| 3 | Confirm zero console errors | No errors — Leather renders cleanly |

---

## Typography

### TC-SKIN-009 — Galleria: Cormorant Garamond font is loaded and applied

**Priority:** P1
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Galleria
- Cart loaded with items
- Network: fonts should load (Cormorant Garamond via Google Fonts)

**Setup:**
- Brand: `pottery-barn`
- Mode: `galleria`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Galleria and load cart | Galleria activates |
| 2 | Wait for font to load then verify applied font family | Cart renders in Galleria mode — font file request visible in network |
| 3 | Verify primary heading text uses Cormorant Garamond (not system font fallback) | Computed font-family for cart headings includes "Cormorant Garamond" — font loaded successfully
    > *Note: Automated: getComputedStyle(h2).fontFamily should include "Cormorant". If it falls back to system fonts (Arial, Helvetica), the Google Fonts link or DS font assignment failed. Galleria fontFamily is defined in TONE_STYLES in patinaCopy.js.* |

---

### TC-SKIN-010 — Neon: JetBrains Mono (or monospace) font is applied

**Priority:** P1
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Neon (N30N)
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `neon`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Neon patina and load cart | Neon patina activates |
| 2 | Navigate to cart and wait for font load | Cart renders in Neon mode |
| 3 | Verify text uses monospace font family (JetBrains Mono or fallback monospace) | Computed font-family includes "JetBrains Mono" or a monospace family. Neon's terminal aesthetic requires monospace — proportional sans-serif would break the design.
    > *Note: Automated: getComputedStyle on body or main heading — assert fontFamily includes "JetBrains" or "monospace". Neon TONE_STYLES.fontFamily in patinaCopy.js should point to JetBrains Mono.* |

---

## Copy Tone Matching

### TC-SKIN-011 — Wasteland patina: remove action uses "DISCARD" copy (not generic "Remove")

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Wasteland
- Cart loaded with at least one item at qty 1 (remove/discard button visible)

**Setup:**
- Brand: `pottery-barn`
- Mode: `wasteland`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Wasteland patina | Wasteland patina activates |
| 2 | Navigate to cart and look for the item action button | Wasteland uses its patina-specific "DISCARD" or "ABANDON" copy, not the generic "Remove" label
    > *Note: Wasteland copy is defined in PATINA_COPY.wasteland in patinaCopy.js. The remove/save action must use patina-appropriate post-apocalyptic language. If "Remove" appears, getPatinaCopy() is not being called.* |

---

### TC-SKIN-012 — Meadow patina: save-for-later uses gentle copy (not generic "Save for Later")

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Meadow
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `meadow`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Meadow patina and load cart | Meadow activates |
| 2 | Navigate to cart and check save-for-later copy | Meadow uses its gentle nature-inspired copy for the save action, not the generic "Save for Later"
    > *Note: Meadow tone: warm, organic, slightly lyrical. "Set Aside" is the canonical Meadow translation of "Save for Later". If "Save for Later" appears, getPatinaCopy() is not reaching the CartItemRow.* |

---

### TC-SKIN-013 — Mainframe patina: uses terminal-style labels (not casual consumer copy)

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Mainframe
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `mainframe`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Mainframe patina | Mainframe activates |
| 2 | Navigate to cart and verify terminal-style copy | Mainframe uses terminal / command-line copy style. Technical abbreviations and SHOUTING_CASE labels expected.
    > *Note: Mainframe is the IBM-era terminal aesthetic. Copy should feel like a computer printout. getPatinaCopy(DS, "cartHeading") should return something like "CART_CONTENTS" or "QUEUE_STATUS".* |

---

### TC-SKIN-014 — Neon (N30N) patina: cyberpunk copy style applied

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Neon (N30N)
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `neon`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Neon patina | Neon patina activates |
| 2 | Navigate to cart and verify cyberpunk copy tone | Neon uses cyberpunk language — hacker/corporate dystopia tone, not consumer retail language
    > *Note: N30N copy: near-future corporate cyberpunk. "Proceed to Checkout" becomes something like "JACK INTO CHECKOUT" or "UPLOAD ORDER". getPatinaCopy() returns this. If "Proceed to Checkout" appears, the copy system is not wired.* |

---

## Brand × Patina Combinations

### TC-SKIN-015 — WS (red brand) + Patina dark: no red-on-dark contrast failures

**Priority:** P2
**Tags:** `regression`, `dark`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Brand: Williams-Sonoma (brand color: #E81818 red)
- Styling mode: Patina dark mode
- Cart loaded with Kitchen Essentials preset

**Setup:**
- Brand: `williams-sonoma`
- Mode: `patina`
- Cart preset: "Kitchen Essentials"
- Starting page: `cart`
- Dark mode: enabled

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to WS brand and Patina dark mode | WS brand activates |
| 2 | Enable dark mode and navigate to cart | Dark mode enabled with WS red brand |
| 3 | Navigate to cart and verify no red text on dark background | WS red (#E81818) is not used as text color on the dark canvas (#1a1714). Dark mode substitutes getDarkBrandColor() which returns a warm-but-readable alternative. No red-on-dark combination with ratio < 4.5:1.
    > *Note: WS primaryColor #E81818 on dark canvas #1a1714 = 2.3:1 — fails WCAG AA badly. getDarkBrandColor('williams-sonoma') must return a warmer, higher-contrast substitute. Automated: assert no element has computed text color with high R + low G + low B values on a dark background.* |

---

### TC-SKIN-016 — PB (near-black brand) + dark patina: CTA button is visible and readable

**Priority:** P2
**Tags:** `regression`, `dark`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Brand: Pottery Barn (brand color: #111827 near-black)
- Styling mode: Gotham (always-dark)
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `gotham`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Gotham patina (always-dark) with PB brand | Gotham patina activates with PB brand |
| 2 | Navigate to cart and locate the checkout CTA button | CTA button is visible on the dark Gotham canvas |
| 3 | Verify CTA button text is readable — not near-black-on-dark | CTA button does not use PB #111827 as its background color on a dark canvas (invisible). getDarkBrandColor("pottery-barn") returns a lighter alternative. Button text achieves ≥ 4.5:1.
    > *Note: PB #111827 on dark canvas #1a1714 = near-invisible (0.9:1). Dark mode must substitute a readable CTA background. Automated: assert CTA button backgroundColor RGB sum > 300 (not near-black).* |

---

### TC-SKIN-017 — WE (dark brand) + Galleria dark: text is readable

**Priority:** P2
**Tags:** `regression`, `dark`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Brand: West Elm (brand color: #212121 dark)
- Styling mode: Galleria dark mode
- Cart loaded with Studio Apartment preset

**Setup:**
- Brand: `west-elm`
- Mode: `galleria`
- Cart preset: "Studio Apartment"
- Starting page: `cart`
- Dark mode: enabled

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Set WE brand + Galleria dark mode | WE brand active |
| 2 | Switch to Galleria with dark mode enabled | Galleria patina active with WE brand |
| 3 | Navigate to cart and verify readable text | Cart renders with readable text — WE dark brand does not cause invisible text in Galleria dark mode |

---

## Atelier Intro Popup

### TC-SKIN-018 — First-time Atelier patina selection shows intro popup

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Starting in Patina mode (not an Atelier patina)
- Atelier intro popup has not been shown yet (fresh session)
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart in Patina mode | Cart loaded in Patina mode |
| 2 | Switch to an Atelier patina (Galleria) for the first time | An intro popup/dialog appears when the Atelier patina is selected for the first time
    > *Note: The intro popup introduces each Atelier patina with its name, description, and the voice/aesthetic. It appears on first selection only. If no dialog appears, the intro popup is not firing.* |

---

### TC-SKIN-019 — Atelier intro popup can be dismissed

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Atelier intro popup is currently open (switch to an Atelier patina to trigger it)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Galleria to trigger the intro popup | Intro popup is open |
| 2 | Dismiss the popup by clicking its close/continue button | Intro popup is dismissed — dialog no longer visible |

---

### TC-SKIN-020 — Atelier intro popup does not reappear after being dismissed

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Galleria intro popup was shown and dismissed (see TC-SKIN-019)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Switch to Galleria and dismiss the intro popup | First-time popup appeared |
| 2 | Dismiss the intro popup | Popup closed |
| 3 | Switch away from Galleria and back again | Switched away from Galleria without issues |
| 4 | Switch back to Galleria — popup must NOT reappear | No intro popup on second activation of the same Atelier patina — seen-once state persisted
    > *Note: Intro popup uses per-patina seen-once state (localStorage or component state). Once dismissed, it must not show again for that patina in the same session.* |

---

## Mobile Rendering

### TC-SKIN-021 — Cart in Patina on 375px mobile: no horizontal overflow

**Priority:** P2
**Tags:** `smoke`, `mobile`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Viewport: 375px wide (mobile)
- Styling mode: Patina
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | *(Mobile only)* Load cart on 375px viewport in Patina mode | Cart loads on mobile viewport |
| 2 | *(Mobile only)* Verify no horizontal scroll — all content fits within 375px | document.documentElement.scrollWidth equals window.innerWidth (375) — no horizontal overflow
    > *Note: Automated: page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth). Horizontal overflow on mobile means a broken layout. Check item rows, images, action buttons.* |

---

### TC-SKIN-022 — Checkout in Patina dark mode on 375px: no horizontal overflow

**Priority:** P2
**Tags:** `regression`, `dark`, `mobile`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Viewport: 375px wide (mobile)
- Styling mode: Patina dark mode
- Cart loaded with items, navigated to checkout

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `checkout`
- Dark mode: enabled

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | *(Mobile only)* Load checkout on 375px viewport in Patina dark mode | Checkout loads on mobile in dark mode |
| 2 | *(Mobile only)* Verify no horizontal overflow in checkout dark mode | No horizontal scroll at 375px in Patina dark mode checkout |

---

### TC-SKIN-023 — Always-dark patina on mobile 375px: dark background correctly applied

**Priority:** P2
**Tags:** `regression`, `dark`, `mobile`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Viewport: 375px wide (mobile)
- Styling mode: Neon (always-dark)
- Cart loaded with items

**Setup:**
- Brand: `west-elm`
- Mode: `neon`
- Cart preset: "Studio Apartment"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | *(Mobile only)* Load cart on 375px viewport in Neon always-dark patina | Cart loads in Neon mode on mobile |
| 2 | *(Mobile only)* Verify dark background is applied on mobile viewport | Dark background is applied on mobile — body or page wrapper has dark computed background. Not white (rgb(255,255,255)).
    > *Note: Automated: getComputedStyle(document.body).backgroundColor on 375px viewport. Assert not rgb(255,255,255). Mobile viewports can sometimes miss CSS class application — verify .neon class is on the wrapper.* |

---
