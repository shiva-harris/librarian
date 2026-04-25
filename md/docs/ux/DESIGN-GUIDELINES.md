# Design Guidelines — How Patina Looks and Why


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

> These are the design decisions we've made and the reasoning behind them.
> If you're touching anything visual, read this first. For implementation details,
> see [DEV-GUIDE.md](../engineering/DEV-GUIDE.md) and [DESIGN-SYSTEM.md](DESIGN-SYSTEM.md).

---

## Hard Rules

These are non-negotiable. They apply to every component, every page, every mode.
Break one and someone will catch it.

### 1. No Green on the Site

`green-*`, `emerald-*`, `lime-*`, `teal-*` — none of these belong in any site-facing UI.
No WSI brand uses green. It reads as off-brand the instant you see it.

| Instead of green for… | Use |
|----------------------|-----|
| Success / confirmation | Warm neutrals (`bg-gray-50 text-gray-800`) or stone tones |
| Informational banners | Sky/blue (`sky-50`, `sky-500`) |
| Promotional banners | Amber (`amber-50`, `amber-500`) or brand `uiColor` |
| Promo code success | Neutral pill (`bg-gray-100 text-gray-700`) |

**One exception:** The "Build a Cart" button in the Control Panel (developer tool, not site UI).

### 2. No Rounded Corners in Today or Patina

Rounded corners (`rounded-*`, `borderRadius`) are not used in production modes.

| Mode | Corners | design mode | Why |
|------|---------|---------|-----|
| **Today** | Sharp (0px) | None | Flat, crisp, utilitarian |
| **Patina** | Sharp (0px) | Subtle only | Warm and polished, never soft |

We chose sharp corners because soft corners dilute premium. These brands sell hand-finished
furniture and heirloom cookware — rounded corners and heavy design mode read as consumer tech,
not as home goods worth $4,000. Precise edges and honest materials are the brand.

### 3. No Orphan Words

Never let a line of UI text wrap so that only 1–2 words sit alone on the next line.
Every wrapped line must have at least 3–4 words.

**Fixes:** Widen the container, adjust `max-w-*`, or rewrite the copy.

**Applies to:** Headings, labels, descriptions, toasts, badges — any user-visible text.

### 4. Price Scanline in Product Grids

In any horizontal product carousel or grid (Trending Now, Recommendations, You May Also
Like), **prices must align on a consistent horizontal scanline** across all visible cards.

Two things break alignment:
1. Product names wrap to different line counts
2. Some cards have sale labels ("Sale", "Limited Time Offer") and others don't

**Fix:** Cards use `flex flex-col` with `flex-grow` on the name (pushes prices to bottom),
and the sale label line always reserves its height (`min-h-[16px]`) even when empty.

### 5. No Fixed Pixel Font Sizes

All text sizing must use rem-based Tailwind classes (`text-xs`, `text-sm`, `text-base`,
`text-lg`, `text-xl`, etc.) — never fixed pixel values like `text-[14px]` or `text-[11px]`.

**Why:** Some brands apply a `fontScale` multiplier (e.g., Mark & Graham at 1.22) via the
`<html>` root element's `fontSize`. Fixed pixel sizes bypass this scaling, creating
inconsistent text sizes within a page. Rem-based classes inherit the root scale correctly.

**Conversion reference:**

| Pixel | Rem Equivalent |
|-------|---------------|
| 10px | `text-[0.625rem]` (rare — prefer `text-xs`) |
| 11px | `text-xs` (0.75rem) |
| 12px | `text-xs` |
| 13px | `text-sm` (0.875rem) |
| 14px | `text-sm` |
| 16px | `text-base` (1rem) |

### 6. Price Display Hierarchy

In checkout item rows and cart item rows, prices follow a strict visual hierarchy:

| Element | Style | Purpose |
|---------|-------|---------|
| **Line total** | `text-lg font-bold` | Dominant — the number the customer cares about |
| **Unit price** | `text-sm font-medium` | Secondary — shown with "each" suffix when qty > 1 |
| **"each" suffix** | `text-sm` (same line as unit price) | Clarifies per-unit cost |
| **Strikethrough** | `line-through text-gray-400` | Original price when on sale |
| **Sale price** | `text-red-600` | Draws eye to savings |

