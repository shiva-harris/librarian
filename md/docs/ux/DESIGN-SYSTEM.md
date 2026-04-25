# DESIGN-SYSTEM.md — DS Token Reference


> Created: 2026-03-13 | Last updated: 2026-03-31 | v1.0.8.23

> `createDS(mode)` returns Tailwind class strings. Components apply them.
> Mode changes, component code doesn't. That's the whole idea.

---

## How It Works

```
createDS(mode) → token object → components consume via DS prop
```

One factory, many modes, one API. `DS` prop is memoized in App.jsx.
Production modes (Today, Patina) use tokens only. design exploration modes
(design mode, experimental design mode, boutique design mode, and 35+ more) use tokens plus **design mode components** for alternate rendering.
See `docs/engineering/ARCHITECTURE.md` for the design mode components architecture.

```jsx
// In App.jsx
const DS = useMemo(() => createDS(settings.stylingMode), [settings.stylingMode]);

// In any component
<div className={DS.card.base}>
 <h2 className={DS.text.heading}>Shipping Address</h2>
 <button className={DS.button.primary()}>Continue</button>
</div>
```

**Source:** `src/utils/ds.js` (~900 lines, ~90 unique tokens across 10 categories)

---

## The Modes

Two production modes available in the main Control Panel, plus 38+ experimental
design exploration modes in design exploration section. All share the same token API.

### Today

What WSI checkout looks like today. Flat, sharp, utilitarian. No rounded corners, no
design mode, no gradients. The baseline.

| Property | Value |
|----------|-------|
| Corners | Sharp (0px radius) |
| design mode | None |
| Hover effects | Opacity transitions only |
| Background | `#f9fafb` (gray-50) |
| Borders | `border-gray-200` |
| Font weight | Semibold headings |
| Form inputs | Boxed with full border (matches production) |

### Patina

Flat like Today, but warm. Lighter font weights, softer dividers, generous
spacing, subtle background tinting. Sharp edges, no design mode. The difference is
felt more than seen.

| Property | Value |
|----------|-------|
| Corners | Sharp (0px radius) |
| design mode | `shadow-sm` on summary panel only |
| Hover effects | Opacity transitions only |
| Background | Pure `#ffffff` (no gray tint) |
| Borders | `border-gray-100` (softer than Today) |
| Font weight | `font-medium` and `font-light` headings |
| Form inputs | Bottom-border underline style |
| Spacing | +25% more generous than Today |
| Summary panel | `bg-gray-50` warm tint + brand accent line |

### design exploration Modes (38+)

38+ experimental modes — design mode, terminal design mode, boutique design mode, design mode, design mode, design mode, and many more —
that prove the DS architecture handles radically different visual identities. Each uses
**design mode components** -- lazy-loaded alternate components in `src/layouts/` -- not just
different token values.

For details, see `docs/features/design exploration/`.

---

## Token Reference

### Mode Identifiers

| Token | Type | Purpose |
|-------|------|---------|
| `DS.mode` | `string` | `'currentDesign'` \| `'patina'` \| `'design mode'` \| `'experimental design mode'` \| `'niceCity'` (+ other design exploration modes) |
| `DS.isCurrentDesign` | `boolean` | True only in Today mode |
| `DS.isPatina` | `boolean` | True only in Patina mode |
| `DS.isDesignMode` | `boolean` | True only in design mode mode -- delegates to design mode components |
| `DS.isDesignMode` | `boolean` | True only in design mode (always dark) |
| `DS.isDesignMode` | `boolean` | True only in boutique design mode mode (always dark) |
| `DS.isDark` | `boolean` | True when dark mode is active (Patina dark, design mode dark, experimental design mode, boutique design mode) |

**Rule:** Prefer tokens over mode checks. For design exploration modes,
use `DS.isDesignMode` / `DS.isDesignMode` / `DS.isDesignMode` to delegate to design mode components.

---

### Buttons

Button tokens are **functions** (not strings) because buttons need layout params
(full-width vs flex). Everything else is a string.

| Token | Signature | Today | Patina |
|-------|-----------|---------|--------|
| `DS.button.primary()` | `(fullWidth = true)` | Full-width, `font-bold py-4`, opacity hover | + `tracking-wide` |
| `DS.button.flyout()` | `(flex = false)` | `font-bold py-3 px-4`, opacity hover | Same as Today |
| `DS.button.secondary()` | `(flex = false)` | White bg, `border-2 border-gray-300`, color hover | Same as Today |
| `DS.button.dark()` | `()` | `bg-gray-800`, color hover | Same as Today |
| `DS.button.outlined()` | `()` | `border-2 border-gray-800`, bg hover | Same as Today |

