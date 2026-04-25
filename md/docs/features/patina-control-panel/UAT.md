# Patina Control Panel — UAT Test Plan

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

Covers the Control Panel (admin tool) — the 92-setting sidebar that drives every
brand, layout, behavior, and feature toggle in Patina. Tests panel visibility,
page-aware section filtering, conditional settings, brand-aware styling, config
export/import, keyboard shortcuts, hidden sections, dark mode behavior, and
mobile viewport.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `ControlPanel.jsx`, `App.jsx`
**Settings:** `DEFAULT_SETTINGS` in `App.jsx`, `CONFIG_META` in `configSchema.js`
**Data:** `brands.js`, `scenarios.js`, `screenIds.js`

---

## Prerequisites

All tests assume:
- Dev server running at `localhost:5175`
- Default settings (fresh session or Reset Session)
- Dev Mode active (not Demo Mode)
- Brand: Pottery Barn (unless noted)

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('demoMode', false)
window.__PATINA.goTo('cart')
window.__PATINA.goTo('checkout')
window.__PATINA.goTo('confirmation')
window.__PATINA.setBrand('pottery-barn')
```

---

## 1. Panel Visibility & FAB

### TC-CP-1.1: FAB visible on page load
1. Load app at `localhost:5175`
2. Look for the floating action button (bottom-right corner)

**Expected:** FAB is visible, uses brand `uiColor` as background. For PB this
is near-black (`#111827`). Icon is a gear or settings indicator.

### TC-CP-1.2: Click FAB toggles panel open/closed
1. Click the FAB
2. Observe the panel
3. Click the FAB again

**Expected:** First click opens the sidebar panel (slides in from right). Second
click closes it. Transition is smooth with no layout jump.

### TC-CP-1.3: FAB drag repositions, position persists
1. Click and drag the FAB to a different screen position
2. Release
3. Navigate to another page

**Expected:** FAB stays at the new position. Position persists across page
navigation within the session.

### TC-CP-1.4: Switch brand and FAB color updates
1. Open the panel
2. Change brand from PB to WS (red) via the brand selector

**Expected:** FAB background color updates immediately to WS red (`#E81818`).
No delay or flash of the previous brand color.

### TC-CP-1.5: Panel header colors match active brand
1. Open the panel with PB selected
2. Expand any section
3. Switch to WE brand

**Expected:** Expanded section headers use brand color as background tint.
Switching brands updates all header colors immediately.

---

## 2. Dev Mode vs Demo Mode

### TC-CP-2.1: Dev mode shows full accordion
1. Confirm `demoMode` is `false`
2. Open the panel

**Expected:** Full accordion with all sections visible: Patina View Modes,
Cart Display, Cart Features, Checkout Flow, Gifting, NLA/XBO, Dev Tools
(if revealed), and any page-specific sections. Each section expands to show
its full settings list.

### TC-CP-2.2: Enable Demo Mode on checkout page
1. Navigate to checkout: `window.__PATINA.goTo('checkout')`
2. Toggle Demo Mode on

**Expected:** Panel switches to simplified demo interface. Scenario cards
with descriptions replace the full accordion. Begin/Trigger button visible.

### TC-CP-2.3: Demo mode shows scenario cards and limited settings
1. With Demo Mode on and on checkout page
2. Inspect the panel contents

**Expected:** Scenario cards (NLA, Backorder, Partial, Worst Case) with
brief descriptions. Begin button to trigger flyout. Only 4 key settings
visible (e.g., brand, styling mode, desktop width, flyout position).

### TC-CP-2.4: Demo mode on non-checkout page
1. Enable Demo Mode
2. Navigate to cart: `window.__PATINA.goTo('cart')`

**Expected:** Panel shows only always-visible sections (brand, styling mode).
Scenario cards and Begin button are hidden because flyout is checkout-only.

### TC-CP-2.5: Switch back to Dev mode restores full panel
1. From Demo Mode, toggle back to Dev Mode
2. Inspect the panel

**Expected:** Full accordion reappears with all sections and settings. No
settings were lost during the mode switch.

---

## 3. Page-Aware Sections

### TC-CP-3.1: Cart page shows cart-relevant sections
1. Navigate to cart: `window.__PATINA.goTo('cart')`
2. Open the panel, scan visible sections

**Expected:** Cart Display, Cart Features, and Gifting sections are visible.
Patina View Modes is always visible.

### TC-CP-3.2: Cart page hides checkout-only sections
1. On the cart page, scan the panel

**Expected:** Checkout Flow, Furniture Checkout, Confirmation, Error Simulation
sections are hidden. They do not appear in the accordion.