The line total is always the most prominent number. Unit price is subordinate — it provides
context but never competes with the total.

### 7. Brand Color via Style, Not Class

Brand colors are dynamic (9 brands). Never hardcode them in Tailwind classes — use inline
styles: `style={{ backgroundColor: brand.uiColor }}`. The DS token system handles everything
else (buttons, cards, inputs), but color always comes from the brand object.

---

## Three Design Modes

The entire checkout experience re-patinas across both modes. Every component uses DS tokens
(`createDS(mode)`) instead of hardcoded Tailwind classes.

### Today — What We Ship Today

- Sharp corners, no design mode, no gradients
- `font-semibold` headings, standard spacing
- Bottom-border underline form inputs
- White page background, `border-gray-200` dividers
- This is the baseline. Everything else is a departure from it.

### Patina — The House Recommendation

- Sharp corners (like Today), but with generous spacing (+25-33% at every scale)
- `font-medium` headings instead of `font-semibold` — the content does the communicating, not the chrome
- `tracking-tight` on headings, `leading-relaxed` on body text
- Softer dividers (`border-gray-100` instead of `border-gray-200`)
- Warm summary panel (`bg-gray-50` with thin brand-colored accent line)
- Pure white page background — content comes forward
- Bottom-border underline inputs — less visual noise, less form fatigue
- Subtle `shadow-sm` only — no prominent elevation
- This is the mode we'd ship if it were our call. Spacious, design mode, quiet confidence.

Beyond these two production modes, **38 design exploration experimental modes** offer radically
different visual identities — from experimental design mode's drum machine aesthetic to editorial design mode's newspaper
typography. Each has its own design mode components, color palettes, and copy tone. See
`docs/features/design exploration/` for details.

---

## Typography

### Per-Brand Font Families

| Brand | Font Family | Character |
|-------|------------|-----------|
| Pottery Barn | Montserrat | Clean, geometric |
| Williams Sonoma | Roboto | Neutral, professional |
| West Elm | DM Sans | Modern, approachable |
| PB Kids | Nunito Sans | Friendly, rounded |
| PB Teen | Nunito Sans | Youthful, same as Kids |
| Mark & Graham | Jost | Elegant, design mode |
| Rejuvenation | Raleway | Architectural, thin |
| Green Row | Libre Franklin | Sustainable, grounded |
| Dormify | Oswald | Bold, collegiate |

### Typography Tokens by Mode

| Element | Today | Patina |
|---------|---------|--------|
| Section headings | `text-xl font-semibold` | `text-xl font-medium tracking-tight` |
| Subsection headings | `font-semibold text-gray-700` | `font-medium text-gray-600` |
| Body text | `text-sm text-gray-600` | `text-sm text-gray-500 leading-relaxed` |
| Form labels | `font-semibold text-sm` | Same (mode-independent) |

**Patina principle:** When your products are a $5,000 sofa and a hand-thrown ceramic vase,
the typography should step back. Light and medium weights let the content lead.

### Font Scale (Brand Scaling)

Some brands apply a `fontScale` multiplier to the `<html>` root element's `fontSize`
(via `document.documentElement.style.fontSize`). This scales all rem-based text proportionally.

| Brand | fontScale | Effect |
|-------|-----------|--------|
| Mark & Graham | 1.22 | 22% larger text — matches MG's elegant, spacious aesthetic |
| All others | 1.0 | Default browser sizing |

**Important:** The fontScale is applied at the document root level, not on a wrapper div.
This ensures `rem` units scale consistently across the entire page. Components that use
fixed pixel sizes (`text-[Xpx]`) will not scale — this is why the "No Fixed Pixel Font
Sizes" rule exists (see Hard Rule 5).

Promo banners and other elements that set their own font sizes must account for fontScale
to avoid double-scaling (e.g., a banner that sets `fontSize: '1.125rem'` will already be
scaled by the root multiplier).

---

## Spacing

