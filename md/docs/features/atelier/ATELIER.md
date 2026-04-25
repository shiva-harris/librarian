# The Atelier Framework


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

Atelier is the layout slot architecture that allows Patina to render the same checkout
data through different visual modes without modifying business logic. It supports 22
styling modes across 9 brands (198 visual combinations) from a single component tree.
A new patina requires ~1,100 lines of code and takes 2–4 hours to implement, including
layout components, patina-specific copy, dark mode, WCAG compliance, and code splitting.

---

## Why It Exists

A design system that claims to be "flexible" and "brand-agnostic" needs to demonstrate
it in running code. Atelier demonstrates it by rendering 19 distinct visual identities
on top of the same token layer, the same components, and the same data.

The framework answers a practical question: can this design system handle a completely
different visual identity without restructuring the codebase? If it can render checkout
as a brutalist grid, a vaporwave boutique, a newspaper front page, and a luxury
editorial — all passing WCAG 2.1 AA, all working on mobile — then the answer is yes.

This has direct business applications. Brand acquisitions, seasonal themes, white-label
partnerships, and A/B design explorations all require the same capability: swap the
visual layer without touching business logic. Atelier is the mechanism that makes that
swap a configuration change rather than a rewrite.

---

## How It Works

Atelier is four layers, each independent, each doing one job.

### Layer 1: Design System Tokens (`ds.js`)

`createDS(mode)` is the foundation — a pure function that takes a mode string and
returns a flat object of ~200 Tailwind class strings organized into 10 categories:
buttons, cards, text, spacing, borders, backgrounds, inputs, modals, page-level
tokens, and Patina-specific warm tokens.

```javascript
createDS('patina') → {
  mode: 'patina',
  isCurrentDesign: false, isPatina: true,
  isGalleria: false,
  isSlab: false, isMeadow: false, isZen: false,
  // ... 19 patina flags total
  isDark: false,
  button: { primary: (fullWidth) => '...', flyout: (flex) => '...' },
  card: { base: 'bg-white border border-gray-200 p-7', ... },
  text: { heading: '...', body: '...', itemPrice: '...', ... },
  // ~200 tokens across 10 categories
}
```

Three design decisions make this work:

**Tokens are strings, not objects.** `DS.card.base` resolves directly to a className
string. No runtime CSS generation, no style object construction, no theme provider.
Components apply tokens with `className={DS.card.base}` and move on.

**Mode detection via boolean flags.** Every patina gets a flag (`DS.isNeon`,
`DS.isSlab`, `DS.isBroadsheet`). Components that need mode-specific behavior check
a flag. Components that don't just apply tokens and never know which mode they're
rendering. This is the separation that makes the whole thing work — most components
are mode-unaware.

**`isDark` unifies dark mode across all patinas.** Patina and Galleria offer opt-in
dark mode (Ctrl+Shift+M). Several Atelier patinas are always dark — Shadows, Cast Iron, and others. `isDark` is true for all of them, so dark-mode logic in
components works identically whether dark mode was toggled or is inherent to the patina.
Brand colors that would disappear on dark surfaces get adapted through
`getDarkBrandColor()` — near-black Pottery Barn becomes parchment, Williams-Sonoma
becomes burnished gold, each choice informed by the brand's material identity.

**Brand color stays separate from DS.** The token layer provides structure. Brand
color flows through `style={{ backgroundColor: brand.uiColor }}`. This keeps the
token set brand-agnostic — any of 198 brand-mode combinations works without
cross-contamination.

### Layer 2: Layout Slots

This is the architectural innovation. Everything else is infrastructure. Layout slots
are why Atelier can produce genuinely different visual identities rather than just
re-patinaed versions of the same layout.

Five host components in the main component tree — `CartItemRow`, `CartOrderSummary`,
`DeliveryGroup`, `ProductCarousel`, and `DeliveryDetailCard` — serve as rendering
slots. Each checks DS patina flags at the top of its render function. If an Atelier patina
is active, the host early-returns with a lazy-loaded alternate component from
`src/layouts/{patina}/`. Same props, same data, completely different rendering.

```javascript
// CartItemRow.jsx — delegation pattern (simplified)
const LAB_PATINA_MAP = {
  isSlab: SlabCartItemRow,
  isMeadow: MeadowCartItemRow,
  isZen: ZenCartItemRow,
  isBubblegum: BubblegumCartItemRow,
  // ... 12 entries total
};

for (const [flag, Component] of Object.entries(Atelier_PATINA_MAP)) {
  if (DS?.[flag]) {
    return (
      <Suspense fallback={<div className="py-8" />}>
        <Component item={item} brand={brand} DS={DS} /* ...same props */ />
      </Suspense>
    );
  }
}

// If no Atelier patina is active, render the standard CartItemRow below
```

The `LAB_PATINA_MAP` loop replaced what would have been a 19-branch ternary chain.
Galleria — the original flagship Atelier patina — still uses an explicit
`DS.isGalleria` check above the loop since it predates the pattern and Galleria has 9 slots (extra checkout, confirmation, modal,
and furniture overrides) beyond the standard 5.