design exploration modes (design mode, experimental design mode, boutique design mode) override button styling via design mode components and
mode-specific token blocks in `ds.js`. See `docs/features/design exploration/` for details.

**Color is separate.** Buttons never include color -- apply
`style={{ backgroundColor: brand.uiColor }}` inline.

```jsx
<button
 className={DS.button.primary()}
 style={{ backgroundColor: brand.ctaColor || brand.uiColor, color: '#fff' }}
>
 Place Order
</button>
```

---

### Cards

| Token | Today | Patina |
|-------|---------|--------|
| `DS.card.base` | White, `border-gray-200`, `p-6` | `p-7` (more breathing room) |
| `DS.card.summary` | White, `border-gray-200`, `p-6`, sticky | `bg-gray-50`, `shadow-sm`, `p-7`, sticky |
| `DS.card.summaryInner` | Same as summary without sticky | Same without sticky |
| `DS.card.section` | Same as `base` | Same as `base` |

Summary panel in Patina gets `bg-gray-50` + a thin brand-colored accent line
(`DS.patina.summaryAccent`).

---

### Modals & Flyouts

| Token | Today / Patina |
|-------|----------------|
| `DS.modal.overlay` | `fixed inset-0 bg-black/50` |
| `DS.modal.container` | `bg-white w-full flex flex-col` |
| `DS.modal.header` | `flex items-center justify-between p-6 border-b` |
| `DS.modal.flyoutHeader` | `text-white px-6 py-4 relative` |
| `DS.modal.flyoutContainer` | `fixed bg-white shadow-2xl z-[200] flex flex-col flyout-slide-in` |

---

### Form Inputs

Two form styles:
1. **Standard** (`DS.input.base`) -- boxed, for modals
2. **Inline** (`DS.input.inline`) -- underline style on checkout page

| Token | Today | Patina |
|-------|---------|--------|
| `DS.input.inline` | Boxed with full border (`border border-gray-300`) | Bottom-border underline (`border-b border-gray-400`) |
| `DS.input.inlineLabel` | `text-xs font-medium text-gray-700` | `text-[0.6875rem] font-medium uppercase tracking-wider text-gray-600` |
| `DS.input.inlineSelect` | Boxed with `appearance-none` | Underline style, matches inline inputs |
| `DS.input.inlineSpacing` | `space-y-4` | `space-y-5` (roomier for underlines) |
| `DS.input.inlineMaxWidth` | `max-w-md` | `max-w-md` |
| `DS.input.label` | `block text-xs font-medium text-gray-700 mb-1` | Same |
| `DS.input.labelLarge` | `block text-sm font-medium text-gray-700 mb-1` | Same |

---

### Typography -- Core Tokens

The original 7 text tokens.

| Token | Today | Patina |
|-------|------------------------|--------|
| `DS.text.heading` | `text-xl font-semibold` | `text-xl font-medium tracking-tight` |
| `DS.text.subheading` | `font-semibold mb-4 text-gray-700` | `font-medium mb-4 text-gray-600` |
| `DS.text.body` | `text-sm text-gray-600` | `text-sm text-gray-500 leading-relaxed` |
| `DS.text.bodyMedium` | `text-sm text-gray-600 mb-4` | `text-sm text-gray-500 leading-relaxed mb-4` |
| `DS.text.small` | `text-xs text-gray-600` | Same |
| `DS.text.label` | `font-semibold text-sm` | Same |
| `DS.text.labelMedium` | `font-medium text-sm` | Same |

Both production modes share the same typography hierarchy. The visual
difference between Today and Patina is in font weight and spacing, not font size.

---

### Typography -- Cart & Product Display Tokens (New)

These tokens give each mode fine-grained control over how cart items, prices, delivery
info, and order summaries look. Before this refactor, components hardcoded these styles
and couldn't vary by mode.