### TC-CP-3.3: Checkout page shows checkout-relevant sections
1. Navigate to checkout: `window.__PATINA.goTo('checkout')`
2. Open the panel, scan visible sections

**Expected:** Checkout Flow, Gifting, NLA/XBO Controls, and Error Simulation
sections are visible. Patina View Modes is always visible.

### TC-CP-3.4: Checkout page hides cart-only sections
1. On the checkout page, scan the panel

**Expected:** Cart Display and Cart Features sections are hidden.

### TC-CP-3.5: Furniture Checkout shows its section
1. Load a White Glove cart and navigate to furniture checkout
2. Open the panel

**Expected:** Furniture Checkout section visible along with NLA/XBO Controls
and Error Simulation. Cart-only sections hidden.

### TC-CP-3.6: Confirmation page shows confirmation section
1. Navigate to confirmation: `window.__PATINA.goToConfirmation()`
2. Open the panel

**Expected:** Confirmation section visible. Cart and Checkout sections hidden.

### TC-CP-3.7: Navigate cart to checkout auto-opens Checkout Flow
1. Start on cart page with panel open
2. Click "Proceed to Checkout" (or `window.__PATINA.goTo('checkout')`)

**Expected:** Panel auto-opens the Checkout Flow section when arriving at
the checkout page. Previously open cart sections collapse.

### TC-CP-3.8: Navigate to cart auto-opens Cart Display
1. Start on checkout page with panel open
2. Navigate back to cart

**Expected:** Panel auto-opens the Cart Display section. Checkout Flow
section collapses.

---

## 4. Section Organization & Sub-Dividers

### TC-CP-4.1: Checkout Flow sub-dividers
1. Open the Checkout Flow section on the checkout page

**Expected:** Settings grouped under sub-dividers: Checkout Options, Paying,
Shipping, Addresses. Sub-dividers are uppercase, `tracking-wider`,
`stone-400` text. No borders or boxes around sub-dividers.

### TC-CP-4.2: Gifting sub-dividers
1. Open the Gifting section

**Expected:** Settings grouped under sub-dividers: Gift Options, Registry,
Gift Giver Persona. Same styling as Checkout Flow dividers.

### TC-CP-4.3: NLA/XBO sub-dividers
1. Open the NLA/XBO Controls section

**Expected:** Settings grouped under sub-dividers: Layout, Interaction,
Onboarding. Same styling convention.

### TC-CP-4.4: Sub-divider styling is consistent
1. Open multiple sections and compare sub-divider styling

**Expected:** All sub-dividers use the same treatment: uppercase text,
`tracking-wider`, `stone-400` color, no borders or background boxes.
Purely typographic separation.

---

## 5. Gifting Section

### TC-CP-5.1: Gift Options sub-group
1. Open Gifting section, look at Gift Options group

**Expected:** Contains Gift Options toggle, Gift Wrap Quantity, Gift Card
Widget toggle, and Gift Card Placement (if widget enabled).

### TC-CP-5.2: Registry sub-group
1. Look at the Registry group within Gifting

**Expected:** Contains Registry Display (off/badge/grouped/card), Registry
Progress toggle, and Group Gifting toggle.

### TC-CP-5.3: Gift Giver Persona sub-group
1. Look at the Gift Giver Persona group within Gifting

**Expected:** Contains Occasion Banner, Message Prompt, Delivery Reassurance,
and Confirmation Celebration toggles.

### TC-CP-5.4: Gifting visible on cart page
1. Navigate to cart, open panel

**Expected:** Gifting section appears in the accordion. All sub-groups accessible.

### TC-CP-5.5: Gifting visible on checkout page
1. Navigate to checkout, open panel

**Expected:** Gifting section appears in the accordion.

### TC-CP-5.6: Registry Display hidden when no registry items
1. Load a cart with no registry items
2. Open Gifting section

**Expected:** Registry Display setting is hidden. A "1 hidden" badge appears
on the sub-divider indicating a conditionally hidden setting.

---

## 6. Checkout Flow Section

### TC-CP-6.1: Checkout Options sub-group
1. Open Checkout Flow section on checkout page, look at Checkout Options

**Expected:** Contains Magic Link toggle, A/B Address Book toggle, and
Inline for Signed-In toggle.

### TC-CP-6.2: Paying sub-group
1. Look at the Paying group

**Expected:** Contains CVN toggle, 3rd-Party Payments, Split Tender,
Financing Choice, and Key Rewards Enrollment toggles.