| Scale | Today | Patina | Difference |
|-------|---------|--------|------------|
| Section gaps | `space-y-6` | `space-y-8` | +33% |
| Small gaps | `space-y-2` | `space-y-3` | +50% |
| Medium gaps | `space-y-3` | `space-y-4` | +33% |
| Large gaps | `space-y-4` | `space-y-5` | +25% |
| Card padding | `p-6` | `p-7` | +17% |
| Header padding | `py-4` | `py-6` | +50% |
| Column gap | `gap-8` | `gap-10` | +25% |

**Patina philosophy:** When someone has $8,000 of furniture in their cart, a dense layout
feels rushed. Generous whitespace says "we have room for you" — exactly the reassurance
they need before clicking Place Order.

---

## Color System

### Brand Colors

| Brand | Primary | CTA Override | UI Color |
|-------|---------|-------------|----------|
| Pottery Barn | `#000000` (black) | Crimson (checkout) | Derived from primary |
| Williams Sonoma | `#111827` (near-black) | Red (checkout) | Derived from primary |
| West Elm | `#212121` (charcoal) | — | Derived from primary |
| PB Kids | `#7B9EB8` (slate blue) | — | Derived from primary |
| PB Teen | `#2d4a2d` (forest green) | — | Derived from primary |
| Mark & Graham | `#2C1654` (deep purple) | — | Derived from primary |
| Rejuvenation | `#5C6B73` (slate gray) | — | Derived from primary |
| Green Row | `#454545` (medium gray) | — | Derived from primary |
| Dormify | `#FF6B6B` (coral) | — | Derived from primary |

### How Brand Color Flows

```
brands.js → primaryColor
 → ctaColor (optional, for checkout buttons)
 → getBrand() derives uiColor
 → Components use brand.uiColor for:
 • Button backgrounds
 • Flyout header bars
 • Delivery group accent borders
 • Toggle/checkbox accents
 • Active link highlights
```

### Functional Color Palette

| Purpose | Color | Never |
|---------|-------|-------|
| Informational | Sky/blue (`sky-50`, `sky-500`) | Green |
| Promotional | Amber (`amber-50`, `amber-500`) | Green |
| Urgency / sale | Red (`red-600`) | — |
| Success | Warm neutrals (`gray-50`, `gray-800`) | Green |
| Error | Red (`red-50`, `red-600`) | — |
| Disabled | Gray (`gray-300`, `gray-400`) | — |
| Brand accent | `brand.uiColor` (dynamic) | Hardcoded hex |

### Contrast Requirements

- Body text: `text-gray-500` minimum (4.5:1 on white) — never `text-gray-400`
- Interactive elements: brand `uiColor` must work as button, link, and accent simultaneously
- Focus indicators: visible on all backgrounds

---

## Dark Mode

Dark mode is available in Patina (opt-in via Ctrl+Shift+M), design mode (opt-in), and
always active in 9 always-dark design mode design exploration patinas (experimental design mode, boutique design mode, design mode, design mode,
design mode, design mode, design mode, design mode, experimental design mode). Today doesn't get
dark variants — they're baseline modes where dark mode would add complexity without
design value.

### Dark Mode Palette

Patina dark uses warm charcoal tones with brown/amber undertones. Cold blue-grays
(`gray-700`, `slate-800`, etc.) are never used — they look like someone turned on
dark mode in VS Code, not like a design decision someone actually made.

| Surface | Hex | Usage |
|---------|-----|-------|
| Page canvas | `#1a1714` | Main background — warm near-black with brown undertone |
| Card surface | `#242120` | Cards, sections, panels — distinguishable from canvas |
| Elevated surface | `#2e2a27` | Hover states, raised elements, active rows |
| Borders | `#3a3533` | Dividers, card borders — visible but quiet |
| Primary text | `#f5f0eb` | Body text, headings — warm off-white, never pure `#fff` |
| Muted text | `#b8a99a` | Labels, secondary info — warm taupe, not cold gray |

**The test:** Look at any surface. If the gray looks blue or purple on screen, it's wrong.
Every surface should feel like aged wood and design mode, not like a code editor.

### Brand Color Adaptation

Near-black brand colors (PB `#111827`, WE `#212121`) are invisible against the dark canvas.
`getDarkBrandColor()` returns `{ ui, cta }` per brand:

| Key | Purpose | Example |
|-----|---------|---------|
| `ui` | Accent borders, headers, decorative elements | Warm complementary tone |
| `cta` | Interactive buttons needing higher contrast | Brighter, more saturated variant |

