# DARK-MODE-AND-LIGHT-MODE.md — Implementation Guide

> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5

## Current version: v0.9.99.68 | Last updated: Mar 20, 2026

> How dark mode works. What to do when adding it to a new component.
> Color palettes, brand adaptation, component patterns, WCAG compliance.
>
> See also: [ARCHITECTURE.md](ARCHITECTURE.md) for DS token architecture,
> [ACCESSIBILITY.md](ACCESSIBILITY.md) for color contrast requirements.

---

## 1. Overview

Dark mode is **Patina-only**. Today is always light. No plan to
change this -- dark versions of those modes would feel cold and generic. Patina's
warm aesthetic is what makes the dark palette work.

**Toggle:** Control Panel (General Layout section) or `Ctrl+Shift+M`.

Sets `settings.darkMode` in App.jsx. Switching away from Patina leaves the flag in
state but `createDS()` ignores it for non-Patina modes.

---

## 2. How It Works

Runtime CSS injection, not Tailwind `dark:`. Here's why and how.

### The `.patina-dark` Wrapper

When `DS.isDark` is true, App.jsx wraps page content in `.patina-dark`. Modals render
outside page content, so they get a **separate** `.patina-dark` wrapper. Both are
required -- without the modal wrapper, portaled UI stays light.

```jsx
// Page content wrapper
const darkClass = DS.isDark ? 'patina-dark' : '';
<div className={transitionClass}>
  {DS.isDark && <style>{DARK_MODE_CSS}</style>}
  {/* ...page content... */}
</div>

// Modal wrapper (separate, outside page content)
<div className={DS.isDark ? 'patina-dark' : undefined}>
  {DS.isDark && <style>{DARK_MODE_CSS}</style>}
  {/* ...modals, flyouts, overlays... */}
</div>
```

### The `<style>` Tag

`DARK_MODE_CSS` (`src/utils/darkModeCss.js`) is injected inside each `.patina-dark`
wrapper. High-specificity selectors with `!important` override Tailwind utilities
and inline styles.

What it remaps:
- **Cascade reset** -- `color: #f5f0eb` + `* { color: inherit }` for text inheritance
- **Text** -- Tailwind grays to warm dark equivalents
- **Backgrounds** -- White/gray to charcoal surfaces
- **Borders** -- Cool gray to warm dark separators
- **Sale/promo** -- Reds and ambers brightened for contrast
- **Links** -- Blues to lighter sky tones
- **Forms** -- Dark inputs, warm placeholders, `accent-color` on radios/checkboxes
- **Logos** -- CSS filter inversion
- **SVGs** -- `color: inherit` for icon consistency

### The `isDark` Flag

`createDS('patina', { darkMode: true })` sets `DS.isDark = true`. Components branch on it:

```jsx
const DS = useMemo(
  () => createDS(settings.stylingMode, { darkMode: settings.darkMode, brandId }),
  [settings.stylingMode, settings.darkMode, brandId]
);
```

When `isDark` is true, also populated:
- `DS.dark` -- raw DARK palette hex values for inline styles
- `DS.darkColors` -- flattened dark values including adapted brand colors
- Structural tokens (cards, modals, inputs) shift to dark-appropriate classes

### `getDarkBrandColor()`

Brand colors for light backgrounds fail on dark surfaces. `getDarkBrandColor(brandId)`
returns adapted colors. Details in section 5.

### Why Not Tailwind `dark:`?

1. **Scoped to Patina.** Global `dark:` would affect Today.
2. **3 modes already.** `dark:` on every utility across both modes doubles token surface.
3. **`@layer` fragility.** Tailwind v4 layer ordering makes targeted overrides brittle. `!important` bypasses it.

---

## 3. Light Mode Palette

The default. Renders when `darkMode` is `false` or when any non-Patina mode is active.

### Page Backgrounds

| Surface | Patina | Today |
|---------|--------|--------|
| Page canvas | `#ffffff` (pure white) | `#f9fafb` (gray-50) |
| Card surfaces | `#ffffff` | `#ffffff` |
| Summary panel | `bg-gray-50` (warm tint) | `#ffffff` |
| Elevated / hover | `#f9fafb` | `#ffffff` |

### Text Hierarchy