| Token | Today | Patina |
|-------|------------------------|--------|
| `DS.text.itemName` | `text-sm font-medium text-gray-900 leading-snug` | Same |
| `DS.text.itemPrice` | `text-xl font-bold text-gray-900` | Same |
| `DS.text.salePrice` | `text-red-600 font-medium` | Same |
| `DS.text.strikethrough` | `text-sm text-gray-400 line-through` | Same |
| `DS.text.sku` | `text-xs text-gray-400` | Same |
| `DS.text.muted` | `text-sm text-gray-500` | Same |
| `DS.text.disclaimer` | `text-[0.6875rem] text-gray-400 leading-relaxed` | Same |
| `DS.text.info` | `text-xs text-sky-600` | Same |
| `DS.text.urgency` | `text-amber-700 font-medium` | Same |
| `DS.text.link` | `text-gray-700 hover:text-gray-900 transition-colors` | `text-gray-600 hover:text-gray-900` |
| `DS.text.detailLabel` | `font-medium text-gray-700` | Same |
| `DS.text.deliveryDate` | `text-sm font-semibold text-gray-900` | Same |
| `DS.text.groupHeading` | `text-base font-semibold text-gray-900` | `text-base font-medium tracking-tight text-gray-900` |
| `DS.text.summaryLabel` | `text-[0.9375rem] text-gray-700` | Same |
| `DS.text.summaryTotal` | `font-semibold text-gray-900` | Same |
| `DS.text.sectionLabel` | `text-xs font-semibold uppercase tracking-wider text-gray-700` | `text-gray-600` |

---

### Typography -- Semantic Tokens (New)

Contextual text styles for warnings, errors, promos, legal copy, and interactive elements.

| Token | Today | Patina |
|-------|------------------------|--------|
| `DS.text.warning` | `text-amber-700 font-medium` | Same |
| `DS.text.error` | `text-red-600 font-medium` | `text-amber-700 font-medium` |
| `DS.text.success` | `text-gray-800 font-medium` | Same |
| `DS.text.promoTitle` | `text-xs font-semibold text-gray-900` | Same |
| `DS.text.promoBody` | `text-[0.6875rem] text-gray-600 leading-relaxed` | `text-gray-500` |
| `DS.text.legal` | `text-[0.6875rem] text-gray-400 leading-relaxed` | Same |
| `DS.text.legalLink` | `underline underline-offset-2 text-gray-500 hover:text-gray-700` | Same |
| `DS.text.pipeSeparator` | `text-gray-300` | Same |
| `DS.text.actionLink` | `underline underline-offset-2 text-gray-600 hover:text-gray-900` | Same |
| `DS.text.confirmRemove` | `text-red-600 font-semibold` | Same |
| `DS.text.stockStatus` | `text-gray-900` | Same |
| `DS.text.checkIcon` | `text-gray-800` | Same |
| `DS.text.giftCardMeta` | `text-gray-600` | Same |
| `DS.text.giftCardLabel` | `text-gray-700` | Same |
| `DS.text.personalizationValue` | `text-gray-600` | Same |
| `DS.text.personalizationLabel` | `text-gray-900` | Same |
| `DS.text.nonReturnable` | `text-gray-400 italic` | Same |
| `DS.text.qtyText` | `text-sm font-medium text-gray-900` | Same |

Note: Patina uses `text-amber-700` for errors instead of red -- errors feel like warm
guidance rather than harsh alarms.

---

### Spacing Tokens

The original 4 spacing tokens plus 4 new layout tokens for cart and section structure.

| Token | Today | Patina | Notes |
|-------|------------------------|--------|-------|
| `DS.spacing.section` | `space-y-6` | `space-y-8` | +33% in Patina |
| `DS.spacing.small` | `space-y-2` | `space-y-3` | +50% in Patina |
| `DS.spacing.medium` | `space-y-3` | `space-y-4` | Progressive increase |
| `DS.spacing.large` | `space-y-4` | `space-y-5` | Progressive increase |
| `DS.spacing.rowPadding` | `py-6` | `py-7` | Cart item row vertical padding |
| `DS.spacing.cardPadding` | `p-6` | `p-7` | Card interior padding |
| `DS.spacing.sectionGap` | `mt-8 pt-6` | `mt-10 pt-6` | Gap between major sections |
| `DS.spacing.itemGap` | `space-y-3` | `space-y-4` | Space between items in a list |

---

### Border Tokens (New)

Fine-grained border control for sections, inputs, and decorative dividers.

| Token | Today | Patina |
|-------|------------------------|--------|
| `DS.border.section` | `border border-gray-200` | Same |
| `DS.border.subtle` | `border-gray-200` | `border-gray-100` |
| `DS.border.input` | `border-gray-300` | Same |
| `DS.border.qtyBorder` | `border-gray-300` | Same |
| `DS.border.personalization` | `border-gray-200` | `border-gray-100` |

