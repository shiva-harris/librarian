# Split-Screen A/B Comparison — Requirements


> Created: 2026-03-20 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Side-by-side rendering of two checkout configurations
**Status:** Partially implemented (SplitScreenContainer.jsx exists but is not wired into the app — no DEFAULT_SETTINGS entry, no import from App.jsx)
**Date:** Mar 20, 2026

---

## Overview

During demos and design reviews, the most powerful moment is showing the SAME
checkout with two different configurations side by side. "Here's Today.
Here's Patina. Same cart, same customer, same brand — look at the difference."

Today, switching between configurations requires toggling settings in the Control
Panel one at a time. The audience sees a before/after sequence but never both
simultaneously. Split-screen mode renders the app twice — left and right — each
with its own configuration, so the comparison is immediate and visceral.

## Use Cases

### UC1: Styling Mode Comparison
- Left: Today / Right: Patina
- Same cart, same brand, same page
- Demonstrates the visual and tonal transformation

### UC2: Brand Comparison
- Left: Pottery Barn / Right: West Elm
- Same cart contents, same styling mode
- Demonstrates brand-native identity system

### UC3: Feature A/B Testing
- Left: Standard address cards / Right: A/B single-address card
- Left: Split payment off / Right: Split payment on
- Left: Rush shipping visible / Right: Rush shipping hidden

### UC4: Light vs Dark Mode
- Left: Patina light / Right: Patina dark
- Same brand, same cart
- Demonstrates the full dark mode treatment

### UC5: Desktop vs Mobile
- Left: Desktop viewport / Right: Mobile (375px) viewport
- Same configuration otherwise
- Demonstrates responsive behavior

## Requirements

### R1: Split-Screen Container

**R1.1** When split-screen mode is activated, the main app area divides into
two panes separated by a vertical divider

**R1.2** Each pane renders the Patina app independently — its own React tree
or iframe with its own state

**R1.3** A draggable divider allows resizing the panes (default: 50/50)

**R1.4** Each pane has a small configuration label at the top showing its
active settings (e.g., "Patina · PB · Light" vs "Today · PB · Light")

### R2: Configuration per Pane

**R2.1** Each pane has its own independent settings:
- Styling mode (Today / Patina)
- Brand
- Dark mode
- Any other Control Panel setting

**R2.2** A "Configure Left" / "Configure Right" toggle in the Control Panel
determines which pane settings changes apply to

**R2.3** Both panes share the SAME cart contents — modifications to the cart
in either pane reflect in both (cart state is shared, display state is independent)

### R3: Implementation Approach

**R3.1** Use two `<iframe>` elements pointing to the same `/patina/` URL with
different query parameters for configuration

**R3.2** Each iframe receives its configuration via URL parameters:
```
/patina/?stylingMode=polished&brandId=pottery-barn&darkMode=false
/patina/?stylingMode=currentDesign&brandId=pottery-barn&darkMode=false
```

**R3.3** The URL parameter system (already implemented in `urlParams.js`)
handles the initial configuration. The iframes are independent apps.

**R3.4** Cart synchronization: when an item is added/removed in one pane,
use `postMessage` to sync the cart state to the other pane

**R3.5** Page navigation: when one pane navigates (cart → checkout), the
other pane follows. Both panes always show the same page.

### R4: Activation

**R4.1** Split-screen mode is activated via:
- Control Panel: "Split-Screen Comparison" toggle in a new "Comparison" section
- Keyboard shortcut: `Ctrl+Shift+S`

**R4.2** When activated, the current configuration becomes the LEFT pane.
The RIGHT pane defaults to the "opposite" configuration:
- If left is Patina → right defaults to Today
- If left is light → right defaults to dark
- If left is PB → right stays PB (same brand for fair comparison)

**R4.3** Exiting split-screen returns to single-pane mode with the LEFT
pane's configuration

### R5: Divider UX

**R5.1** Vertical divider with a subtle drag handle (three horizontal lines)

**R5.2** Divider is draggable — click and drag to resize panes

**R5.3** Double-click the divider to reset to 50/50

**R5.4** Minimum pane width: 375px (so mobile layouts are always testable)

**R5.5** Divider styling: 2px line, gray-300 in light mode, #4a4543 in dark

### R6: Pane Labels

**R6.1** Each pane shows a floating label at the top-center:
- Format: "{Mode} · {Brand} · {Light/Dark}"
- Example: "Patina · Pottery Barn · Light"
- Semi-transparent background so it doesn't obscure content
- Dismissible (click X to hide)

**R6.2** Labels help the audience understand what they're comparing at a glance

### R7: Responsive Behavior

**R7.1** Split-screen is desktop-only (minimum viewport: 1024px)

**R7.2** On viewports under 1024px, the toggle is hidden / disabled with a
tooltip: "Split-screen requires a wider viewport"

**R7.3** If the viewport is resized below 1024px while split-screen is active,
automatically exit split-screen mode

## Settings

| Key | Type | Default | Section |
|-----|------|---------|---------|
| `splitScreen` | boolean | false | Comparison (new section) |

## Control Panel Location

New "Comparison" section at the bottom of the Control Panel, after Debug Tools:
- Split-Screen toggle
- "Configure: Left / Right" radio
- Quick-swap button (swaps left and right configurations)

## Out of Scope

- More than 2 panes (no triple-split)
- Recording/exporting the comparison as an image or video
- Syncing scroll position between panes (nice-to-have, not required)
- Mobile split-screen (viewport too narrow)