**Directory structure:**

```
src/layouts/
├── galleria/       9 slots (cart + checkout + confirmation + modals + furniture)
├── slab/           5 slots
├── meadow/         5 slots
├── zen/            5 slots
├── bubblegum/      5 slots
├── shadows/        5 slots
├── mainframe/      5 slots
├── bauhaus/        5 slots
├── solarpunk/      5 slots
├── millennium/     5 slots
├── broadsheet/     5 slots
├── leather/        5 slots
├── carbon-steel/   5 slots
└── cast-iron/      5 slots
                   (and additional Atelier patinas)
```

**Code splitting makes this free.** Every layout component is a `React.lazy()` import.
Each patina forms its own Vite chunk, loaded on demand. When a user views checkout in
Patina mode, the other 18 patinas contribute zero bytes to the bundle. When they switch
to Broadsheet, only Broadsheet's 5 components load — a single async chunk, typically
under 50KB.

This is the key insight: unlimited visual exploration at zero performance cost for the
modes you're not using. The ~98 layout components could be 980 and it wouldn't affect
initial load time.

### Layer 3: Patina Copy (`patinaCopy.js`)

Visual identity isn't just layout and color — it's voice. A cyberpunk terminal
doesn't say "Shopping Cart." It says "ACTIVE_REQUISITION // PENDING." A pastoral
meadow patina doesn't say "Place Order." It says "Complete Your Harvest."

`getPatinaCopy(DS, key)` is the centralized copy lookup. Each patina defines only the
copy keys it wants to override. Missing keys return `null`, signaling the component
to use its default text.

```javascript
getPatinaCopy(DS, 'cart.heading')      || 'Shopping Cart'
getPatinaCopy(DS, 'checkout.placeOrder') || 'Place Order'
```

The pattern is deliberately simple: one function, one registry, one fallback. No
i18n library, no context provider, no key hierarchy. Components don't know or care
whether the active patina customizes a given string — they ask, get an answer or null,
and render accordingly.

~200 copy keys across 19 patinas, covering cart headings, checkout labels, empty-state
messages, furniture checkout copy, error messages, and confirmation page text. Each
patina's tone is distinct and internally consistent — Mainframe speaks in COBOL-era
procedural language, Bubblegum uses exclamation points liberally, Broadsheet writes
like a newspaper editor. The copy registry lives entirely in `patinaCopy.js` (~2,350
lines), with tone guidelines documented in
[PATINA-COPY-INVENTORY.md](PATINA-COPY-INVENTORY.md).

A batch variant `getPatinaCopyBatch(DS, keys)` fetches multiple keys at once for
components that need several strings. ~130 call sites across 21 component files.

### Layer 4: CSS Identity

Each patina gets a CSS class on the page wrapper (`.neon`, `.slab`, `.wasteland`,
`.galleria-dark`). This class scopes patina-specific CSS that Tailwind can't express:

- **Font families** loaded via Google Fonts in `index.html` (multiple font families serve
  all modes — Inter for Galleria, and distinct typefaces for each Atelier patina)
- **Scrollbar styling** — each patina gets custom scrollbar styling appropriate to its aesthetic
- **Background treatments** — gradients, textures, animations
- **Patina image filters** — CSS `filter` on product images per patina (Shadows desaturates,
  others add sepia, contrast, or hue shifts to match their aesthetic)
- **Custom animations** — scanline overlays, gradient shifts, typewriter effects — each
  patina's animation vocabulary matches its visual identity

Dark mode is also a CSS concern. Runtime injection via `<style>` tag, scoped to wrapper
classes (`.patina-dark`, `.galleria-dark`, and patina-specific selectors). No Tailwind `dark:` prefix — with all modes
and 9 brands, adding `dark:` variants to every token would double the class string count
for minimal benefit. The CSS overlay approach keeps the token object unchanged.

---

## Speed: Building a New Patina

How fast can you go from "what if checkout looked like a 1970s newspaper?" to a working,
accessible, code-split patina that handles every checkout flow?

Here's the actual work:

| Step | What | Lines |
|------|------|-------|
| 1. Mode flag in `ds.js` | Add boolean flag + `isDark` if always-dark | ~10 |
| 2. Five layout components | Cart item, delivery group, order summary, product carousel, delivery detail card | ~200 each |
| 3. Copy keys in `patinaCopy.js` | Cart heading, checkout labels, empty states, confirmation copy | ~20 |
| 4. CSS class in `index.css` | Font, scrollbars, background, image filter | ~15 |
| 5. Radio button in `ControlPanel.jsx` | Add to ATELIER section | ~5 |
| 6. Lazy imports in 5 host components | Wire `React.lazy()` + add to `LAB_PATINA_MAP` | ~5 each |

**Total: ~1,100 lines of code. Time: 2-4 hours.**