---

### Background Tokens (New)

Surface colors for pages, cards, semantic states, and form inputs.

| Token | Today | Patina |
|-------|------------------------|--------|
| `DS.bg.page` | `#f9fafb` | `#ffffff` |
| `DS.bg.surface` | `bg-white` | Same |
| `DS.bg.tint` | `bg-gray-50` | Same |
| `DS.bg.error` | `bg-red-50 border border-red-200` | Same |
| `DS.bg.warning` | `bg-amber-50 border border-amber-200` | `bg-amber-50/50 border-amber-200` |
| `DS.bg.deliveryBar` | `bg-gray-50` | `bg-gray-50/80` |
| `DS.bg.input` | `bg-white` | Same |

---

### Page-Level

| Token | Today | Patina |
|-------|---------|--------|
| `DS.page.header` | Sticky, `border-gray-200` | `border-gray-100` (softer) |
| `DS.page.body` | (empty) | (empty) |
| `DS.page.bgColor` | `#f9fafb` | `#ffffff` (pure white) |
| `DS.page.chromeBg` | `#ffffff` | `#ffffff` |
| `DS.page.cardBg` | `#ffffff` | `#ffffff` |
| `DS.page.elevatedBg` | `#ffffff` | `#ffffff` | `#f9fafb` |

---

### Patina-Specific Tokens

Always present on the DS object. In non-Patina modes, they resolve to empty strings
or `false`. Apply unconditionally -- no mode check needed.

| Token | Patina Value | Other Modes | Purpose |
|-------|-------------|-------------|---------|
| `DS.patina.divider` | `border-gray-100` | `border-gray-200` | Softer section dividers |
| `DS.patina.summaryBg` | `bg-gray-50` | (empty) | Summary panel warm tint |
| `DS.patina.cardHeading` | `text-xl font-light text-gray-900` | `text-xl font-semibold` | Ultra-light card headers |
| `DS.patina.headerPadding` | `py-6` | `py-4` | More header breathing room |
| `DS.patina.columnGap` | `gap-10` | `gap-8` | Wider content-to-sidebar gap |
| `DS.patina.summaryAccent` | `true` | `false` | Enables brand accent top-border |
| `DS.patina.summarySpacing` | `space-y-4` | `space-y-3` | Roomier line-item spacing |

---

## Brand Color System

DS produces structure. Brand provides color. They're separate systems that compose.

### 9 WSI Brands

| Brand | ID | Primary Color | CTA Color | UI Font | Logo Font |
|-------|-----|--------------|-----------|---------|-----------|
| Pottery Barn | `pottery-barn` | `#000000` (black) | `#990000` (crimson) | Montserrat | Playfair Display |
| Williams Sonoma | `williams-sonoma` | `#111827` (near-black) | `#af1a31` (red) | Roboto | Cormorant Garamond |
| West Elm | `west-elm` | `#212121` (charcoal) | -- | DM Sans | DM Sans |
| PB Kids | `pottery-barn-kids` | `#7B9EB8` (slate blue) | -- | Nunito Sans | Nunito Sans |
| PB Teen | `pottery-barn-teen` | `#2d4a2d` (forest green) | -- | Nunito Sans | Nunito Sans |
| Mark & Graham | `mark-and-graham` | `#2C1654` (deep purple) | -- | Jost | EB Garamond |
| Rejuvenation | `rejuvenation` | `#5C6B73` (slate gray) | -- | Raleway | Raleway |
| GreenRow | `green-row` | `#454545` (medium gray) | -- | Libre Franklin | Libre Franklin |
| Dormify | `dormify` | `#FF6B6B` (coral) | -- | Oswald | Oswald |

### Color Properties

- **`primaryColor`** -- Brand signature. Headers, nav bars.
- **`ctaColor`** -- Optional CTA override (PB crimson, WS red). Falls back to `primaryColor`.
- **`uiColor`** -- Auto-derived from `primaryColor` by `getBrand()`. Use this for buttons, flyout bars, links, toggles. Can be explicitly overridden per brand.

### How They Compose

```jsx
<button
 className={DS.button.primary()} // DS: structure
 style={{ backgroundColor: brand.ctaColor || brand.uiColor, color: '#fff' }} // Brand: color
>
```