Components reference `adaptedBrandColor` in dark mode instead of raw `brandColor`.
This ensures every brand remains identifiable without manual per-component overrides.

### Text and Accent Colors

| Element | Dark Mode Value | Notes |
|---------|----------------|-------|
| Links | Sky blue `#7db8d4` | Sufficient contrast on warm darks |
| Red / savings text | Salmon `#fca5a5` | Softer than `red-600` — legible on dark surfaces |
| Form control accents | Warm taupe `#b8a99a` | Replaces browser-default blue focus rings |
| Disabled text | Same muted text | Opacity reduction, not a separate color |

### Design Rules for Dark Mode

1. **No cold grays.** Patina
 dark is warm — the palette comes from aged wood and design mode, not from a code editor.

2. **Keep Tailwind color utilities on elements.** Do not strip classes like `text-red-600`
 or `bg-amber-50` from JSX to accommodate dark mode. The dark mode CSS layer uses
 `!important` overrides to adapt these automatically. Removing the class breaks the
 light-mode appearance.

3. **Accent color consistency.** Form controls (checkboxes, radio buttons, toggle switches,
 focus rings) all use warm taupe `#b8a99a` — never the browser's default blue.

4. **No pure white.** `#ffffff` is too harsh on dark backgrounds. Use `#f5f0eb` for primary
 text and `#b8a99a` for secondary. White surfaces (`bg-white`) are mapped to card surface
 `#242120` by the CSS layer.

5. **Borders stay subtle.** `#3a3533` is the standard — visible enough to define structure
 but not so bright that it competes with content.

---

## Cards and Containers

| Element | Today | Patina |
|---------|---------|--------|--------|
| Base card | `bg-white border p-6` | + `rounded-lg shadow-sm` | `bg-white border p-7` |
| Summary card | Same + sticky | + `rounded-lg shadow-lg` | `bg-gray-50 shadow-sm p-7` + accent line |
| Modal | `bg-white` | + `rounded-xl shadow-2xl` | `bg-white` |
| Flyout | Slide-in, `shadow-2xl` | + `rounded-l-xl` | Slide-in, `shadow-2xl` |

**Patina summary panel:** Warm `bg-gray-50` background with a thin brand-colored accent
line at the top. Not white (differentiated from content cards), not heavily shadowed
(quiet, not competing for attention).

---

## Buttons

| Type | Styling |
|------|---------|
| Primary CTA | `font-bold py-4`, opacity hover |
| Secondary | White bg, `border-2 border-gray-300` |
| Flyout action | `font-bold py-3 px-4`, opacity hover |
| Dark | `bg-gray-800` |
| Outlined | `border-2 border-gray-800`, bg hover |

**Color rule:** Button tokens never include color — components apply `brand.uiColor` via
inline style for brand consistency across all 9 brands.

---

## Form Inputs

Two styles coexist, and they serve different purposes:

### Standard (Modals)
Boxed inputs with borders — used in address book, payment, gift modals. Mode-independent.

### Inline (Checkout Page)

| Mode | Style | Why |
|------|-------|-----|
| Today / Patina | Bottom-border underline, transparent bg | Reduces visual noise and form fatigue |

**Why underline inputs for Patina:** Checkout is where form fatigue kills conversions.
Every bordered box is visual noise. Underline inputs feel less like paperwork and more
like a conversation — lighter forms for a high-stakes moment.

---

## Delivery Groups

Items are grouped by delivery method, displayed fastest-to-slowest. Each group has:

- **Accent border:** 3px left border in a distinct color per delivery type
- **Icon:** Lucide icon (or custom WhiteGloveIcon at 28px, others at 17px)
- **Delivery window:** Concrete date range, not vague estimates
- **Today exception:** Icons hidden, border already serves as visual differentiator

| Delivery Type | Accent Color | Icon |
|---------------|-------------|------|
| BOPIS | Brand color | Store |
| Ship to Store | Blue | Building2 |
| Ship to Home | Gray | Truck |
| Perishable | Teal | Snowflake |
| Doorstep | Amber | DoorOpen |
| White Glove | Purple | WhiteGloveIcon |
| Digital | Sky | Mail |
| Free Swatches | Rose | Palette |
| Backordered | Orange | Clock |