### TC-CP-6.3: Shipping sub-group
1. Look at the Shipping group

**Expected:** Contains Rush Shipping, CYODD, Delivery Groups style,
and Memphis DC Pickup toggles.

### TC-CP-6.4: Addresses sub-group
1. Look at the Addresses group

**Expected:** Contains Address Entry mode, Name Field configuration,
Layout option, A-Z Index toggle, Last Used toggle, and Address
Verification toggle.

### TC-CP-6.5: Financing Choice hidden when cart is under $750
1. Load a cart totaling less than $750
2. Open Checkout Flow section

**Expected:** Financing Choice setting is hidden. A "1 hidden" badge
appears next to the Paying sub-divider.

### TC-CP-6.6: Chat toggle at bottom of Checkout Flow
1. Scroll to the bottom of the Checkout Flow section

**Expected:** Chat: Checkout toggle is present at the bottom of the section.

---

## 7. Conditional Settings

### TC-CP-7.1: Holiday Mode children appear on toggle
1. Confirm Holiday Mode is OFF
2. Look for child settings (Banner Style, Preview Holiday, etc.)
3. Toggle Holiday Mode ON

**Expected:** When OFF, no child settings visible. When ON, Banner Style,
Preview Holiday, Holiday selector, and Deadline selector appear indented
below the Holiday Mode toggle.

### TC-CP-7.2: Sale Mode children appear on toggle
1. Toggle Sale Mode ON

**Expected:** Discount percentage, Event Name, Promo Code, and Description
fields appear indented with a left border accent. Toggling OFF hides them.

### TC-CP-7.3: Donation Widget shows Placement child
1. Toggle Donation Widget ON

**Expected:** Donation Placement selector (center/sidebar/checkout) appears
as a child setting. Toggling OFF hides it.

### TC-CP-7.4: Gift Card Widget shows Placement child
1. Toggle Gift Card Widget ON

**Expected:** Gift Card Placement selector appears as a child setting.

### TC-CP-7.5: Back Button Shape depends on Show toggle
1. Toggle Back Button Show ON

**Expected:** Back Shape selector becomes relevant and interactive. When
Back Button Show is OFF, Back Shape is hidden or disabled.

---

## 8. Brand-Aware Styling

### TC-CP-8.1: PB brand styling
1. Set brand to Pottery Barn
2. Open panel, expand a section

**Expected:** Section headers use PB near-black color when expanded.
Toggle active states use brand color. Overall warm, dark tone.

### TC-CP-8.2: WS brand styling
1. Switch to Williams Sonoma

**Expected:** Section headers shift to WS red. Toggle active states are red.
Consistent brand color throughout the panel.

### TC-CP-8.3: WE brand styling
1. Switch to West Elm

**Expected:** Section headers use WE dark gray. Toggle active states match.

### TC-CP-8.4: Rapid brand switching
1. Open the panel with a section expanded
2. Switch brands quickly: PB → WS → WE → MG → PB

**Expected:** All brand-colored elements update immediately on each switch.
No flash of previous brand color, no broken transitions.

---

## 9. Config Export/Import

### TC-CP-9.1: Export Config after changes
1. Change 5+ settings (brand, styling mode, holiday mode, sale mode, etc.)
2. Click Export Config

**Expected:** JSON file downloads containing all current settings. File
includes brand, styling mode, and every changed setting.

### TC-CP-9.2: Import Config restores settings
1. Reset Session to clear all changes
2. Import the previously exported config file

**Expected:** All 5+ settings restore to the exported values. UI updates
to reflect the imported state (correct brand, mode, toggles).

### TC-CP-9.3: Import invalid file fails gracefully
1. Create a text file with invalid JSON content
2. Attempt to import it

**Expected:** Graceful error handling. No crash, no blank panel. Settings
remain unchanged. Error message or toast indicates the import failed.

### TC-CP-9.4: Copy Link shares state via URL
1. Change several settings
2. Click Copy Link
3. Open the copied URL in a new tab

**Expected:** New tab loads with the same settings. Brand, styling mode,
and all changed settings match the original session.

---

## 10. Keyboard Shortcuts

### TC-CP-10.1: Ctrl+Shift+D toggles Dev Tools
1. Press `Ctrl+Shift+D`
2. Open the panel

**Expected:** Dev Tools section appears in the accordion. Press
`Ctrl+Shift+D` again and the section hides.

### TC-CP-10.2: Ctrl+Shift+M toggles Dark Mode
1. Set styling mode to Patina
2. Press `Ctrl+Shift+M`

**Expected:** Dark mode toggles on. Press again to toggle off. Only
works in Patina and Atelier modes — no effect in Today mode.