| Level | Class | Color | Ratio on White |
|-------|-------|-------|:--------------:|
| Primary / headings | `text-gray-900` | `#111827` | 15.4:1 |
| Subheadings | `text-gray-700` | `#374151` | 10.1:1 |
| Body Patina | `text-gray-500` | `#6B7280` | 5.3:1 |
| Body (Today) | `text-gray-600` | `#4B5563` | 7.0:1 |
| Labels | `text-gray-700` | `#374151` | 10.1:1 |
| Small / captions | `text-gray-600` | `#4B5563` | 7.0:1 |

### Borders

| Context | Patina | Today |
|---------|--------|------------------------|
| Card borders | `border-gray-200` | `border-gray-200` |
| Section dividers | `border-gray-100` (softer) | `border-gray-200` |
| Form input borders | `border-gray-400` (underline style) | `border-gray-300` (boxed) |

### Brand Colors

Used as-is in light mode. No adaptation needed -- they were designed for light backgrounds.

- Nav bars and headers: `brand.primaryColor`
- CTA buttons: `brand.ctaColor || brand.uiColor`
- Flyout headers, accent lines, interactive elements: `brand.uiColor`
- Links: computed from brand or default blue `#2563eb`

---

## 4. Dark Mode Palette

Warm charcoal with brown undertones, not Tailwind's cool blue-gray.
Think "candlelit study," not "IDE at midnight."

### Surfaces

| Surface | Hex | Purpose |
|---------|-----|---------|
| Page canvas | `#1a1714` | Deepest background -- warm near-black |
| Card surfaces | `#242120` | Cards, panels -- one step up from canvas |
| Elevated surfaces | `#2e2a27` | Summary panels, hover states, `bg-gray-50`/`bg-gray-100` replacements |
| Input backgrounds | `#1e1b18` | Inset feel for form inputs (slightly darker than cards) |

### Text Hierarchy

| Level | Hex | Contrast on `#1a1714` | Contrast on `#242120` | Usage |
|-------|-----|:---------------------:|:---------------------:|-------|
| Primary | `#f5f0eb` | 13.2:1 | ~12:1 | Headings, primary content |
| Secondary | `#c4bcb4` | ~8.0:1 | ~7.0:1 | Body text, descriptions |
| Muted | `#b8a99a` | 5.5:1 | ~4.8:1 | Labels, secondary info (minimum for body) |
| Subtle | `#a09890` | 4.5:1 | ~3.9:1 | Use sparingly, minimum AA threshold |
| Decorative/disabled | `#8a827b` | 3.5:1 | ~3.0:1 | Fails body text -- only for large text, UI components, or decorative elements |

### Borders

| Border | Hex | Purpose |
|--------|-----|---------|
| Standard | `#4a4543` | Card borders, input borders -- WCAG 3:1 on `#242120` and `#1e1b18` |
| Subtle | `#2e2a27` | Very faint separators between items, `border-gray-100` replacement |
| Medium | `#3a3533` | `border-gray-200`/`border-gray-300` replacement in CSS injection |
| Strong | `#4a433d` | `border-gray-400` replacement |

### Accent Colors

