# Make Sure It Fits — UAT Test Plan

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.7

Covers the measurement guide flyout/modal for furniture, rugs, lighting, and
other large-format items. Tests link visibility, guide content, interactive
checklist, product image display, oversized item badge, dark mode, and
Atelier patina integration.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `MeasureGuideFlyout.jsx`, `CartItemRow.jsx`, `App.jsx`
**Data:** `measurementGuides.js`
**Settings:** `measureGuide` (bool), `modalDisplay` (`flyout` | `popup`), `stylingMode`

---

## Prerequisites

All tests assume:
- Cart loaded with the **Living Room** Quick Start preset (has sofa, accent chair, rug, lamp)
- `measureGuide` is **enabled** (default `true`)
- `stylingMode` is **polished** (Patina mode)
- Brand: Pottery Barn (unless noted)

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('stylingMode', 'polished')
window.__PATINA.setSetting('measureGuide', true)
window.__PATINA.loadPreset('livingRoom')
```

---

## 1. Link Visibility

### TC-1.1: Links appear on eligible items in Polished mode
1. Load Living Room preset in Polished mode
2. Scroll through cart items

**Expected:** "Make Sure It Fits" link visible on sofa, accent chair, rug, lamp,
and any other eligible items. Link appears in the action row after "Save for Later",
separated by pipe divider.

![Make Sure It Fits link on cart item](screenshots/mg-01-link-on-cart-item.png)

### TC-1.2: Links hidden in Today mode
1. Switch to `stylingMode: 'currentDesign'`
2. Load Living Room preset

**Expected:** No "Make Sure It Fits" or "Measure Guide" links on any items.

### TC-1.3: Links hidden when setting disabled
1. Set `measureGuide: false`
2. Load Living Room preset in Polished mode

**Expected:** No measurement guide links on any items, even eligible ones.

### TC-1.4: Links only on eligible item types
1. Load a preset with mixed items (e.g., Living Room has pillows + furniture)
2. Check each cart item

**Expected:** Links appear only on items with `itemTypeId` in the eligible set
(sofa, diningTable, bedFrame, dresser, accentChair, bookcase, desk, deskChair,
fileCabinet, rug, chandelier, lamp). No links on pillows, candles, throws, or
other small items.

---

## 2. Flyout Mode

### TC-2.1: Opens as right-panel flyout
1. Set `modalDisplay: 'flyout'` (default)
2. Click "Make Sure It Fits" on a sofa

**Expected:** Right-panel flyout slides in with "Make Sure It Fits" header bar.
Content shows guide title, product image, item name, oversized badge, and checklist.

### TC-2.2: Close via X button
1. Open the flyout
2. Click the X close button

**Expected:** Flyout closes, returns to cart view.

### TC-2.3: Flyout respects desktopWidth setting
1. Change `desktopWidth` setting
2. Open flyout

**Expected:** Flyout panel width adjusts per setting.

---

## 3. Popup Mode

### TC-3.1: Opens as centered modal
1. Set `modalDisplay: 'popup'`
2. Click "Make Sure It Fits" on a sofa

**Expected:** Centered modal appears with overlay backdrop. Max-width 32rem,
scrollable at 90vh. Shows same content as flyout mode.

### TC-3.2: Close via X button
1. Open the popup modal
2. Click the X close button

**Expected:** Modal and overlay close, returns to cart view.

### TC-3.3: Close via overlay click
1. Open the popup modal
2. Click the dark overlay behind the modal

**Expected:** Modal closes.

---

## 4. Product Image Display

### TC-4.1: Real product photo renders
1. Load Living Room preset (items have real product images)
2. Open guide for the sofa

**Expected:** 96×96 thumbnail shows the actual product photo. Image is
`object-cover` filling the square container.

![Sofa guide with product image and oversized badge](screenshots/mg-02-sofa-flyout.png)

### TC-4.2: SVG fallback for items without real photos
1. Use Cart Builder to add an item without a registered `imageKey`
2. Open the measure guide

**Expected:** SVG `ProductImage` renders as fallback (colored product illustration).

### TC-4.3: Image has background fill
1. Open any guide

**Expected:** Image container has subtle background: `#f3f4f6` in light mode,
`#1a1714` in dark mode. Prevents flash of empty space while image loads.