9 brands x 3 modes = 27 visual combinations. Same component code.

---

## Dark Mode Tokens (Patina Only)

Dark mode works in Patina only. Patina dark uses a warm charcoal palette
(`#1a1714` canvas). When `settings.darkMode` is on, the DS factory adds dark surface
and text tokens.

### Mode Identifier

| Token | Type | Purpose |
|-------|------|---------|
| `DS.isDark` | `boolean` | `true` when dark mode is active (always `false` outside Patina) |

### Dark Palette Object (`DS.dark`)

When `DS.isDark` is true, `DS.dark` contains the raw palette hex values for inline
styles. When `DS.isDark` is false, `DS.dark` is `null`.

**Patina dark palette (warm):**

| Token | Value | Purpose |
|-------|-------|---------|
| `DS.dark.pageBg` | `#1a1714` | Page canvas background -- warm near-black with brown undertone |
| `DS.dark.surfaceBg` | `#242120` | Card and panel surfaces -- slightly lifted from the canvas |
| `DS.dark.elevatedBg` | `#2e2a27` | Elevated surfaces (summary panels, hover states) |
| `DS.dark.inputBg` | `#1e1b18` | Inset feel for form inputs |
| `DS.dark.border` | `#4a4543` | Standard border -- subtle separation without harshness |
| `DS.dark.borderSubtle` | `#2e2a27` | Very faint separator (dividers between items) |
| `DS.dark.textPrimary` | `#f5f0eb` | Primary text -- warm off-white, not pure `#fff` |
| `DS.dark.textSecondary` | `#c4bcb4` | Body text, descriptions |
| `DS.dark.textMuted` | `#8a827b` | Placeholders, disabled, tertiary |

### Dark Colors Object (`DS.darkColors`)

When `DS.isDark` is true, `DS.darkColors` contains a flattened set of all dark mode
values including adapted brand colors. When `DS.isDark` is false, `DS.darkColors` is `null`.

| Token | Purpose |
|-------|---------|
| `DS.darkColors.pageBg` | Same as `DS.dark.pageBg` |
| `DS.darkColors.surfaceBg` | Same as `DS.dark.surfaceBg` |
| `DS.darkColors.brandUi` | Adapted brand UI color for dark surfaces |
| `DS.darkColors.brandCta` | Adapted brand CTA color for dark button backgrounds |
| `DS.darkColors.brandCtaText` | Text color ON the CTA background (white or dark, WCAG-safe) |

`DS.darkColors` for brand-colored elements. `DS.dark` for raw palette hex in
inline styles.

---

## Dark Brand Color Adaptation

Brand colors are designed for light backgrounds. On dark surfaces, PB/WE vanish and
saturated colors look harsh. `getDarkBrandColor(brandId)` returns adapted alternatives.

### Return Shape

```js
const { ui, cta } = getDarkBrandColor(brandId);
```

| Property | Purpose | Constraint |
|----------|---------|------------|
| `ui` | Borders, radio fills, decorative accents, links | Can be lighter/more visible -- contrast is decorative, not text |
| `cta` | Button backgrounds that carry white text | Must pass WCAG 4.5:1 contrast ratio against `#fff` |

### Brand Adaptations (Examples)

| Brand | Light `uiColor` | Dark `ui` | Dark `cta` | Notes |
|-------|-----------------|-----------|------------|-------|
| Mark & Graham | `#2C1654` (deep purple) | `#a78bca` (wisteria) | `#7c4fbf` (amethyst) | Lightened purple for visibility, deeper CTA for contrast |
| Pottery Barn | `#000000` (black) | `#d4c4a8` (parchment) | `#cc4444` (crimson) | Near-black becomes warm parchment on dark canvas |
| West Elm | `#212121` (charcoal) | `#b8a99a` (sandstone) | `#e0d5c8` (warm linen) | Warm neutral replaces invisible charcoal |

### Component Integration

Don't call `getDarkBrandColor()` directly. Use `DS.darkColors`:

```jsx
const ctaBg = isDark ? DS.darkColors.brandCta : (brand.ctaColor || brand.uiColor);
<button style={{ backgroundColor: ctaBg, color: '#fff' }}>
```

---

## Dark Mode CSS Injection

Tailwind v4 uses `@layer` for specificity. Targeted overrides within layers are fragile.
Dark mode uses runtime `<style>` injection with `!important` to bypass layer ordering.

### How it works