| Element | Hex | Contrast on `#1a1714` | Notes |
|---------|-----|:---------------------:|-------|
| Links | `#93c5fd` (blue-300) | ~7.5:1 | Replaces standard blue `#2563eb` which appears too harsh |
| Discount/sale prices | `#ff6b6b` | 5.1:1 | Brighter than light mode red; never use `text-red-600` (#dc2626, 3.2:1) |
| Sale prices (CSS) | `#f87171` / `#fca5a5` | 5.1:1+ | CSS injection brightens `text-red-500`/`600`/`700` |
| Amber/promotional | `#ffe566` / `#ffe033` | High | Bumblebee yellow for dark backgrounds |
| Strikethrough prices | `#7a726b` | ~3.0:1 | Intentionally muted (decorative, paired with active price) |
| Radio/checkbox accent | `#b8a99a` (warm taupe) | -- | Replaces browser-default blue to match warm palette |
| Form placeholders | `#7a726b` | -- | Warm muted tone, intentionally low-contrast (decorative) |

### CSS Class Remapping

What the injection actually does to Tailwind classes:

| Tailwind Class | Light Value | Dark Remap |
|----------------|-------------|------------|
| `.bg-white` | `#ffffff` | `#242120` |
| `.bg-gray-50` | `#f9fafb` | `#2e2a27` |
| `.bg-gray-100` | `#f3f4f6` | `#2e2a27` |
| `.bg-gray-200` | `#e5e7eb` | `#3a3533` |
| `.bg-gray-800` | `#1f2937` | `#f5f0eb` (inverted, with dark text) |
| `.bg-gray-900` | `#111827` | `#f5f0eb` (inverted, with dark text) |
| `.text-gray-900` | `#111827` | `#f5f0eb` |
| `.text-gray-700` | `#374151` | `#ddd7d1` |
| `.text-gray-600` | `#4B5563` | `#cec7c0` |
| `.text-gray-500` | `#6B7280` | `#b8b0a8` |
| `.text-gray-400` | `#9CA3AF` | `#a09890` |
| `.border-gray-200` | `#e5e7eb` | `#3a3533` |
| `.border-gray-300` | `#d1d5db` | `#3a3533` |
| `.text-red-600` | `#dc2626` | `#fca5a5` |
| `.text-blue-600` | `#2563eb` | `#93c5fd` |

---

## 5. Brand Color Adaptation

**Problem:** PB/WS/WE are invisible on dark canvas. Saturated colors (MG purple,
PBT green) look harsh on warm charcoal.

**Solution:** `getDarkBrandColor(brandId)` in `src/utils/ds.js`. Returns adapted colors:

```js
const { ui, cta, ctaText } = getDarkBrandColor('pottery-barn');
// ui:      '#d4c4a8'  — parchment (decorative uses)
// cta:     '#cc4444'  — lifted crimson (button backgrounds)
// ctaText: '#ffffff'  — white text on the CTA background
```

| Property | Purpose | Contrast Requirement |
|----------|---------|---------------------|
| `ui` | Borders, radio fills, decorative accents, links, brand accent lines | Decorative -- no strict minimum, but must be visible |
| `cta` | Button backgrounds that carry text | Must pass WCAG 4.5:1 with `ctaText` |
| `ctaText` | Text color ON the CTA background | Auto-computed: white or `#1a1714` based on luminance |

### Brand Adaptation Table

| Brand | Light `primaryColor` | Dark `ui` | Dark `cta` | Design Rationale |
|-------|---------------------|-----------|------------|------------------|
| Pottery Barn | `#000000` (black) | `#d4c4a8` (parchment) | `#cc4444` (lifted crimson) | Warm cream evokes PB's heritage linen aesthetic |
| Williams Sonoma | `#111827` (near-black) | `#c9a96e` (burnished gold) | `#d4384e` (lifted red) | Kitchen brass, warm metallics |
| West Elm | `#212121` (charcoal) | `#b8a99a` (sandstone) | `#e0d5c8` (warm linen) | Mid-century warm neutral; CTA uses dark text (12.3:1) |
| PB Kids | `#7B9EB8` (slate blue) | `#a8c8de` (soft sky) | `#4a90b8` (deeper sky) | Lighter version stays in the blue family |
| PB Teen | `#2d4a2d` (forest green) | `#8fb896` (sage) | `#4a7f56` (deeper sage) | Forest green lightened to botanical sage |
| Mark & Graham | `#2C1654` (deep purple) | `#a78bca` (wisteria) | `#7c4fbf` (amethyst) | Deep purple lifted to floral purple |
| Rejuvenation | `#4A5568` (slate gray) | `#95aab3` (pale slate) | `#527a8a` (steel blue) | Architectural gray, lightened |
| GreenRow | `#454545` (dark gray) | `#a09484` (driftwood) | `#7d6d5c` (deep walnut) | Sustainability brand mapped to natural wood |
| Dormify | `#FF6B6B` (coral) | `#FF6B6B` (unchanged) | `#FF6B6B` (unchanged) | Already bright enough for dark surfaces |

### CTA Text Color

Auto-computed via WCAG luminance formula. Light CTA backgrounds (WE `#e0d5c8`) get
dark text. Dark CTA backgrounds (PB `#cc4444`) get white text.

### Accessing Dark Brand Colors

Don't call `getDarkBrandColor()` directly. DS resolves it at creation time:

```js
// Available when DS.isDark is true
DS.darkColors.brandUi       // '#d4c4a8' for PB
DS.darkColors.brandCta      // '#cc4444' for PB
DS.darkColors.brandCtaText  // '#ffffff' for PB
```

---

## 6. Component Patterns

### Reading the Flag

Check `DS.isDark` (or `DS?.isDark` defensively):

```jsx
const isDark = DS?.isDark;
```

### Ternary Pattern

Most common: ternary swapping classes or hex values:

```jsx
<h2 className={isDark ? 'text-[#f5f0eb]' : 'text-gray-900'}>
  Shipping Address
</h2>

<div style={{
  backgroundColor: isDark ? '#242120' : '#ffffff',
  borderColor: isDark ? '#4a4543' : '#e5e7eb',
}}>
```

### Inline Style Overrides

CSS `!important` can't override inline `style` attributes. If a component sets
`backgroundColor` inline, it must handle dark mode itself:

```jsx
<div style={{
  backgroundColor: isDark ? DS.dark.surfaceBg : '#ffffff',
  color: isDark ? DS.dark.textPrimary : undefined,
}}>
```

### `brandTint()` with Dark Mode

`brandTint(hex, opacity)` creates RGBA overlays. On dark surfaces, low-opacity tints
are invisible. Bump opacity or fall back to a fixed dark surface color:

```jsx
// In DeliveryDetailCard.jsx
style={{
  backgroundColor: isDark ? brandTint(accent, 0.4) : brandTint(accent, 0.15),
}}

// In ProtectionPlanCard.jsx
style={{
  backgroundColor: isDark ? '#2e2a27' : brandTint(accent, 0.04),
}}
```

Light: 0.04-0.15 opacity. Dark: 0.3-0.4 opacity, or fixed surface color.

### Brand-Colored Elements

Switch to adapted colors when `isDark`:

```jsx
const accent = isDark ? DS.darkColors.brandUi : brand.uiColor;
const ctaBg = isDark ? DS.darkColors.brandCta : (brand.ctaColor || brand.uiColor);
const ctaText = isDark ? DS.darkColors.brandCtaText : '#ffffff';

<button style={{ backgroundColor: ctaBg, color: ctaText }}>
  Place Order
</button>
```

### DS Token Branching

Many tokens already handle dark mode internally. No extra `isDark` check needed for
those styles:

```jsx
// DS.card.base and DS.modal.container already branch on isDark
<div className={DS.card.base}>
<div className={DS.modal.container}>
```

But components often combine DS tokens with custom inline styles. Those custom styles
still need explicit `isDark` handling.

---

## 7. What Dark Mode Does NOT Do

1. **Doesn't affect Today.** `isDark` is always `false` outside Patina.
2. **Doesn't use Tailwind `dark:`.** No `dark:bg-gray-800` anywhere. All via CSS injection + DS tokens.
3. **Doesn't persist by default.** Resets on reload. URL params can preserve it (`buildUrlParams()` includes `darkMode`).
4. **Doesn't affect the Control Panel.** Sidebar stays light always.
5. **Doesn't activate outside Patina.** `darkMode: true` + Today = no effect.
6. **Doesn't read OS preferences.** `prefers-color-scheme` is not consulted. Always explicit.

---

## 8. WCAG Compliance

WCAG 2.1 AA: **4.5:1** for normal text, **3:1** for large text and UI components.

### Dark Mode Color Hierarchy

Each color has a usage tier. Using one outside its tier risks violations:

| Tier | Hex | Ratio on Canvas | Ratio on Card | Allowed Usage |
|------|-----|:---------------:|:-------------:|---------------|
| Primary | `#f5f0eb` | 13.2:1 | ~12:1 | Headings, primary body text, critical labels |
| Secondary | `#d4ccc4` | 8.5:1 | ~7.5:1 | Body text, descriptions, secondary labels |
| Muted | `#b8a99a` | 5.5:1 | ~4.8:1 | Tertiary labels, hints -- minimum for body text |
| Subtle | `#a09890` | 4.5:1 | ~3.9:1 | Use sparingly -- passes on canvas, borderline on cards |
| Decorative | `#8a827b` | 3.5:1 | ~3.0:1 | Large text (18px+), disabled states, decorative -- **fails normal text** |
| Faint | `#5a534d` | -- | -- | Watermarks, very subtle decorative elements only |

### Hard Rules

- **Never `text-red-600`** in dark mode. 3.2:1 on dark = fails. Use `#ff6b6b` (5.1:1).
- **Links: `#93c5fd`** (blue-300, ~7.5:1). Standard `#2563eb` is too harsh on warm dark.
- **Brand CTAs: use adapted colors.** Raw PB/WE are invisible on dark canvas.
- **Border gap:** `#4a4543` on `#242120` is ~1.7:1 (below 3:1). Known. Inputs stay distinct via inset `#1e1b18` background.

### Audit Protocol

1. Screenshot every page in dark mode for PB, WE, WS (the three invisible-on-dark brands)
2. Compute actual contrast ratios -- don't eyeball Tailwind class names
3. Check every element category: text, headings, links, buttons, badges, inputs, placeholders, disabled, sale prices, icons, focus indicators
4. Test brand colors as backgrounds via `getDarkBrandColor()`

---

## 9. Testing Checklist

If you touched dark mode code, verify these. No exceptions.

### Brand Coverage (minimum 3):

| Brand | Why | Key Risk |
|-------|-----|----------|
| Pottery Barn | `#000000` primary -- invisible on dark canvas without adaptation | Brand accent lines, CTA buttons, flyout headers |
| West Elm | `#212121` primary -- nearly invisible on dark canvas | Same as PB; CTA uses dark text on light background |
| Williams Sonoma | `#111827` primary + red CTA -- both need adaptation | CTA red must be lifted; gold UI accent must be visible |

### Rendering Paths

- [ ] Light mode renders correctly (no dark artifacts leaking)
- [ ] Dark mode renders correctly on the page you changed
- [ ] Modals/flyouts opened from that page render with dark styles (they use a separate
  `.patina-dark` wrapper)
- [ ] Switching from dark to light (and back) does not leave stale styles

### Inline Styles

- [ ] Any new `style={{ backgroundColor: ... }}` includes a dark mode branch
- [ ] Any new `style={{ color: ... }}` includes a dark mode branch
- [ ] Any new `style={{ borderColor: ... }}` includes a dark mode branch

### `brandTint()` Calls

- [ ] Any new `brandTint(accent, opacity)` uses higher opacity for dark mode (0.3-0.4
  instead of 0.04-0.15), or falls back to a fixed dark surface color

### `getDarkBrandColor()` Usage

- [ ] Any new brand-colored element uses `DS.darkColors.brandUi` or `DS.darkColors.brandCta`
  in dark mode instead of raw `brand.uiColor` / `brand.ctaColor`
- [ ] CTA button text uses `DS.darkColors.brandCtaText` (auto-computed white or dark)

### DS Tokens

- [ ] If you added a new DS token in `ds.js`, it includes an `isDark` branch
- [ ] If you added new Tailwind classes to a component, verify they are covered by the
  CSS injection in `darkModeCss.js` (or add them if not)

### Text Contrast

- [ ] New text on dark surfaces uses colors from the approved hierarchy (section 4)
- [ ] No new instances of `text-red-600`, `text-green-*`, or raw `text-gray-400` on dark
  surfaces without checking contrast

### Console Errors

- [ ] No runtime errors when toggling dark mode on/off
- [ ] No hydration mismatches or style flicker during transitions

---

## File Reference

| File | Role |
|------|------|
| `src/utils/ds.js` | DS factory, `DARK` palette constants, `DARK_BRAND_COLORS` map, `getDarkBrandColor()`, `createDS()` with dark mode token branching |
| `src/utils/darkModeCss.js` | `DARK_MODE_CSS` string -- runtime CSS injection rules |
| `src/App.jsx` | Dark mode toggle state, `.patina-dark` wrapper rendering, `<style>` injection, `Ctrl+Shift+M` shortcut |
| `src/utils/formatting.js` | `brandTint()` -- RGBA tint generator used with dark-aware opacity |
| `src/data/brands.js` | Brand color definitions (light mode source of truth) |