---

## 5. Oversized Item Badge

### TC-5.1: Badge shows on White Glove items
1. Open guide for a sofa (WG-only delivery)

**Expected:** "OVERSIZED ITEM — WHITE GLOVE DELIVERY" badge visible below the
product name, with Package icon. Badge uses brand `uiColor` tint.

![Oversized badge on accent chair](screenshots/mg-03-oversized-badge.png)

### TC-5.2: Badge shows on large sizeClass items
1. Open guide for a bookcase (WG or Doorstep, sizeClass: large)

**Expected:** Oversized badge visible — `sizeClass: 'large'` qualifies.

### TC-5.3: No badge on small items
1. Open guide for a lamp (parcel delivery, sizeClass: small)

**Expected:** No oversized badge. Lamp guide shows product name and image only.

![Lamp guide without oversized badge](screenshots/mg-04-lamp-guide.png)

---

## 6. Category-Specific Guides

### TC-6.1: Sofa guide content
1. Open guide for a sofa

**Expected:**
- Title: "Will Your Sofa Fit?"
- Icon: Ruler
- 5 checklist items (doorways, wall length, coffee table, sectional corners, rug)
- Pro tip about removing doors for tight hallways

### TC-6.2: Rug guide content
1. Open guide for a rug

**Expected:**
- Title: "Will Your Rug Anchor the Room?"
- Icon: Move (arrows)
- 4 checklist items (living room, dining room, bedroom, bare floor spacing)
- Pro tip about going bigger

![Rug guide](screenshots/mg-05-rug-guide.png)

### TC-6.3: Chandelier guide content
1. Open guide for a chandelier

**Expected:**
- Title: "Will Your Chandelier Fit?"
- Icon: ArrowUpDown
- 5 checklist items (ceiling height, table distance, fixture width, junction box, vaulted)
- Pro tip about room dimension sizing rule

### TC-6.4: Lamp guide content
1. Open guide for a lamp

**Expected:**
- Title: "Will Your Lamp Fit the Space?"
- Icon: Lamp
- 4 checklist items (surface, height, shade width, outlet)
- Pro tip about reading light positioning

### TC-6.5: File cabinet guide content
1. Add a file cabinet via Cart Builder, open guide

**Expected:**
- Title: "Will Your File Cabinet Fit?"
- Icon: Package
- 5 checklist items (wall space, drawer extension, floor protection, desk height, doorways)
- Pro tip about loaded cabinet weight

### TC-6.6: All 12 item types have guides
1. For each of: sofa, diningTable, bedFrame, dresser, accentChair, bookcase, desk,
   deskChair, fileCabinet, rug, chandelier, lamp
2. Add item to cart, click "Make Sure It Fits"

**Expected:** Each type renders a unique guide with category-specific title,
checklist, and pro tip. No missing or fallback content.

---

## 7. Dimension Parsing

### TC-7.1: Width × Depth parsed from name
1. Add a rug with name containing "72×84" or similar W×D pattern
2. Open guide

**Expected:** Below product name: "Dimensions: 72" W × 84" D"

### TC-7.2: Width-only parsed from name
1. Add an item with name containing a single measurement like `96"`
2. Open guide

**Expected:** Below product name: "Width: 96""

### TC-7.3: No dimensions when name has no numbers
1. Open guide for an item without measurements in the name (e.g., "Buchanan Sofa")

**Expected:** No dimension line shown — just the product name.

---

## 8. Interactive Checklist

### TC-8.1: Toggle single item checked
1. Open any guide
2. Click the first checklist item

**Expected:**
- Icon changes from empty Square to filled CheckSquare
- Text gets strikethrough + 60% opacity
- Detail text hides
- Background tints (light green in light mode, subtle warm in dark)

### TC-8.2: Toggle item unchecked
1. Check an item, then click it again

**Expected:** Item returns to unchecked state — empty Square, full opacity,
detail text reappears, background clears.

### TC-8.3: Multiple items checked independently
1. Check items 1 and 3 (skip 2)

**Expected:** Items 1 and 3 show checked state, item 2 remains unchecked.
Each item toggles independently.

### TC-8.4: All-checked celebration
1. Check every item in the checklist

