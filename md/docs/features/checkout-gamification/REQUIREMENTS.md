# Checkout Gamification — Requirements

> Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.0

## Overview

A reusable collectibles engine that scatters hidden interactive items across checkout
pages. Each seasonal patina defines its own theme (shape, emoji, colors, copy) while
sharing the same find-and-collect mechanic. All 11 seasonal patinas have gamification
themes with unique SVG shapes, themed confetti, and celebration copy.

---

## Problem

Seasonal patinas should deliver a moment of delight — a real game layered on top of
checkout that rewards exploration without disrupting the purchase flow. Each holiday
gets its own collectible shape and celebration, turning checkout into a discovery
experience.

---

## Architecture: Theme + Engine

### Engine (shared, lives in `src/components/gamification/`)

The engine handles all game state, rendering, and celebration logic. It is
patina-agnostic — it receives a theme config and does the rest.

| Responsibility | Detail |
|---------------|--------|
| Collectible placement | Scatter N items across the current page using predefined anchor zones (margins, corners, between sections, near decorative elements). Positions randomize on page load. |
| Click interaction | Click a collectible → wobble animation → crack/open animation → confetti burst from that point → counter increments. |
| Progress tracking | Persistent counter badge ("3/8 Found") visible on screen. Uses `sessionStorage` so progress resets per visit (not localStorage — this is a per-session game, not a permanent achievement). |
| Celebration | Find all items → full-screen celebration overlay with themed animation + playful toast message. Auto-dismisses after 4 seconds or on click. |
| Reduced motion | Respects `prefers-reduced-motion`: skip animations, items just disappear on click, counter still works. |
| Page awareness | Different items on cart vs. checkout vs. confirmation. Confirmation page may have a bonus "golden" item. |

### Theme (per-patina, defined in a config object)

Each seasonal patina exports a theme config consumed by the engine:

```js
// Example: Egg Hunt theme
{
  id: 'eggHunt',
  collectibleName: 'egg',           // Singular noun for copy
  collectibleNamePlural: 'eggs',    // Plural
  emoji: '🥚',                      // Counter badge emoji
  totalItems: 8,                    // Items scattered across all pages
  distribution: { cart: 4, checkout: 3, confirmation: 1 },
  colors: ['#f5c6d0', '#c8e6c0', '#d0d8f8', '#f8e8b0', '#e0c8f0'],
  darkColors: ['#d4869a', '#88b878', '#9098d0', '#d0c070', '#b898d0'],
  confettiEmoji: ['🐣', '🌸', '✨', '🐰', '🥚'],
  celebrationTitle: 'You Found Them All!',
  celebrationMessage: 'Every egg has been discovered. Happy hunting!',
  celebrationEmoji: '🐣',
  counterLabel: '{found}/{total} Found',
  pageClearedHint: 'Continue placing your order to find all the eggs!',
  sizeMin: 26,
  sizeMax: 34,
  shapeImport: () => import('./shapes/eggs.jsx'),  // Lazy-loaded SVG shapes
}
```

**All 11 themes:**

| Theme | Collectible | Emoji | Confetti | Celebration |
|-------|------------|-------|----------|-------------|
| Egg Hunt | Pastel eggs | 🥚 | 🐣🌸✨🐰🥚 | "You Found Them All!" |
| Mother's Day | Bouquets | 💐 | 💐🌸🌷💝✨ | "Every Bouquet Found!" |
| Spooky Night | Ghosts | 👻 | 👻🎃🦇🕸️✨ | "All Ghosts Found!" |
| Winter Wonderland | Ornaments | 🎄 | 🎄⭐🎁❄️✨ | "Every Ornament Found!" |
| Harvest Table | Harvest treats | 🦃 | 🦃🍂🌽🥧✨ | "Harvest Complete!" |
| Love Letter | Hearts | 💝 | 💝💌🌹💕✨ | "All Hearts Found!" |
| Midnight Toast | Celebrations | 🥂 | 🥂🎆🎇🎉✨ | "Midnight Complete!" |
| Old Glory | Flags | 🇺🇸 | 🇺🇸⭐🦅🎖️✨ | "Every Flag Found!" |
| Dad's Workshop | Ties | 👔 | 👔🔧🪚⚙️✨ | "Every Tie Found!" |
| Fireworks | Stars | 🌟 | 🌟✦⭐✨🎇 | "Every Star Found!" |
| Golden Hour | Tools | 🛠️ | 🛠️🔨⚙️💪✨ | "Every Tool Found!" |

---

## Functional Requirements

### GAM-001: Engine renders collectibles on active gamification patinas
**When** the active patina has a registered gamification theme config
**And** the gamification toggle is enabled in Control Panel
**Then** the engine scatters the configured number of collectibles across the page
**And** each collectible is absolutely positioned in a predefined anchor zone
**And** positions randomize on each page load

