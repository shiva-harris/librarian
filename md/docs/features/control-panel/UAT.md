# UAT — Control Panel

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs controlPanel`
> Last generated: 2026-04-04

**Summary:** 18 test cases (P1: 6, P2: 10, P3: 2, P4: 0)

---

## Core Panel Behavior

### TC-CP-001 — FAB button opens the control panel

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Control panel is currently closed

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page | Cart page loaded |
| 2 | Click the floating action button (FAB) to open the control panel | Control panel opens and its content is visible
    > *Note: The FAB is a draggable button fixed to the viewport. Short click opens/closes the panel. The panel renders as a floating sidebar (432px wide). FAB aria-label reflects active brand.* |

---

### TC-CP-002 — Second FAB click closes the control panel

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Control panel is currently open

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the control panel via FAB | Panel is open |
| 2 | Click the FAB a second time to close the panel | Control panel is closed — Styling Mode section no longer visible |

---

### TC-CP-003 — Brand switcher changes brand — logo and colors update

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Starting with Pottery Barn brand active
- Control Panel open
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the control panel | Control panel open, showing current brand |
| 2 | Select Williams-Sonoma from the brand switcher | Williams-Sonoma brand is now active — brand name visible in header or nav
    > *Note: After brand switch: masthead logo changes, nav links change, brand color (#E81818 red for WS) applied to buttons and header accent. The FAB color also updates to the new brand color.* |

---

### TC-CP-004 — Styling mode switcher changes to Patina

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Current Design (starting state)
- Control Panel open

**Setup:**
- Brand: `pottery-barn`
- Mode: `currentDesign`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the control panel and locate Styling Mode section | Control panel open with Styling Mode section visible |
| 2 | Click "Patina" in the Styling Mode selector | Page re-renders in Patina mode — warm, flat, polished aesthetic applied
    > *Note: Patina mode: no rounded corners, warm typography, spacious layout. Observable change from CD: cart item rows are spaced differently, heading uses different font weight.* |

---

### TC-CP-005 — Styling mode switcher changes to Current Design (Today)

**Priority:** P1
**Tags:** `smoke`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina (starting state)
- Control Panel open

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the control panel | Control panel open |
| 2 | Click "Current Design" in the Styling Mode selector | Page re-renders in Current Design mode |

---

## Key Toggles

### TC-CP-006 — Sale Mode toggle enables sale banners on the cart

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Sale Mode is off (default)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the control panel | Sale Mode toggle visible in control panel |
| 2 | Click the Sale Mode toggle to enable it | Sale banners or indicators appear on the cart page after enabling Sale Mode
    > *Note: Sale Mode adds sale pricing labels and promotional banners. Defined in DEFAULT_SETTINGS as saleMode:false. Toggle is in the Shopping Cart accordion section.* |

---

### TC-CP-007 — Holiday Mode toggle enables holiday delivery copy

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Holiday Mode is off (default)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the control panel and find Holiday Mode | Holiday Mode toggle visible |
| 2 | Enable Holiday Mode | Holiday-themed delivery copy or urgency banners appear on cart
    > *Note: Holiday Mode adds delivery cutoff dates and urgency copy ("Order by Dec 20 for holiday delivery"). saleMode and holidayMode can be active simultaneously.* |

---

### TC-CP-008 — Ctrl+Shift+M toggles dark mode in Patina

**Priority:** P2
**Tags:** `regression`, `cart`, `dark`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina (light mode)
- Dark mode is off
- Cart loaded with items

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart in Patina light mode | Cart loaded in Patina light mode |
| 2 | Press Ctrl+Shift+M to toggle dark mode | No errors — dark mode toggle fires without crashing |
| 3 | Verify dark background is now applied | Cart heading is still readable — Patina dark mode applied (dark canvas #1a1714, light text #f5f0eb)
    > *Note: Automated: assert body/wrapper background-color is not rgb(255,255,255) after Ctrl+Shift+M. Also verify CSS class .patina-dark is applied.* |

---

### TC-CP-009 — Donation widget toggle shows charity donation banner

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Donation widget is off (default)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open control panel and find donation widget toggle | Donation widget toggle visible in control panel |
| 2 | Enable the donation widget | Charity donation banner appears on the cart page
    > *Note: Donation widget shows a brand-specific charity banner with a round-up or fixed amount donation option. Placement controlled by donationPlacement setting (center/sidebar/checkout).* |

---

### TC-CP-010 — Registry display toggle cycles through modes: off → badge → grouped → card

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Registry display is "off" (default)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open control panel | Registry display setting visible in control panel |
| 2 | Select "Badge" registry display mode | Registry badge appears on cart items or in the cart header
    > *Note: Four registry display modes: off (hidden), badge (ribbon/badge on items), grouped (items grouped by registry), card (registry summary card in cart). Each shows a distinct UI treatment.* |

---

## Demo vs Dev Mode

### TC-CP-011 — Demo mode shows simplified interface (not full 92-setting panel)

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- demoMode is enabled (true)
- Control panel open

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`
- Settings: `demoMode: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Enable demo mode | Demo mode activates without errors |
| 2 | Open the control panel in demo mode | Demo mode shows scenario cards instead of the full accordion settings panel
    > *Note: Demo mode hides 88+ of the 92 settings. Only 4 curated settings visible plus scenario cards. Intended for executive presentations where accidental setting changes could break the demo.* |

---

### TC-CP-012 — Demo mode shows all scenario cards with descriptions

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- demoMode is enabled
- Control panel is open

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`
- Settings: `demoMode: true`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Enable demo mode and open control panel | Demo mode enabled |
| 2 | Open the panel and verify scenario cards are present | All four scenario cards are visible with their descriptions
    > *Note: Four scenarios: NLA (item can't ship), Backorder (item on backorder), Partial (limited stock), Worst Case (all problem types). Each has a "head" and "body" description (from SCENARIO_DESCRIPTIONS in ControlPanel.jsx).* |

---

### TC-CP-013 — Dev mode shows full 92-setting accordion panel

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- demoMode is disabled (default false)
- Control panel is open

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Ensure demo mode is off | Dev mode is active (demoMode=false) |
| 2 | Open the control panel and verify full settings are visible | Full accordion settings visible — Styling Mode, Card Style, Backorder Tone, and Shopping Cart sections all accessible
    > *Note: Dev mode exposes all 92 settings across accordion sections. Context-sensitive: some sections only appear on certain pages (e.g., NLA section on cart, checkout sections on checkout page).* |

---

## Config Export

### TC-CP-014 — Export Config button generates a downloadable JSON file

**Priority:** P3
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Control panel is open in dev mode
- "Debug Tools" section is expanded

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the control panel | Control panel open with Debug Tools section accessible |
| 2 | Click "Export Config (JSON)" button in Debug Tools | No errors — JSON config export initiated. A file download is triggered containing all 92 settings and their current values.
    > *Note: CONFIG_META in ControlPanel.jsx defines the export schema. The file should contain all setting keys, current values, labels, and descriptions. Used by stakeholders to share exact configurations for bug reports.* |

---

## Screen ID Badges

### TC-CP-015 — Screen ID badges visible in dev mode on cart page

**Priority:** P3
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Dev mode active (demoMode=false)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page in dev mode | Cart page loaded in dev mode |
| 2 | Verify at least one Screen ID badge is visible on the page | Screen ID badge(s) visible — e.g., "CART-PATINA" or similar badge from src/data/screenIds.js
    > *Note: Screen ID badges are rendered by <ScreenID> component (src/components/dev/ScreenID.jsx). They identify which screen state is active for debugging and UAT. Only visible when demoMode=false. See docs/reference/SCREEN-IDS.md.* |

---

## Context-Aware Sections

### TC-CP-016 — Control panel shows NLA/XBO section when on cart page

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Dev mode active
- Current page: cart

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart page and open control panel | On cart page |
| 2 | Open control panel and find the NLA/XBO section | NLA/XBO Flyout section is visible in the control panel when on the cart page
    > *Note: The control panel is page-aware — NLA/XBO settings only appear on the cart page where the flyout is relevant. Checkout-specific settings appear only on checkout. This keeps the panel focused.* |

---

## Atelier Section

### TC-CP-017 — Atelier section: switching to a patina via the control panel activates it

**Priority:** P2
**Tags:** `regression`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with Living Room preset
- Brand: Pottery Barn
- Styling mode: Patina
- Control Panel is in Dev mode (demoMode=false)
- Control panel open, dev mode active
- Currently in Patina mode (not an Atelier patina)

**Setup:**
- Brand: `pottery-barn`
- Mode: `patina`
- Cart preset: "Living Room"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open control panel and scroll to the Atelier section | Atelier section visible with patina radio buttons |
| 2 | Select "Galleria" from the Atelier section | Page switches to Galleria patina — distinctive gallery-style layout applied
    > *Note: The Atelier section in the control panel lists all Atelier patinas as radio buttons. Selecting one calls setSetting("stylingMode", id). An intro popup may appear on first selection (see skin-rendering flows).* |

---

## Screen ID Smoke Tests

### TC-CP-018 — DEV-ANALYTICS-PANEL renders without errors

**Priority:** P1
**Tags:** `smoke`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Dev mode active, Analytics panel open

**Setup:**
- Screen ID: `DEV-ANALYTICS-PANEL`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to DEV-ANALYTICS-PANEL via goToScreenId and confirm the page renders | Page renders without console errors |

---