The result is not a toy. It's a fully functional checkout patina that:
- Passes WCAG 2.1 AA (5:1 contrast minimum for body text)
- Supports dark mode (inherent or opt-in)
- Works on mobile (375px)
- Handles every checkout flow (guest, signed-in, B2B, furniture, BOPIS)
- Is code-split into its own Vite chunk
- Has its own copy voice
- Works across all 9 brands

The speed comes from the layers doing their jobs. You never touch business logic,
state management, data flow, or accessibility infrastructure. You write rendering
code and copy. Everything else is inherited.

---

## What It Proves

**A design system CAN be genuinely mode-agnostic.** Not "we could theoretically
support multiple modes" — here are 22 of them running in production, right now, on
the same data.

**Visual identity is a rendering concern, not a data concern.** Cart items, delivery
groups, pricing, and order totals are identical across all modes. The only things
that change are how they're drawn and what they're called. This separation is clean
enough that a new patina never needs to understand cart state, payment logic, or
inventory resolution.

**You can explore radically different design directions without committing to one.**
When stakeholders ask "what would our checkout look like if we went more editorial?"
you don't mock it up in Figma and guess. You open Galleria. "More playful?" Bubblegum.
"More premium and minimal?" Zen. The conversation moves
from hypothetical to concrete in seconds.

**Code splitting means zero performance cost for unused patinas.** ~98 layout slot
components across 19 directories, and they add exactly zero bytes to the initial
bundle. Only the active patina loads. This is not a clever optimization — it's a
structural property of the architecture. You could add 50 more patinas and the
production bundle wouldn't grow by a single byte.

**Accessibility infrastructure serves every patina for free.** Focus traps, ARIA
attributes, keyboard navigation, `prefers-reduced-motion` support, screen reader
text — all of it lives in the host components and shared utilities. Every new patina
inherits the full WCAG 2.1 AA compliance stack without writing a single `aria-`
attribute.

---

## The Numbers

| Metric | Value |
|--------|-------|
| Total styling modes | 41 (2 production + 39 experimental) |
| Layout slot components | ~195 across 38+ patina directories |
| Design system tokens | ~200 Tailwind class strings across 10 categories |
| Patina-specific copy keys | ~200 per patina across 19 patinas |
| `getPatinaCopy` call sites | ~130 across 21 component files |
| Brand-mode combinations | 369 (9 brands x 41 modes) |
| Lines to add a new patina | ~1,100 |
| Time to add a new patina | 2-4 hours |
| Performance cost per unused patina | 0 bytes |
| Built in | 5 weeks, 1 person + Claude |

---

## Architecture Diagram

```
                    ┌─────────────────────────────────────────────┐
                    │              App.jsx (state)                │
                    │  cart, brand, settings, payment, modals     │
                    └──────────────────┬──────────────────────────┘
                                       │
                              createDS(mode, opts)
                                       │
                    ┌──────────────────▼──────────────────────────┐
                    │          DS Token Object (~200 tokens)       │
                    │  flags: isGalleria, isSlab, isDark, isPatina ...   │
                    │  tokens: button, card, text, spacing, bg ... │
                    └──────────────────┬──────────────────────────┘
                                       │
              ┌────────────────────────┼────────────────────────┐
              │                        │                        │
     ┌────────▼────────┐    ┌─────────▼─────────┐    ┌────────▼────────┐
     │  Host Component  │    │  Host Component    │    │  Host Component  │
     │  CartItemRow     │    │  DeliveryGroup     │    │  OrderSummary    │
     │                  │    │                    │    │                  │
     │  if DS.isSlab →  │    │  if DS.isSlab →   │    │  if DS.isSlab → │
     │  SlabCartItemRow │    │  SlabDeliveryGroup │    │  SlabOrderSummary│
     └────────┬─────────┘    └─────────┬─────────┘    └────────┬────────┘
              │                        │                        │
              ▼                        ▼                        ▼
     ┌─────────────────────────────────────────────────────────────────┐
     │                    src/layouts/{patina}/                         │
     │  React.lazy() ─── separate Vite chunk ─── loaded on demand     │
     └─────────────────────────────────────────────────────────────────┘
              │
              │  getPatinaCopy(DS, key)
              ▼
     ┌─────────────────────────────────────────────────────────────────┐
     │                    patinaCopy.js                                │
     │  ~200 keys × 19 patinas ── returns string or null ── fallback  │
     └─────────────────────────────────────────────────────────────────┘
```

---

## For Further Reading

- Individual patina documentation: `docs/features/atelier/{patina}/REQUIREMENTS.md`
- Patina copy tone guide: [PATINA-COPY-INVENTORY.md](PATINA-COPY-INVENTORY.md)
- Design system token reference: [DESIGN-SYSTEM.md](../ux/DESIGN-SYSTEM.md)
- Layout slot architecture: [ARCHITECTURE.md](../engineering/ARCHITECTURE.md) (Layout Slot Architecture section)
- Token factory source: `src/utils/ds.js`
- Copy registry source: `src/data/patinaCopy.js`
