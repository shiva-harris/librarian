# UAT: Split-Screen A/B Comparison


> Feature: split-screen-comparison | Version: v1.0.7.9 | Created: 2026-03-29

Covers the dual-iframe split-screen mode for side-by-side checkout comparison,
the draggable divider, per-pane configuration, cart/page synchronization, and
responsive behavior.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `SplitScreenContainer.jsx`, `ControlPanel.jsx`, `App.jsx`
**Settings:** `splitScreen` (bool, default: false)

---

## Prerequisites

All tests assume:
- Desktop viewport (minimum 1024px wide)
- Cart has items (use any Quick Start preset)
- Default brand: Pottery Barn unless noted

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('splitScreen', true)
```

**Keyboard shortcut:** `Ctrl+Shift+S` to toggle split-screen

---

## 1. Activation

### TC-1.1: Activate via Control Panel
**Steps:**
1. Open Control Panel
2. Find "Split-Screen Comparison" toggle in the Comparison section
3. Enable it

**Expected:**
- Main app area splits into two panes separated by a vertical divider
- Left pane shows the current configuration
- Right pane defaults to the "opposite" configuration (if left is Patina, right is Today)
- Both panes render the same page

### TC-1.2: Activate via keyboard shortcut
**Steps:**
1. Press `Ctrl+Shift+S`

**Expected:** Split-screen mode activates immediately. Same behavior as
the Control Panel toggle.

### TC-1.3: Deactivate returns to single pane
**Steps:**
1. Activate split-screen
2. Toggle it off (Control Panel or `Ctrl+Shift+S`)

**Expected:**
- Returns to single-pane mode
- Left pane's configuration becomes the active configuration
- No visual artifacts from the split

---

## 2. Default Configuration

### TC-2.1: Opposite styling mode on right
**Steps:**
1. Set Patina mode
2. Activate split-screen

**Expected:**
- Left pane: Patina
- Right pane: Today (the opposite)

### TC-2.2: Same brand on both panes
**Steps:**
1. Set brand to West Elm
2. Activate split-screen

**Expected:** Both panes show West Elm. Same brand for fair comparison.

### TC-2.3: Light vs dark default
**Steps:**
1. Enable dark mode in Patina
2. Activate split-screen

**Expected:**
- Left pane: Patina dark
- Right pane: defaults to Patina light (or Today light) -- the opposite
  of the dark configuration

---

## 3. Pane Labels

### TC-3.1: Labels show active configuration
**Steps:**
1. Activate split-screen

**Expected:**
- Each pane has a floating label at top-center
- Format: "{Mode} . {Brand} . {Light/Dark}"
- Example: "Patina . Pottery Barn . Light" vs "Today . Pottery Barn . Light"
- Semi-transparent background

### TC-3.2: Labels are dismissible
**Steps:**
1. Activate split-screen, observe labels
2. Click the X on a pane label

**Expected:** Label hides. Does not reappear until split-screen is reactivated.

---

## 4. Draggable Divider

### TC-4.1: Default 50/50 split
**Steps:**
1. Activate split-screen

**Expected:** Both panes have equal width (50/50 split). Divider centered.

### TC-4.2: Drag to resize
**Steps:**
1. Click and drag the divider to the right

**Expected:**
- Left pane grows, right pane shrinks
- Both panes re-render at new widths
- Smooth drag experience

### TC-4.3: Double-click resets to 50/50
**Steps:**
1. Drag divider to an uneven position
2. Double-click the divider

**Expected:** Panes snap back to 50/50 split.

### TC-4.4: Minimum pane width (375px)
**Steps:**
1. Drag the divider as far right as possible

**Expected:** Right pane cannot shrink below 375px. Divider stops at the
minimum width. Same constraint applies to the left pane.

### TC-4.5: Divider styling
**Steps:**
1. Observe the divider in light mode and dark mode

**Expected:**
- 2px vertical line
- Gray-300 in light mode, #4a4543 in dark mode
- Subtle drag handle (three horizontal lines) centered on the divider

---

## 5. Per-Pane Configuration

### TC-5.1: Configure Left / Configure Right toggle
**Steps:**
1. Activate split-screen
2. Open Control Panel
3. Find "Configure: Left / Right" radio

**Expected:** Radio toggle determines which pane receives setting changes.
Default: Left.

### TC-5.2: Change left pane's mode
**Steps:**
1. Select "Configure: Left"
2. Change styling mode to Patina

**Expected:** Only the left pane updates to Patina. Right pane unchanged.

### TC-5.3: Change right pane's brand
**Steps:**
1. Select "Configure: Right"
2. Change brand to Williams Sonoma

**Expected:** Only the right pane updates to WS. Left pane keeps its brand.

### TC-5.4: Quick-swap button
**Steps:**
1. Configure left and right with different settings
2. Click the Quick-swap button (if present in Control Panel)

**Expected:** Left and right configurations swap. What was on the left is
now on the right and vice versa.

---

## 6. Cart Synchronization

### TC-6.1: Cart shared between panes
**Steps:**
1. Activate split-screen
2. Observe cart in both panes

**Expected:** Both panes show the same cart items. Cart state is shared.

### TC-6.2: Cart change in one pane reflects in both
**Steps:**
1. In one pane, remove an item or change quantity

**Expected:** The change reflects in both panes via `postMessage` sync.
Both panes always show the same cart contents.

---

## 7. Page Synchronization

### TC-7.1: Navigation syncs between panes
**Steps:**
1. In the left pane, navigate from cart to checkout

**Expected:** Right pane also navigates to checkout. Both panes always
show the same page.

### TC-7.2: Both panes show same page after sync
**Steps:**
1. Verify both panes are on the cart page
2. Click "Proceed to Checkout" in either pane

**Expected:** Both panes navigate to checkout simultaneously.

---

## 8. Use Cases

### TC-8.1: Styling mode comparison
**Steps:**
1. Set left to Today, right to Patina
2. Navigate to checkout in both

**Expected:** Side-by-side comparison of the same checkout with Today vs
Patina styling. Same cart, same brand.

### TC-8.2: Brand comparison
**Steps:**
1. Set left to Pottery Barn, right to West Elm
2. Same styling mode on both

**Expected:** Side-by-side brand comparison. Brand-specific colors, fonts,
logos, and navigation visible in each pane.

### TC-8.3: Light vs dark comparison
**Steps:**
1. Set left to Patina light, right to Patina dark

**Expected:** Direct light/dark comparison of the same checkout experience.

---

## 9. Responsive Behavior

### TC-9.1: Desktop only (1024px minimum)
**Steps:**
1. Set viewport to 1024px or wider
2. Activate split-screen

**Expected:** Split-screen activates normally.

### TC-9.2: Hidden on narrow viewports
**Steps:**
1. Set viewport to less than 1024px
2. Look for split-screen toggle in Control Panel

**Expected:** Toggle is hidden or disabled. Tooltip: "Split-screen requires
a wider viewport."

### TC-9.3: Auto-exit on resize below 1024px
**Steps:**
1. Activate split-screen at a wide viewport
2. Resize the browser window below 1024px

**Expected:** Split-screen mode automatically deactivates. Returns to
single-pane mode with the left pane's configuration.

---

## 10. Edge Cases

### TC-10.1: Split-screen with empty cart
**Steps:**
1. Clear the cart (no items)
2. Activate split-screen

**Expected:** Both panes show the empty cart landing page. No crash.

### TC-10.2: Split-screen with modals
**Steps:**
1. Activate split-screen
2. Open a modal in one pane (e.g., address book)

**Expected:** Modal opens in that pane only. Other pane is not affected.

### TC-10.3: Control Panel visibility in split-screen
**Steps:**
1. Activate split-screen
2. Open Control Panel

**Expected:** Control Panel is accessible and the "Configure: Left / Right"
radio is visible. Panel may overlay both panes or sit alongside.

### TC-10.4: Exit preserves left pane state
**Steps:**
1. Configure left pane with specific settings (e.g., WE + Patina + dark)
2. Exit split-screen

**Expected:** Single-pane mode uses the left pane's exact configuration.
Nothing lost.