---

## Product Cards

### In Carousels (ProductCarousel.jsx)

- Fixed-width cards: `w-[160px]` / `sm:w-[200px]` / `md:w-[240px]`
- Square image containers with `overflow-hidden` for hover scale effect
- Bestseller badge: top-left, white bg, small text
- Favorite heart: bottom-right, white/80 bg, rounded
- Product name: `line-clamp-2`, `flex-grow` (pushes price to bottom)
- Sale label: always reserves `min-h-[16px]` even when empty
- Price: anchored to card bottom, aligned across all cards (scanline rule)

### In Flyout (ProductCard.jsx)

- Full-tile clickable cards (not truncated)
- 2px brand-colored hover/selected borders
- Per-card CTA: "Replace with this item" or "✓ Continue with this item"

---

## UX Principles

### Progressive Disclosure

Don't show everything at once. Reveal complexity as the customer needs it:

1. **Collapsed sections** — Gift options behind a button, not inline
2. **Flyout panels** — Keep cart visible as context while resolving problems
3. **Modal depth** — Address book, payment selection as overlays
4. **Inline expansion** — Protection plan details expand in place
5. **Conditional sections** — SMS, multi-ship, rush shipping only when relevant

### Visual Hierarchy (Checkout)

Information is ordered by decision sequence:

1. Delivery address (where)
2. Items with delivery dates (what and when)
3. Shipping speed (how fast)
4. Payment (how to pay)
5. Order summary (how much)
6. Place Order (commit)

### Error Recovery

- **NLA/XBO flyout:** One problem at a time, alternatives offered, clear action language,
 group summary first, toast confirmations after each resolution
- **Form validation:** Immediate inline feedback (not post-submit)
- **Destructive actions:** Confirmation popovers ("Leave checkout?"), removal toasts
- **Place Order:** Validation gate checks all required fields before submission

### Cognitive Load Reduction

- **Recognition over recall:** Full addresses (not just "Home"), card art, item images,
 concrete delivery dates (not "standard shipping")
- **Smart defaults:** Standard shipping pre-selected, default address pre-filled,
 primary payment method pre-selected
- **Consistent patterns:** Side-panel modals, inline toggles, delivery group accents,
 sticky sidebars, brand-colored CTAs — once learned, they work everywhere

---

## Responsive Design

| Viewport | Layout | Key Differences |
|----------|--------|----------------|
| Desktop (1440px) | Two-column: content + sticky sidebar | Full site chrome, utility bar |
| Tablet (768px) | Responsive, sidebar adjusts | Some elements stack |
| Mobile (375px) | Single-column, sidebar becomes inline | Touch targets ≥44×44px, no horizontal overflow |

**Rules:**
- No horizontal overflow at 375px viewports
- Sticky elements reposition (sidebar → inline on mobile)
- Desktop-only elements hidden on mobile (utility bar, multi-column footer)
- Touch targets minimum 44×44px

---

## Details Boxes (Personalization, Gift Cards, Gift Messages)

Two visual treatments controlled by `detailsStyle` setting:

| Style | Look |
|-------|------|
| `current` | Plain — matches surrounding content |
| `styled` | 3px left border in `brand.uiColor`, tinted background, logo-font header with icon, ring on color swatches, indented quote for messages |

---

## Summary: The Design Language

| Principle | Today | Patina |
|-----------|---------|--------|--------|
| Personality | Clean, utilitarian | Modern, elevated | Warm, polished |
| Corners | Sharp | Rounded | Sharp |
| design mode | None | Prominent | Subtle only |
| Spacing | Standard | Standard | Generous (+25–33%) |
| Typography weight | Semibold | Semibold | Medium |
| Form inputs | Underline | Boxed | Underline |
| Page background | Gray-50 | Gradient | Pure white |
| Divider color | Gray-200 | Gray-200 | Gray-100 |
| Dark mode | — | — | Warm charcoal palette |
| Overall feel | "Gets the job done" | "Feels current" | "Takes its time" |

---

*If you're adding a design rule, put it here first. Then implement it. This document
is the spec — the code follows.*
