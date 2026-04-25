# Dark Mode

## Description

Patina supports a full dark mode implementation that transforms the entire checkout
experience -- every page, modal, flyout, and overlay -- into a warm dark palette. Dark mode
is available as an opt-in toggle in Patina and Galleria modes, and is always active in 9
"isDarkFirst" patinas (Neon, Nice City, Shadows, Mainframe, Wasteland, Gotham, Cast Iron,
Tarnished, TR-808).

The implementation uses runtime CSS injection via `<style>` tags inside wrapper classes
(`.patina-dark`, `.galleria-dark`, etc.) rather than a build-time theme. This approach
lets dark mode coexist with Tailwind's utility-first system without requiring a parallel
set of class names for every component.

An engineering reference doc exists at `docs/engineering/DARK-MODE-AND-LIGHT-MODE.md`. This
feature doc covers the user-facing requirements and testable behavior.

## Requirements

### Toggle and Activation

1. Dark mode toggles via Ctrl+Shift+M keyboard shortcut.
2. The toggle only works in styling modes that support dark mode (Patina, Galleria, and all
   Atelier patinas).
3. isDarkFirst patinas automatically activate dark mode when selected. The user's manual
   toggle state is overridden.
4. When switching away from an isDarkFirst patina to a light-default patina, dark mode
   resets to the patina's default (off for Patina/Galleria, on for isDarkFirst).
5. The `darkMode` setting in `DEFAULT_SETTINGS` defaults to `false`.

### Palette -- Patina Dark (`.patina-dark`)

6. Page canvas: `#1a1714` (warm near-black).
7. Card surfaces: `#242120`.
8. Elevated surfaces: `#2e2a27`.
9. Primary text: `#f5f0eb` (13.2:1 contrast on canvas).
10. Secondary text: `#c4bcb4`.
11. Muted text: `#8a827b` (decorative/disabled only -- fails body text contrast).
12. Borders: `#3a3533` (primary), `#2e2a27` (subtle).

### Palette -- Galleria Dark (`.galleria-dark`)

13. Page canvas: `#0a0a0a` (cool near-black).
14. Card surfaces: `#141414`.
15. Text hierarchy: `#f0f0f0` > `#d0d0d0` > `#b0b0b0` > `#909090`.
16. Borders: `#2a2a2a`.

### CSS Override Strategy

17. Dark mode CSS is injected at runtime as a `<style>` tag inside the wrapper class.
18. Tailwind gray utilities are overridden with `!important`: `text-gray-900` becomes
    `#f5f0eb`, `bg-white` becomes `#242120`, etc.
19. Border utilities are remapped: `border-gray-200` becomes `#3a3533`.
20. Hover states are adapted: `hover:bg-gray-50` becomes `#2e2a27`.
21. Input fields get dark backgrounds (`#1e1b18`), dark borders, and light text.
22. Placeholder text uses `#7a726b`.
23. Radio buttons and checkboxes get `accent-color: #b8a99a`.
24. Brand logo SVGs are inverted via CSS filter: `filter: invert(1) brightness(0.9) sepia(0.1)`.

### Brand Color Adaptation

25. `getDarkBrandColor(brandId)` returns two adapted colors per brand: `ui` (borders,
    decorative) and `cta` (buttons, needs white text contrast).
26. Near-black brand colors (PB `#111827`, WE `#212121`) become invisible on dark backgrounds
    and must be replaced with warm complementary tones.
27. Components use `DS.darkColors.brandUi` and `DS.darkColors.brandCta` instead of
    `brand.uiColor` when `DS.isDark` is true.
28. CTA text color is provided via `DS.darkColors.brandCtaText` to ensure contrast on
    the adapted CTA background.

### Color Category Overrides

29. Sale/promo reds: `text-red-600` becomes `#f87171` or `#fca5a5` for visibility.
30. Links: `text-blue-600` becomes `#93c5fd` (light sky blue).
31. Amber/promotional: `text-amber-700` becomes `#ffe566` (bumblebee yellow).
32. Sky/informational: `text-sky-500` becomes `#7dd3fc`.
33. Strikethrough prices: `line-through` text uses `#7a726b`.

### WCAG Compliance

34. All dark mode text/background pairings must meet WCAG 2.1 AA (4.5:1 for body text).
35. Target 5:1 minimum for body text (stricter than AA floor).
36. Light font weights (200, 300) require 7:1 minimum contrast.
37. `text-gray-400` on dark surfaces maps to `#a09890` (4.5:1) -- use sparingly.
38. Never use `text-red-600` (`#dc2626`, 3.2:1 on dark) -- use `#ff6b6b` (5.1:1) instead.

### Every Surface Must Match

39. All modals, popups, flyouts, banners, tooltips, error messages, empty states, and
    confirmation dialogs must render with dark backgrounds when dark mode is active.
40. No white modals on dark pages. No system-font modals in patinas with custom fonts.
41. Components check `DS?.isDark` and apply dark palette conditionally.

### isDarkFirst Patina Checklist

42. Layout component dark palettes must use LIGHT text (never dark text on dark surfaces).
43. `darkModeCss.js` must have CSS selectors for each isDarkFirst patina.
44. For gradient-based patinas (Nice City): `darkColors.pageBg`, `bg-gray-50` wrapper,
    and `DS.page.bgColor` must ALL be `'transparent'` to preserve the gradient.
45. `SiteChrome.jsx` light mode background must be transparent for gradient patinas.

## Setting Keys

| Key | Default | Values | Purpose |
|-----|---------|--------|---------|
| `darkMode` | `false` | bool | Dark mode toggle (Patina/Galleria opt-in) |

## Copy Keys

No dedicated dark mode copy keys. All copy uses the same `getPatinaCopy()` system regardless
of light/dark state.

## Screen IDs

No dedicated screen IDs. Dark mode is a visual state, not a distinct screen.

## Mobile Notes

- Dark mode works identically on mobile viewports and in Device Preview.
- All dark mode CSS overrides apply regardless of viewport width.
- The hamburger menu overlay inherits dark palette when active.

## Technical Notes

- **Source files**: `src/utils/darkModeCss.js`, `src/utils/ds.js` (DARK_PALETTE,
  getDarkBrandColor, isDark/isDarkFirst logic)
- **CSS injection**: `DARK_MODE_CSS` and `LIGHT_MODE_CSS` are template literals exported from
  `darkModeCss.js`, injected as `<style>` tags by `App.jsx`.
- **Wrapper classes**: `.patina-dark` for Patina, `.galleria-dark` for Galleria, plus
  per-patina classes (`.neon`, `.nice-city`, `.shadows`, etc.) for isDarkFirst patinas.
- **DS integration**: `createDS(mode, { darkMode })` sets `DS.isDark`, `DS.darkColors`,
  and adapts all token values based on the dark mode state.
- **9 isDarkFirst patinas**: Neon, Nice City, Shadows, Mainframe, Wasteland, Gotham,
  Cast Iron, Tarnished, TR-808.
- **Engineering reference**: `docs/engineering/DARK-MODE-AND-LIGHT-MODE.md` covers
  implementation details, palette math, and the three-layer background transparency chain.