1. `.patina-dark` wrapper on page content AND on modal/overlay rendering (separate divs -- modals render outside page content)
2. `<style>` tag inside each wrapper with high-specificity selectors
3. `.patina-dark * { color: inherit }` cascades text color through descendants

### Why not Tailwind `dark:`?

Dark mode is scoped to Patina and select design exploration patinas. A global `dark:` toggle would affect
Today. Adding `dark:` to every utility across all modes doubles the
token surface. Wrapper-scoped injection avoids all of this.

---

## Font Scale

Brands can set `fontScale` (e.g., MG = `1.22`) on the `<html>` root. All rem-based
sizes scale from this single value.

```js
// App.jsx -- applied on brand change
document.documentElement.style.fontSize = `${16 * brand.fontScale}px`;
```

**Rules:**
- All rem-based Tailwind classes scale automatically. No component changes needed.
- Fixed `px` font sizes are banned. A `font-size: 14px` ignores the multiplier.
- The scale affects everything rem-based -- fonts, padding, margins. Intentional: coherent zoom.

---

## Usage Patterns

### Receiving the DS Prop

Created once in App.jsx, threaded down via props.

```jsx
// App.jsx
const DS = useMemo(() => createDS(settings.stylingMode), [settings.stylingMode]);
<CheckoutPage DS={DS} brand={brand} ... />

// CheckoutPage.jsx
function CheckoutPage({ DS, brand, ... }) {
 return (
 <div className={DS.card.base}>
 <h2 className={DS.text.heading}>Shipping</h2>
 <input className={DS.input.inline} />
 </div>
 );
}
```

### Safe Token Access with Fallbacks

New tokens were added in the refactor. Components that might render before the DS
is fully initialized, or that might receive an older DS object, should use optional
chaining with a fallback:

```jsx
// Safe access — falls back gracefully if the token doesn't exist
<span className={DS?.text?.itemName || 'text-sm font-medium text-gray-900'}>
 {item.name}
</span>

<span className={DS?.text?.salePrice || 'text-red-600 font-medium'}>
 ${item.salePrice}
</span>

// For spacing and border tokens
<div className={DS?.spacing?.rowPadding || 'py-6'}>
<div className={DS?.border?.subtle || 'border-gray-200'}>
```

The fallback values should match the Today defaults so the component
degrades to the baseline look.

### Mode-Conditional Rendering

No token for what you need? Gate it behind a mode check:

```jsx
{DS.isPatina && (
 <div className="border-t border-gray-100 mt-2" />
)}
```

### Composing with Tailwind

DS tokens are Tailwind class strings. Compose naturally:

```jsx
// DS token + additional Tailwind classes
<div className={`${DS.card.base} mb-6 border-t-2`}>

// Conditional DS + Tailwind
<h2 className={`${DS.text.heading} ${isFirst ? 'mt-0' : 'mt-8'}`}>
```

### Don't Do This

Hardcoding classes that DS already provides:

```jsx
// WRONG -- hardcoded rounded corners bypass DS mode
<div className="bg-white border rounded-lg shadow-sm p-6">

// RIGHT -- DS decides the shape
<div className={DS.card.base}>

// WRONG -- hardcoded price styling ignores mode
<span className="text-xl font-bold text-gray-900">${price}</span>

// RIGHT -- DS controls how prices look per mode
<span className={DS.text.itemPrice}>${price}</span>
```

---

## Hard Rules

1. **No rounded corners in production modes.** Both Today and Patina are sharp.
 No `rounded-*` classes in production mode components.

2. **No green in site-facing UI.** No `green-*`, `emerald-*`, `lime-*`, `teal-*`.
 Use sky/blue for informational, amber for promotional, warm neutrals for success.

3. **DS tokens over raw Tailwind.** If a DS token exists for what you need, use it.
 Raw Tailwind is fine for layout/positioning that DS doesn't cover.

4. **Brand color via style, not className.** Brand colors are dynamic (9 brands)
 so they go in `style={{ backgroundColor: brand.uiColor }}`, not Tailwind classes.

5. **Patina tokens are safe to apply unconditionally.** They resolve to empty
 strings or sensible defaults in non-Patina modes.

6. **Use optional chaining for new tokens.** `DS?.text?.itemName || 'fallback'`
 ensures backward compatibility if a component receives an older DS object.

---

## See Also

- [PERSONAS.md](PERSONAS.md) — 17 named user personas whose test scenarios exercise these tokens across brands and modes