### GAM-002: Collectibles are visually themed
**When** collectibles render
**Then** each uses a shape/color from the theme's `shapes` array
**And** colors rotate so adjacent items look different
**And** items are small (24-36px), semi-transparent, and positioned to feel "hidden"
but discoverable (not invisible — tucked in margins, near borders, beside elements)

### GAM-003: Click interaction
**When** a user clicks a collectible
**Then** the item plays the theme's crack/open animation (wobble → crack → disappear)
**And** a small confetti burst emits from the click point using theme emojis
**And** the progress counter increments
**And** the collectible is removed from the page (cannot be clicked twice)

### GAM-004: Progress counter badge
**When** gamification is active
**Then** a small persistent badge renders in a fixed corner position
**Showing** "{emoji} {found}/{total} Found" (e.g., "🥚 3/8 Found")
**And** the badge pulses briefly when the count changes
**And** the badge uses the patina's font and palette

### GAM-005: Celebration on completion
**When** all collectibles across all pages have been found
**Then** a full-screen celebration overlay renders
**With** themed confetti animation + title + message from the theme config
**And** auto-dismisses after 4 seconds or on click/Escape
**And** the counter badge shows a completed state (e.g., "🥚 8/8 Found!")

### GAM-006: Session-scoped progress
**Progress** is stored in `sessionStorage` (key: `patina-gamification-{themeId}`)
**So that** progress persists across page navigation within a session
**But** resets on new browser session (fresh hunt each visit)

### GAM-007: Page-aware distribution
**Each page** (cart, checkout, confirmation) gets a subset of collectibles
**Defined by** the theme's `distribution` object
**So that** users encounter new items as they progress through the funnel
**And** confirmation may have a special "bonus" item

### GAM-008: Control Panel toggle
**Setting:** `gamification` (bool, default: `true` when an eligible patina is active)
**Location:** Control Panel → Shopping Cart section (or conditional Atelier section)
**Behavior:** When off, no collectibles render, no counter badge, no celebration
**Note:** Only visible when the active patina has a gamification theme

### GAM-009: Reduced motion support
**When** `prefers-reduced-motion: reduce` is active
**Then** collectibles appear without entrance animations
**And** clicking removes them instantly (no wobble/crack/confetti)
**And** the counter and celebration still function (text-only celebration, no particles)

### GAM-010: No checkout disruption
**Collectibles** must never overlap or interfere with:
- Form inputs, buttons, or CTAs
- Modal overlays or flyouts
- Order summary pricing
- Any text the user needs to read

**Positioned only** in safe zones: page margins, decorative whitespace, between
delivery groups, near product images, beside section borders.

---

## Non-Requirements (explicitly out of scope)

- **Sounds:** No audio on find (can be added later via theme config `sounds: true`)
- **Leaderboard or sharing:** No social mechanics
- **Cross-session persistence:** No localStorage — fresh hunt each visit
- **Non-seasonal patinas:** Only patinas with a registered theme get gamification
- **Multiple simultaneous themes:** Only one theme active at a time (the current patina's)
- **Server-side anything:** Fully client-side, no API calls

---

## Files

| File | Purpose |
|------|---------|
| `src/components/gamification/CollectiblesEngine.jsx` | Main engine: placement, progress, lazy shape loading, celebration |
| `src/components/gamification/CollectibleItem.jsx` | Individual collectible: SVG render, click animation, confetti burst |
| `src/components/gamification/CounterBadge.jsx` | Fixed-position progress badge with pulse and page-cleared hint |
| `src/components/gamification/CelebrationOverlay.jsx` | Full-screen completion celebration with confetti rain |
| `src/components/gamification/themes.js` | Theme registry: 11 theme configs mapping patina IDs to collectibles |
| `src/components/gamification/shapes/*.jsx` | 11 shape modules (eggs, bouquets, ghosts, ornaments, turkeys, hearts, champagne, flags, ties, sparklers, tools) — each exports SHAPES array, optional Wrapper, ariaLabel, heightRatio |
| `src/App.jsx` | Setting default, pass gamification props |
| `src/components/controls/ControlPanel.jsx` | Toggle (visible only when active patina has a theme) |
| `src/styles/index.css` | Keyframes: wobble, crack, confetti burst, celebration rain |

---

## Control Panel

| Setting | Type | Default | Visible When |
|---------|------|---------|-------------|
| `gamification` | bool | `true` | Active patina has a registered theme |

---

## Acceptance Criteria

1. Load Egg Hunt patina → 4 pastel eggs visible on cart page, hidden in margins/borders
2. Click an egg → wobble + crack + confetti burst → counter updates from 0/8 to 1/8
3. Navigate to checkout → 3 new eggs visible → find them → counter reaches 7/8
4. Navigate to confirmation → 1 final egg → find it → celebration overlay fires
5. Refresh page → counter resets to 0/8 (sessionStorage cleared)
6. Toggle gamification off → no eggs, no counter, no celebration
7. Switch to a non-gamified patina (e.g., Patina) → no gamification UI
8. `prefers-reduced-motion` → eggs visible but no animations on find