**Expected:** "All checked — your space is ready." message appears below
the checklist. Brand-tinted background.

![All items checked celebration](screenshots/mg-06-all-checked.png)

### TC-8.5: State resets on close/reopen
1. Check several items, close the flyout
2. Reopen the guide for the same item

**Expected:** All items reset to unchecked. Checklist state is ephemeral.

---

## 9. Dark Mode

### TC-9.1: Polished dark mode
1. Enable dark mode (`Ctrl+Shift+M` or `setSetting('darkMode', true)`)
2. Open a guide for a sofa

**Expected:**
- Dark backgrounds: card `#2e2a27`, page `#1a1714`
- Light text: `#f5f0eb` primary, `#b8a99a` muted
- Warm gold accents: `#d4a574` for checked icons, pro tip, celebration
- Oversized badge uses warm gold tint
- All text passes WCAG 2.1 AA contrast

![Dark mode guide](screenshots/mg-07-dark-mode.png)

### TC-9.2: isDarkFirst Atelier patinas
1. Switch to Neon, Shadows, or Wasteland patina
2. Open guide for any eligible item

**Expected:** Full dark palette active. No white/light backgrounds leaking through.
Fonts inherit patina family.

---

## 10. Brand Variations

### TC-10.1: PB brand (near-black uiColor)
1. Set brand to Pottery Barn
2. Open a guide

**Expected:** Accent elements use PB near-black color. Oversized badge,
checked icons, celebration text all use brand color.

### TC-10.2: WS brand (red uiColor)
1. Set brand to Williams Sonoma
2. Open a guide

**Expected:** Red accent color throughout. Support phone shows 877-812-6235.

### TC-10.3: WE brand
1. Set brand to West Elm
2. Open a guide

**Expected:** WE dark color for accents. Support phone shows 877-812-4235.

---

## 11. Atelier Patina Integration

### TC-11.1: Uppercase casing
1. Switch to Wasteland or Mainframe patina (uppercase casing)
2. Open a guide

**Expected:** Guide title renders in uppercase. Content adapts to patina tone.

### TC-11.2: Patina font family in popup mode
1. Set `modalDisplay: 'popup'` + Broadsheet patina (Cinzel serif)
2. Open a guide

**Expected:** Modal text inherits Broadsheet's serif font family.

### TC-11.3: Patina CTA color
1. Switch to a patina with a custom CTA color (e.g., Neon, Solarpunk)
2. Open a guide

**Expected:** Accent elements (checked icons, celebration, oversized badge)
use the patina's CTA color instead of the brand's uiColor.

---

## 12. Edge Cases

### TC-12.1: Item with no imageKey
1. Create a cart item without a registered imageKey
2. Open the guide

**Expected:** SVG fallback image renders. No broken image or empty space.

### TC-12.2: Item with very long product name
1. Add an item with a long name (e.g., "York Slope Arm Deep Seat Slipcovered Sofa
   in Performance Heathered Basketweave Platinum")
2. Open the guide

**Expected:** Name wraps naturally in the card. No overflow or truncation.

### TC-12.3: Rapid open/close
1. Click "Make Sure It Fits" repeatedly, opening and closing quickly

**Expected:** No state leaks, no stale content. Each open shows fresh
unchecked checklist.

### TC-12.4: Guide for item not in MEASURE_GUIDE_TYPES
1. Attempt to trigger the guide for a candle or pillow (ineligible types)

**Expected:** No "Make Sure It Fits" link appears. If forced programmatically,
component returns `null`.

### TC-12.5: Empty cart
1. Remove all items from cart

**Expected:** No guide links visible. Empty cart landing page shows instead.

---

## 13. Mobile Viewport

### TC-13.1: Flyout on mobile (375px)
1. Set Device Preview to mobile
2. Load Living Room preset, click "Make Sure It Fits"

**Expected:** Flyout renders full-width. Product image and name stack or
compress appropriately. Checklist items are tappable with adequate touch targets.

### TC-13.2: Popup on mobile
1. Set Device Preview to mobile, `modalDisplay: 'popup'`
2. Open a guide

**Expected:** Modal fills viewport width with margins. Scrollable content.
Close button accessible.