### TC-CP-10.3: Ctrl+Shift+A toggles Analytics Panel
1. Press `Ctrl+Shift+A`

**Expected:** Analytics Panel opens (or closes if already open). Shows
simulated `digitalData` object and event log.

### TC-CP-10.4: Ctrl+Shift+L toggles Atelier section
1. Press `Ctrl+Shift+L`

**Expected:** Atelier section appears in the panel accordion. Press again
to hide it. This controls the section visibility, not the styling mode.

### TC-CP-10.5: Ctrl+Shift+` toggles Master's Bench
1. Press ``Ctrl+Shift+` ``

**Expected:** Master's Bench section appears in the panel accordion with
experimental patinas (Neon, Nice City, Meridian, Wasteland, Gotham,
Liminal, Expedition 33, Tarnished, TR-808). Press again to hide.

---

## 11. Hidden Sections

### TC-CP-11.1: Atelier section hidden by default
1. Fresh session, open the panel

**Expected:** Atelier section is not visible in the accordion. No indication
it exists until revealed by keyboard shortcut.

### TC-CP-11.2: Master's Bench hidden by default
1. Fresh session, open the panel

**Expected:** Master's Bench section is not visible. Must be revealed via
``Ctrl+Shift+` ``.

### TC-CP-11.3: Dev Tools hidden by default
1. Fresh session, open the panel

**Expected:** Dev Tools section is not visible. Must be revealed via
`Ctrl+Shift+D`.

### TC-CP-11.4: Selecting Atelier patina auto-opens section
1. Reveal the Atelier section (`Ctrl+Shift+L`)
2. Select an Atelier patina (e.g., Galleria)

**Expected:** Atelier section auto-opens to show the selected patina and
any patina-specific settings. Section remains visible.

---

## 12. Dark Mode

### TC-CP-12.1: Panel stays light in dark mode
1. Switch to Patina mode, enable dark mode (`Ctrl+Shift+M`)
2. Open the panel

**Expected:** The site goes dark but the Control Panel itself stays on a
light background. Panel text remains dark-on-light for readability. The
panel is a developer tool and does not follow site dark mode.

### TC-CP-12.2: Panel stays light in isDarkFirst patinas
1. Switch to Neon patina (always-dark)
2. Open the panel

**Expected:** Site renders in Neon's dark palette. Panel remains light
background with dark text. No dark-mode styles leak into the panel.

### TC-CP-12.3: Dark mode badge reflects current state
1. Toggle dark mode on and off
2. Check for a dark mode indicator in the panel

**Expected:** A badge, icon, or label in the panel reflects the current
dark mode state (on/off). Updates immediately on toggle.

---

## 13. Mobile Viewport

### TC-CP-13.1: Panel scrollable on mobile
1. Set Device Preview to mobile (375px)
2. Open the panel

**Expected:** Panel is scrollable. All sections accessible via scroll.
No horizontal overflow or content clipping.

### TC-CP-13.2: Touch targets adequate on mobile
1. On mobile viewport, expand a section
2. Tap individual toggles and radio buttons

**Expected:** All interactive elements are tappable with adequate touch
targets (minimum 44px). No misclicks from cramped spacing.

### TC-CP-13.3: FAB visible on mobile
1. On mobile viewport, check for the FAB

**Expected:** FAB is visible and functional. Tapping it opens and closes
the panel. Does not overlap critical page content.

---

## 14. Edge Cases

### TC-CP-14.1: Empty cart shows Build a Cart button
1. Start with an empty cart on the cart page
2. Open the panel, look at the Cart section

**Expected:** A "Build a Cart" button appears in the cart-related section,
linking to the Cart Builder. Section indicates no cart is loaded.

### TC-CP-14.2: Rapid section toggle clicks
1. Open the panel
2. Click section headers rapidly to open/close multiple sections

**Expected:** Accordion animations complete cleanly. No state leaks where
two sections show as expanded simultaneously (unless multi-expand is
intentional). No visual glitches.

### TC-CP-14.3: Version number visible
1. Open the panel
2. Look for a version indicator

**Expected:** Current version number (e.g., `v1.0.7.9`) is displayed in
the Dev Tools section or panel footer. Matches the version in `App.jsx`,
`index.html`, and `package.json`.

### TC-CP-14.4: First cart load auto-opens Patina View Modes
1. Fresh session with empty cart
2. Load a cart via preset or Cart Builder

**Expected:** On first cart load, the panel auto-opens the Patina View Modes
section to encourage the user to explore styling options.
