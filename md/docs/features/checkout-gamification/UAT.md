# Checkout Gamification — UAT Test Plan

> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.0

Hidden collectible items scattered across checkout pages on seasonal patinas.
Find all 8 per theme for a celebration overlay. Progress tracked in sessionStorage.
11 seasonal themes, each with unique SVG shapes, confetti, and copy.

**Components:** `CollectiblesEngine.jsx`, `CollectibleItem.jsx`, `CounterBadge.jsx`, `CelebrationOverlay.jsx`
**Data:** `themes.js` (theme registry), `shapes/*.jsx` (11 shape modules)
**Settings:** `gamification` (bool, default: true)

---

## Prerequisites

All tests assume:
- A seasonal patina is active (Egg Hunt, Mother's Day, Spooky Night, etc.)
- `gamification` is **enabled** in Control Panel → Shopping Cart
- Cart has items (use any Quick Start preset)
- Brand: Pottery Barn (unless noted)

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('stylingMode', 'eggHunt')
window.__PATINA.setSetting('gamification', true)
window.__PATINA.goTo('cart')
```

---

## Theme Registry

| Patina | Theme ID | Collectible | Emoji | Shape File |
|--------|----------|-------------|-------|------------|
| Egg Hunt | `eggHunt` | eggs | 🥚 | `eggs.jsx` |
| Mother's Day | `mothersday` | bouquets | 💐 | `bouquets.jsx` |
| Spooky Night | `spookyNight` | ghosts | 👻 | `ghosts.jsx` |
| Winter Wonderland | `winterWonderland` | ornaments | 🎄 | `ornaments.jsx` |
| Harvest Table | `harvestTable` | harvest treats | 🦃 | `turkeys.jsx` |
| Love Letter | `loveLetter` | hearts | 💝 | `hearts.jsx` |
| Midnight Toast | `midnightToast` | celebrations | 🥂 | `champagne.jsx` |
| Old Glory | `oldGlory` | flags | 🇺🇸 | `flags.jsx` |
| Dad's Workshop | `dadsWorkshop` | ties | 👔 | `ties.jsx` |
| Fireworks | `fireworks` | stars | 🌟 | `sparklers.jsx` |
| Golden Hour | `goldenHour` | tools | 🛠️ | `tools.jsx` |

All themes use the same distribution: **4 on cart, 3 on checkout, 1 on confirmation** (8 total).

---

## 1. Toggle & Activation

### TC-1.1: Gamification active on seasonal patinas
1. Set styling mode to `eggHunt`
2. Enable `gamification` toggle
3. Navigate to cart page with items

**Expected:** Collectible items (eggs) visible on the page. Counter badge in bottom-left corner showing "🥚 0/8 Found".

### TC-1.2: Gamification hidden when toggle is off
1. Set styling mode to `eggHunt`
2. Disable `gamification` toggle
3. Navigate to cart page

**Expected:** No collectibles visible. No counter badge.

### TC-1.3: Gamification hidden on non-seasonal patinas
1. Set styling mode to `galleria` (no gamification theme)
2. Enable `gamification` toggle
3. Navigate to cart page

**Expected:** No collectibles visible. No counter badge. The `gamification` toggle itself is hidden from the Control Panel when the active patina has no theme.

### TC-1.4: Toggle only appears for seasonal patinas
1. Set styling mode to `currentDesign`
2. Open Control Panel → Shopping Cart section

**Expected:** No "Gamification" toggle visible in the section.

3. Switch to `eggHunt`

**Expected:** "Gamification" toggle appears.

---

## 2. Collectible Distribution

### TC-2.1: Cart page has 4 collectibles
1. Set `eggHunt` + gamification on
2. Navigate to cart page
3. Count visible egg shapes

**Expected:** 4 eggs scattered at different absolute positions. Each is a unique SVG variant (zigzag, polka dot, stripes, wave) in different colors from the theme palette.

### TC-2.2: Checkout page has 3 collectibles
1. Proceed to checkout (or `window.__PATINA.goTo('checkout')`)
2. Count visible collectibles

**Expected:** 3 collectibles visible on the checkout page.

### TC-2.3: Confirmation page has 1 collectible
1. Proceed to confirmation (or `window.__PATINA.goToConfirmation()`)
2. Count visible collectibles

**Expected:** 1 collectible visible on the confirmation page.

### TC-2.4: Furniture checkout counts as checkout
1. Load a White Glove preset, set to Patina + `eggHunt`
2. Navigate to furniture checkout

**Expected:** 3 collectibles appear (mapped from `furnitureCheckout` → `checkout` internally).

---

## 3. Find Interaction

### TC-3.1: Click to find
1. Click on a visible collectible

**Expected:** Wobble animation → crack/shrink → confetti burst (themed emoji: 🐣🌸✨🐰🥚 for Egg Hunt) → collectible disappears. Counter badge updates from "0/8" to "1/8".

### TC-3.2: Keyboard activation
1. Tab to a collectible (it has `tabIndex={0}` and `role="button"`)
2. Press Enter or Space

**Expected:** Same find animation and counter update as mouse click.

### TC-3.3: Counter badge pulses on find
1. Find a collectible

**Expected:** Counter badge in bottom-left briefly pulses (scale animation) when the count increments.

### TC-3.4: Prefers-reduced-motion
1. Enable "Reduce motion" in OS accessibility settings
2. Click a collectible

**Expected:** No wobble or confetti animation. Collectible disappears immediately. Counter still updates.

---

## 4. Progress Persistence

### TC-4.1: Progress survives page navigation
1. Find 2 eggs on the cart page
2. Navigate to checkout
3. Navigate back to cart

**Expected:** The 2 previously found eggs are gone (not re-rendered). Counter still shows "2/8 Found".

### TC-4.2: Progress stored in sessionStorage
1. Find 3 eggs
2. Open browser DevTools → Application → Session Storage

**Expected:** Key `patina-gamification-eggHunt` exists with a JSON object mapping found item IDs to `true`.

### TC-4.3: Progress resets on new session
1. Find some eggs
2. Close and reopen the browser tab

**Expected:** Progress resets — all 8 eggs are back. Counter shows "0/8 Found". (sessionStorage clears on tab close.)

### TC-4.4: Progress is per-theme
1. Find 3 eggs in Egg Hunt
2. Switch to `spookyNight`

**Expected:** Ghost counter shows "0/8 Found" — separate progress. Switch back to `eggHunt` — egg counter still shows "3/8".

---

## 5. Page Cleared Hint

### TC-5.1: Hint appears when page cleared
1. Find all 4 eggs on the cart page (without finding any on other pages)

**Expected:** After a 1.2s delay, a hint bubble appears below the counter badge: "Continue placing your order to find all the eggs!" Hint auto-dismisses after 5 seconds.

### TC-5.2: Hint re-shows on badge click
1. Clear all eggs on cart page (hint appeared and dismissed)
2. Click the counter badge

**Expected:** Hint re-appears for 5 seconds.

### TC-5.3: No hint when hunt is complete
1. Find all 8 eggs across all pages

**Expected:** No page-cleared hint appears — the celebration overlay fires instead.

---

## 6. Celebration Overlay

### TC-6.1: Celebration fires when all found
1. Find all 8 collectibles across cart, checkout, and confirmation

**Expected:** After the last collectible's confetti burst (600ms delay), a full-screen celebration overlay appears:
- Semi-transparent backdrop with blur
- Confetti rain (40 themed emoji particles falling)
- Center card with: theme emoji (🐣), title ("You Found Them All!"), message ("Every egg has been discovered. Happy hunting!")
- Auto-dismisses after 4 seconds

### TC-6.2: Dismiss on click
1. Trigger celebration overlay
2. Click anywhere on the overlay

**Expected:** Overlay dismisses immediately.

### TC-6.3: Dismiss on Escape
1. Trigger celebration overlay
2. Press Escape

**Expected:** Overlay dismisses immediately.

### TC-6.4: Celebration only fires once
1. Find all 8 collectibles (celebration plays)
2. Navigate to another page and back

**Expected:** Celebration does not replay. Counter shows "8/8 Found!" with a 🎉.

### TC-6.5: Reduced motion — no confetti rain
1. Enable "Reduce motion" in OS settings
2. Find all 8 collectibles

**Expected:** Celebration overlay appears with center card but no confetti particles. Still auto-dismisses after 4 seconds.

---

## 7. Dark Mode

### TC-7.1: Dark palette colors
1. Set `eggHunt` + enable dark mode (Ctrl+Shift+M)
2. Navigate to cart

**Expected:** Collectibles use `darkColors` palette from the theme (more saturated variants). Counter badge has dark background (`rgba(36, 32, 40, 0.92)`), light text.

### TC-7.2: Celebration overlay in dark mode
1. Find all 8 in dark mode

**Expected:** Overlay backdrop is dark (`rgba(26, 21, 32, 0.85)`). Center card has dark surface. Text is light. Contrast is readable.

---

## 8. Multi-Theme Verification

### TC-8.1: Each theme renders its own shapes
Test each seasonal patina and verify the collectible shapes match the theme:

| Patina | Expected Shape |
|--------|---------------|
| Egg Hunt | Decorated eggs (4 patterns: zigzag, polka dot, stripes, wave) with grass tufts |
| Mother's Day | Flower bouquets (4 arrangements) |
| Spooky Night | Ghosts (4 expression variants) |
| Winter Wonderland | Ornaments (4 designs) |
| Harvest Table | Harvest items (pumpkin, corn, pie, turkey) |
| Love Letter | Hearts (4 decorative patterns) |
| Midnight Toast | Champagne flutes (4 designs) |
| Old Glory | Flags (4 variants) |
| Dad's Workshop | Ties (4 patterns) |
| Fireworks | Stars/sparklers (4 designs) |
| Golden Hour | Tools (4 variants) |

### TC-8.2: Confetti emoji matches theme
1. Find a collectible in each theme

**Expected:** Confetti burst uses theme-specific emoji (not generic sparkles). E.g., Spooky Night uses 👻🎃🦇🕸️✨.

### TC-8.3: Celebration copy matches theme
1. Find all 8 in Spooky Night

**Expected:** Title: "All Ghosts Found!" / Message: "You braved the shadows and found them all. No spirit escapes you!" / Emoji: 👻

---

## 9. Position & Layout

### TC-9.1: Collectibles don't overlap CTAs
1. Navigate through cart, checkout, and confirmation
2. Check that collectibles are positioned at page margins (left/right edges)

**Expected:** Collectibles are in pre-defined anchor zones that avoid checkout buttons, form fields, and critical content. They use absolute positioning with slight random jitter.

### TC-9.2: Positions are deterministic per theme
1. Set `eggHunt`, navigate to cart, note positions
2. Reload the page

**Expected:** Eggs appear in the same general zones (seeded shuffle from theme ID + page name). Slight jitter may vary, but zones are consistent.

### TC-9.3: Counter badge doesn't overlap chat FAB
1. Enable both gamification and chat widget
2. Navigate to cart

**Expected:** Counter badge (bottom-left, `z-index: 50`) and chat FAB (bottom-right) don't overlap.

---

## 10. Edge Cases

### TC-10.1: Empty cart — no collectibles
1. Navigate to cart with zero items

**Expected:** Empty cart landing page renders. No collectibles or counter badge visible (engine only renders when a themed patina is active and cart has items).

### TC-10.2: Switch themes mid-hunt
1. Find 3 eggs in Egg Hunt
2. Switch to Spooky Night
3. Find 2 ghosts
4. Switch back to Egg Hunt

**Expected:** Egg progress preserved at 3/8. Ghost progress at 2/8. Each theme's sessionStorage key is independent.

### TC-10.3: Gamification with mobile viewport
1. Set Device Preview to mobile (375px)
2. Enable gamification on a seasonal patina

**Expected:** Collectibles still appear but may overlap more in narrow viewports. Counter badge stays in bottom-left. Not a critical path — gamification is a desktop-first delight feature.
