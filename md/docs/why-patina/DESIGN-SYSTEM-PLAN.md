# Building the Patina Design System from Scratch


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

> **⚠️ Highly Hypothetical.** This document explores what a production design system
> *could* look like based on Patina's patterns. The actual complexity of converting
> Patina's exploratory code into a production system is unknown and likely
> significantly greater than what's outlined here. Treat this as a conversation
> starter, not a project plan.
>
> Tactical plan: how to take what Patina proved and build it for production.
> 8 weeks, 2-3 devs, 1 UX designer. Here's the roadmap.
>
> **Companion docs:** [DETAILED-REQUIREMENTS.md](../reference/DETAILED-REQUIREMENTS.md) (what to build),
> [BUSINESS-RULES.md](../reference/BUSINESS-RULES.md) (business constraints),
> [ACCESSIBILITY.md](../engineering/ACCESSIBILITY.md) (WCAG requirements)
>
> Last updated: v0.9.99.68

---

## Executive Summary

Checkout needs consistent, brand-aware, accessible components across 9 brands, multiple
visual modes, and dozens of UI patterns. Patina's `createDS()` already does this in ~420
lines. It works, it ships, it proves the architecture.

This doc is the plan for building the production version.

![Design system modes applied to the checkout page](../screenshots/animated/flow-ds-modes.gif)

*Today and Patina — the two production modes — applied live across the entire checkout.*

---

## Table of Contents

1. [What Patina Has Proven](#1-what-patina-has-proven)
2. [Architecture: Token-Based Design System](#2-architecture-token-based-design-system)
3. [The Token Taxonomy](#3-the-token-taxonomy)
4. [Brand Theming Layer](#4-brand-theming-layer)
5. [Component Inventory](#5-component-inventory)
6. [Accessibility as a First-Class Constraint](#6-accessibility-as-a-first-class-constraint)
7. [Build Plan: 8-Week Sprint](#7-build-plan-8-week-sprint)
8. [Migration Strategy](#8-migration-strategy)
9. [Governance & Contribution Model](#9-governance--contribution-model)

---

## 1. What Patina Has Proven

### The Token Object Model Works

`createDS(mode)` returns a plain JS object of Tailwind class strings. Components read
tokens instead of hardcoding classes.

- **Mode switching is one state change.** The entire app re-renders with the new visual language.
- **Brand theming is orthogonal.** DS = structure (corners, shadows, spacing). Brand = color. They compose.
- **Components are mode-agnostic.** `DS.button.primary()` returns the right classes. No mode checks in components.

![Today mode — flat, sharp, no shadows](../screenshots/annotated/annotated-ds-classic-labels.png)

*Today mode: flat, sharp, no rounded corners, no shadows. Clean and utilitarian.*

![Patina mode — warm, spacious, polished](../screenshots/annotated/annotated-ds-patina-labels.png)

*Patina mode: sharp edges like Today, but warm — lighter headings, softer dividers, generous spacing.*

### Brand Color Integration Is Solved

9 brands, every brand-colored element adapts automatically:
- `brand.uiColor` for buttons, headers, accents
- `getTextColor(bgColor)` auto-selects white/dark text by luminance
- Per-brand logos, favicons, font families
- No component hardcodes a brand color

### Two Production Modes — Today vs. Patina

| Mode | Philosophy | Corners | Shadows | Spacing | Typography |
|------|-----------|---------|---------|---------|------------|
| **Today** | Functional, editorial | Sharp (0) | None | Standard | Semibold headings |
| **Patina** | Warm, designer-quality | Sharp (0) | Soft (`shadow-sm`) | Generous | Light/medium headings |

Both production modes tested against: cart (empty + filled), checkout (all sections),
confirmation, 9 modals, NLA/XBO flyout, all 9 brands. Additional Atelier experimental
modes (38+) extend the token system with layout slots and patina-specific copy.

### Dark Mode Is Implemented (Patina Only)

Runtime CSS injection scoped to `.patina-dark`. Token object unchanged -- dark mode
is an overlay, not a fourth mode.

**Production implications:**
- Dark mode = CSS layer on top of existing tokens (no new tokens needed)
- Brand colors need adaptation (lighter tints for dark surfaces)
- Alert/error/info banners need contrast verification against dark backgrounds
- `fontScale` works identically in dark mode

### Hard Design Rules

| Rule | Rationale |
|------|-----------|
| **No green in site-facing UI** | Green is not in any WSI brand palette. Use sky/blue for info, amber for promo, warm neutrals for success. See [BUSINESS-RULES.md §34](../reference/BUSINESS-RULES.md#34-color-restrictions). |
| **No rounded corners in production modes** | Both Today and Patina are sharp. This is a brand identity decision, not a preference. |
| **No orphan words** | UI text must never wrap so that 1–2 words sit alone on a line. Widen the container or rewrite the copy. |
| **Minimum contrast: 4.5:1** | `text-gray-500` on white is the floor. See [ACCESSIBILITY.md](../engineering/ACCESSIBILITY.md). |
| **Brand color + white text must pass contrast** | `getTextColor()` handles this, but custom brand colors must be validated. |
| **No fixed pixel font sizes** | All font sizes use `rem`. MG's `fontScale` (1.22) on `<html>` root scales the entire UI; any `px` font size would be immune to this scaling. |

---

## 2. Architecture: Token-Based Design System

### Why Tokens, Not Component CSS

Bundled component CSS (CSS Modules, styled-components) breaks down when you need to:

1. **Switch modes at runtime.** One button, three visual treatments. Tokens: `DS.button.primary()`. Bundled CSS: three variant classes.
2. **Theme across 9 brands.** Tokens separate structure from color. They compose.
3. **Let designers iterate.** Change `DS.card.base` padding, every card updates. No per-component PRs.

### The Proposed Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    APPLICATION                           │
│                                                         │
│   Component reads DS.button.primary()                   │
│   Component reads brand.uiColor                         │
│   Component reads DS.card.base                          │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ┌───────────────────┐   ┌───────────────────────┐     │
│   │   DESIGN SYSTEM   │   │    BRAND THEME        │     │
│   │   (structural)    │   │    (chromatic)         │     │
│   │                   │   │                        │     │
│   │  createDS(mode)   │   │  getBrand(brandId)     │     │
│   │  → token object   │   │  → color, font, logo  │     │
│   │                   │   │                        │     │
│   │  Mode: today      │   │  Brand: pottery-barn   │     │
│   │        patina     │   │         west-elm       │     │
│   │        + atelier  │   │         williams-sonoma│     │
│   │                   │   │         ... 6 more     │     │
│   └───────────────────┘   └───────────────────────┘     │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                    TAILWIND CSS                          │
│   Utility classes resolved at build time                 │
└─────────────────────────────────────────────────────────┘
```

### How It Works in Practice

```jsx
// Component receives DS and brand as props (or context)
function CheckoutButton({ DS, brand, onClick, children }) {
  return (
    <button
      className={DS.button.primary()}
      style={{ backgroundColor: brand.uiColor, color: getTextColor(brand.uiColor) }}
      onClick={onClick}
    >
      {children}
    </button>
  );
}
```

Structure from DS. Color from brand. Text color auto-computed. No hardcoded colors,
no mode checks, no direct brand imports.

---

## 3. The Token Taxonomy

The DS token object is organized into **7 categories**. Each category contains named
tokens that resolve to Tailwind CSS class strings based on the active mode.

### 3.1 Buttons

Buttons are the highest-traffic interactive element. Five variants cover every use case:

| Token | Usage | Today | Patina |
|-------|-------|---------|--------|
| `DS.button.primary()` | Place Order, Checkout, main CTAs | `w-full font-bold py-4` | `+ tracking-wide` |
| `DS.button.secondary()` | Cancel, Back | White bg, gray border | Same as Today |
| `DS.button.flyout()` | Flyout footer actions | `w-full font-bold py-3 px-4` | Same as Today |
| `DS.button.dark()` | Modal confirm actions | Dark gray bg | Same as Today |
| `DS.button.outlined()` | Gift Options, secondary CTAs | Gray border, text | Same as Today |

**Key behavior:** `primary()` and `flyout()` accept a boolean parameter controlling
`w-full` vs `flex-1` for layout flexibility.

### 3.2 Cards

Cards contain content sections — order summary, checkout sections, item groups.

| Token | Usage | Today | Patina |
|-------|-------|---------|--------|
| `DS.card.base` | Checkout sections, generic cards | White bg, gray border, `p-6` | `p-7` (more padding) |
| `DS.card.summary` | Order summary sidebar | White bg, sticky | `bg-gray-50`, `shadow-sm` |
| `DS.card.summaryInner` | Summary without sticky | Same as summary, no sticky | Same |

### 3.3 Forms

Form tokens handle the significant visual difference between inline (underline) and
boxed (bordered) input styles:

| Token | Usage | Today | Patina |
|-------|-------|---------|--------|
| `DS.input.base` | Standard inputs | Full border box | Same |
| `DS.input.inline` | Checkout inline fields | Bottom-border only, transparent bg | Same (underline style) |
| `DS.input.inlineLabel` | Inline field labels | `11px uppercase tracking-wider` | Same |
| `DS.input.inlineSelect` | Select dropdowns | Bottom-border, transparent | Same |
| `DS.input.inlineSpacing` | Form section gaps | `space-y-4` | `space-y-5` (roomier) |

### 3.4 Typography

| Token | Usage | Today | Patina |
|-------|-------|---------|--------|
| `DS.text.heading` | Section headings | `text-xl font-semibold` | `font-medium tracking-tight` |
| `DS.text.subheading` | Sub-section headings | `font-semibold text-gray-700` | `font-medium text-gray-600` |
| `DS.text.body` | Body copy | `text-sm text-gray-600` | `text-gray-500 leading-relaxed` |
| `DS.text.small` | Fine print | `text-xs text-gray-600` | Same |
| `DS.text.label` | Form labels, bold text | `font-semibold text-sm` | Same |

### 3.5 Spacing

| Token | Usage | Today | Patina |
|-------|-------|---------|--------|
| `DS.spacing.section` | Between major sections | `space-y-6` | `space-y-8` |
| `DS.spacing.small` | Tight spacing | `space-y-2` | `space-y-3` |
| `DS.spacing.medium` | Moderate spacing | `space-y-3` | `space-y-4` |
| `DS.spacing.large` | Generous spacing | `space-y-4` | `space-y-5` |

### 3.6 Modals & Flyouts

| Token | Usage | Today | Patina |
|-------|-------|---------|--------|
| `DS.modal.overlay` | Background scrim | `bg-black/50` | Same |
| `DS.modal.container` | Modal body | White bg | Same |
| `DS.modal.header` | Modal header bar | Flex row, border-bottom | Same |
| `DS.modal.flyoutHeader` | Flyout colored header | Brand-colored bar | Same |
| `DS.modal.flyoutContainer` | Flyout shell | Fixed position, white | Same |

### 3.7 Patina Extras

Tokens that only activate in Patina mode — they resolve to empty strings in other modes,
so components can always use them without conditional checks:

| Token | Patina Value | Other Modes |
|-------|-------------|-------------|
| `DS.patina.divider` | `border-gray-100` | `border-gray-200` |
| `DS.patina.summaryBg` | `bg-gray-50` | `''` |
| `DS.patina.cardHeading` | `text-xl font-light text-gray-900` | `text-xl font-semibold` |
| `DS.patina.headerPadding` | `py-6` | `py-4` |
| `DS.patina.columnGap` | `gap-10` | `gap-8` |
| `DS.patina.summaryAccent` | `true` (enables brand accent line) | `false` |
| `DS.patina.summarySpacing` | `space-y-4` | `space-y-3` |

### 3.8 Mode Identifiers

Boolean flags for components that genuinely need mode-specific rendering logic:

| Token | Type | Purpose |
|-------|------|---------|
| `DS.mode` | `string` | `'currentDesign'` / `'patina'` (+ Atelier mode strings) |
| `DS.isCurrentDesign` | `boolean` | True only for Today |
| `DS.isPatina` | `boolean` | True only for Patina |

---

## 4. Brand Theming Layer

The brand theme is separate from the DS but composes with it. Every brand config object
includes:

```js
{
  id: 'pottery-barn',
  name: 'Pottery Barn',
  primaryColor: '#000000',
  uiColor: '#000000',        // May differ from primaryColor (e.g., WS uses black for UI, red for brand)
  fontFamily: 'Montserrat',
  logoPath: '/images/logos/pottery-barn.svg',
  faviconPath: '/images/favicons/pottery-barn.png',
  features: {
    bopis: true,
    shipToStore: true,
    whiteGlove: true,
    giftWrap: true,
    monogram: true,
    perishableFood: false,
  }
}
```

### Color Application Rules

| Element | Color Source | Notes |
|---------|------------|-------|
| Masthead logo | Brand logo SVG | Per-brand wordmark |
| Primary CTA buttons | `brand.uiColor` + `getTextColor()` | Background color from brand, text auto-calculated |
| Accent bars / borders | `brand.uiColor` at low opacity | `rgba(brand.uiColor, 0.1)` for tinting |
| Delivery group accents | Fixed per delivery type (not brand) | Gray, blue, violet, orange, etc. |
| Error states | `text-red-600` / `bg-red-50` | Never brand-colored |
| Legal links | `#11618c` (WSI Blue) | Consistent across all brands |

### Typography Per Brand

| Brand | Font Family | Weight Range |
|-------|------------|-------------|
| Pottery Barn | Montserrat | 300–700 |
| Williams Sonoma | Roboto | 300–700 |
| West Elm | DM Sans | 400–700 |
| PB Kids | Nunito Sans | 400–700 |
| PB Teen | Nunito Sans | 400–700 |
| Mark & Graham | Jost | 300–600 |
| Rejuvenation | Raleway | 300–700 |
| Green Row | Libre Franklin | 400–700 |
| Dormify | Oswald | 400–700 |

Fonts are loaded via Google Fonts `<link>` tags. Only the active brand's font needs to
be rendered (others can be lazy-loaded or tree-shaken).

---

## 5. Component Inventory

These are the components the DS must support. Each needs to work across both production
modes and 9 brands without component-level mode checks.

### Tier 1 — Build First (shared across all pages)

| Component | DS Tokens Used | Notes |
|-----------|---------------|-------|
| **Button** (5 variants) | `DS.button.*` | Primary, secondary, outlined, dark, flyout |
| **Card** (3 variants) | `DS.card.*` | Base, summary, summaryInner |
| **Form Input** (4 variants) | `DS.input.*` | Base, inline, select, label |
| **Modal** | `DS.modal.*` | Overlay, container, header |
| **Flyout** | `DS.modal.flyout*` | Side-panel variant of modal |
| **Typography** (5 levels) | `DS.text.*` | Heading, subheading, body, small, label |

### Tier 2 — Build Next (page-specific)

| Component | Page | DS Tokens Used |
|-----------|------|---------------|
| **Cart Item Row** | Cart | `DS.card.base`, `DS.text.*`, brand color for accents |
| **Delivery Group** | Cart, Checkout | `DS.spacing.*`, fixed delivery type colors |
| **Order Summary** | Cart, Checkout | `DS.card.summary`, `DS.patina.*` |
| **Address Form** | Checkout | `DS.input.inline*`, `DS.input.inlineLabel` |
| **Payment Form** | Checkout | `DS.input.inline*`, card type badges |
| **Confirmation Card** | Confirmation | `DS.card.base`, `DS.text.*` |

### Tier 3 — Build Last (specialized)

| Component | Page | Notes |
|-----------|------|-------|
| **Protection Plan Checkbox** | Cart | Brand-specific headlines, coverage modal |
| **Personalization Editor** | Modal | 3-step wizard, font preview |
| **Store Picker** | Flyout | Map/list with ZIP search |
| **Gift Options** | Modal | Per-item checkboxes, wrap toggle |
| **Address Book** | Modal | 100+ items, search, A-Z nav |
| **CYODD Calendar** | Checkout | Route-filtered date picker |

---

## 6. Accessibility as a First-Class Constraint

> Full criterion map: [ACCESSIBILITY.md](../engineering/ACCESSIBILITY.md)

The DS enforces accessibility. Individual components shouldn't have to think about it.

### Built Into the DS

| Concern | DS Responsibility | How |
|---------|------------------|-----|
| **Color contrast** | All `DS.text.*` tokens use gray-500+ on white (5.3:1 minimum) | Token values pre-validated |
| **Focus indicators** | Global `:focus-visible` outline in CSS | `2px solid #2563eb`, `2px offset` |
| **Reduced motion** | Global `prefers-reduced-motion` query kills all animations | Single CSS rule |
| **Touch targets** | Button tokens include `min-h-[44px]` padding | Built into `DS.button.*` |
| **Brand color safety** | `getTextColor()` ensures white/dark text passes contrast on brand bg | Luminance check |

### Required by Component Implementors

| Concern | Component Responsibility | Pattern |
|---------|------------------------|---------|
| **Focus trap** | All modals/flyouts must use `useFocusTrap` hook | Reusable hook, Tab/Shift+Tab cycling |
| **ARIA roles** | Modals: `role="dialog"`, `aria-modal`, `aria-label` | Checklist per component |
| **Escape to close** | All overlays close on Escape key | `useEffect` keydown handler |
| **Error announcements** | Errors use `role="alert"` | Live region pattern |
| **Icon labels** | Icon-only buttons have `aria-label` | Required prop |
| **Form labels** | All inputs have explicit `<label>` with `htmlFor` | No exceptions |

---

## 7. Build Plan: 8-Week Sprint

2-3 developers full-time. 1 UX designer for token values and review.

### Week 1–2: Foundation

**Goal:** Token architecture, brand theming, and Tier 1 components.

| Task | Owner | Deliverable |
|------|-------|-------------|
| `createDS(mode)` function with all 7 token categories | Dev 1 | `ds.js` — the single source of truth |
| `getBrand(id)` with all 9 brand configs | Dev 1 | `brands.js` — colors, fonts, logos, features |
| `getTextColor(bgColor)` luminance utility | Dev 1 | Auto white/dark text |
| Button component (5 variants) | Dev 2 | Consumes `DS.button.*` |
| Card component (3 variants) | Dev 2 | Consumes `DS.card.*` |
| Typography components | Dev 2 | Heading, Body, Label, Small |
| Accessibility CSS (focus, reduced-motion, skip-link) | Dev 2 | Global styles |
| **UX review:** Token values for both production modes | UX | Approve padding, font weights, spacing |

**Milestone:** A standalone Storybook (or equivalent) showing all Tier 1 components
across both production modes and 3 sample brands.

### Week 3–4: Forms & Modals

**Goal:** Tier 1 complete. Form system and modal/flyout shell working.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Form Input component (inline + boxed) | Dev 1 | Underline style (both modes) |
| Form Label component | Dev 1 | `DS.input.inlineLabel` |
| Select dropdown component | Dev 1 | `DS.input.inlineSelect` |
| Modal shell component | Dev 2 | Overlay + container + header, focus trap, Escape |
| Flyout shell component | Dev 2 | Slide-in variant, brand-colored header |
| `useFocusTrap` hook | Dev 2 | Reusable, saves/restores focus |
| **UX review:** Form field styling across modes | UX | Approve inline treatment |

**Milestone:** A working checkout form (address + payment) rendered in a modal and
flyout, across both production modes.

### Week 5–6: Page Components

**Goal:** Tier 2 components. Real page layouts consuming the DS.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Cart Item Row | Dev 1 | Image, details, price, delivery bar |
| Delivery Group component | Dev 1 | Fixed order, colored accents, icons |
| Order Summary sidebar | Dev 2 | Sticky, real-time totals, `DS.card.summary` |
| Checkout page layout (2-column) | Dev 2 | Main + sidebar, brand theming |
| Confirmation page layout | Dev 3 | Order details, delivery groups |
| **UX review:** Full page layouts in both production modes | UX | Spacing, hierarchy, brand feel |

**Milestone:** Cart → Checkout → Confirmation pages rendering with real DS tokens
and brand theming.

### Week 7–8: Specialized Components + Polish

**Goal:** Tier 3 components. Full system working end-to-end.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Address Book modal | Dev 1 | 100+ addresses, search, select |
| Payment modal | Dev 1 | Saved cards, brand display |
| Gift Options modal | Dev 2 | Per-item checkboxes, wrap toggle |
| Protection Plan checkbox | Dev 2 | Brand headlines, coverage modal |
| Inventory Resolution flyout | Dev 3 | Group summary, item detail, alternatives |
| Cross-brand testing (all 9 brands) | All | Bug bash |
| Accessibility audit (all components) | Dev 2 | WCAG 2.1 AA checklist |
| **UX review:** Complete flow walkthrough | UX | Final sign-off |

**Milestone:** Complete DS covering all checkout components, both production modes, all 9 brands,
WCAG 2.1 AA compliant.

### Timeline Summary

```
Week 1-2  ████████ Foundation (tokens, buttons, cards, typography)
Week 3-4  ████████ Forms & Modals (inputs, modal/flyout shells)
Week 5-6  ████████ Page Components (cart row, delivery group, summary, layouts)
Week 7-8  ████████ Specialized + Polish (address book, payment, inventory flyout)
```

**Total estimated effort:** ~400 points across 2–3 developers and 1 UX designer.

---

## 8. Migration Strategy

Incremental migration without breaking existing pages:

### Phase 1: Parallel Token Layer

1. **Import `createDS()` alongside the existing DS.** Don't replace anything yet.
2. **New components** consume the new token object.
3. **Existing components** continue using whatever they use today.
4. **No breaking changes.** Both systems coexist.

### Phase 2: Component-by-Component Migration

For each existing component:

1. **Map** old CSS classes to the nearest DS token
2. **Replace** hardcoded classes with token references
3. **Test** across both production modes (even if you only ship one mode initially)
4. **Verify** accessibility (contrast, focus, ARIA)

Migration order (highest impact first):

```
Buttons → Cards → Form Inputs → Typography → Modals → Page Layouts
```

### Phase 3: Retire the Old System

Once all components consume the new token object, remove the old DS files and utilities.
This should be a single, clean PR.

### Key Principle: Never Fork

The risk is ending up with two systems that drift apart. Prevent it:

- **One token file.** `createDS()` is truth. No component overrides, no `!important` hacks.
- **Brand color via style, not class.** Keeps brand color out of tokens. Otherwise: 9 brands x N modes x N colors = explosion.
- **Mode checks only in the DS.** Components never check mode. They read token values.

---

## 9. Governance & Contribution Model

### Who Owns What

| Role | Responsibility |
|------|---------------|
| **DS Lead (Dev)** | Token architecture, `createDS()` function, code review on token changes |
| **UX Design Lead** | Token values (padding, font weights, spacing, colors), mode definitions |
| **Component Engineers** | Building components that consume tokens, never modifying tokens directly |
| **Brand Ops** | Brand config (colors, logos, fonts) — changes go through DS Lead for validation |

### Contribution Rules

1. **Token changes require UX sign-off.** A developer cannot change `DS.card.base` padding
   without the design lead approving — the change affects every card on every page.

2. **New tokens require a real use case.** Don't add tokens speculatively. If only one
   component needs a value, it's not a token — it's a local style.

3. **No component-level mode checks.** If a component needs different behavior per mode,
   the DS should expose a new token or boolean — don't put mode-check logic in
   component code.

4. **Accessibility is non-negotiable.** Every new component must pass the WCAG 2.1 AA
   checklist before merge. See [ACCESSIBILITY.md](../engineering/ACCESSIBILITY.md) for the full criterion map.

5. **Test both production modes, all 9 brands.** Every PR that touches DS tokens or brand theming
   must include screenshots or Storybook captures across modes and at least 3 representative
   brands (PB, WS, WE is a good minimum — they have the most distinct color palettes).

### Review Checklist (for PR reviewers)

- [ ] Component uses `DS.*` tokens, not hardcoded Tailwind classes
- [ ] Brand color applied via `brand.uiColor` style prop, not hardcoded
- [ ] Text color uses `getTextColor()` when on brand-colored background
- [ ] No `rounded-*` classes in production modes
- [ ] No green (`green-*`, `emerald-*`, `lime-*`, `teal-*`) in site-facing UI
- [ ] Minimum contrast 4.5:1 on all text (gray-500+ on white)
- [ ] Focus indicator visible on keyboard navigation
- [ ] Modal/flyout has `role="dialog"`, `aria-modal`, `aria-label`, Escape handling
- [ ] All form fields have explicit `<label>` with `htmlFor`
- [ ] Icon-only buttons have `aria-label`
- [ ] Tested in Today and Patina modes
- [ ] Tested with at least PB, WS, and WE brands

---

## Appendix: Patina DS Source Reference

**`src/utils/ds.js`** -- ~420 lines. [`createDS(mode)`](src/utils/ds.js)

This is the reference implementation, not production code. But every token name and
mode-conditional value has been tested across hundreds of visual combinations. Start
from this, not from scratch.

### Quick Reference: Token Paths

```js
const DS = createDS('patina');

// Buttons
DS.button.primary()          // Main CTA (Place Order, Checkout)
DS.button.secondary()        // Cancel, Back
DS.button.flyout()           // Flyout footer actions
DS.button.dark()             // Modal confirm
DS.button.outlined()         // Secondary CTAs

// Cards
DS.card.base                 // Generic content card
DS.card.summary              // Order summary sidebar (sticky)
DS.card.summaryInner         // Summary without sticky

// Forms
DS.input.base                // Standard form input
DS.input.inline              // Checkout inline field
DS.input.inlineLabel         // Inline field label
DS.input.inlineSelect        // Inline select dropdown
DS.input.inlineSpacing       // Form section spacing

// Typography
DS.text.heading              // Section headings
DS.text.subheading           // Sub-section headings
DS.text.body                 // Body copy
DS.text.small                // Fine print
DS.text.label                // Bold labels

// Spacing
DS.spacing.section           // Between major sections
DS.spacing.small             // Tight
DS.spacing.medium            // Moderate
DS.spacing.large             // Generous

// Modals
DS.modal.overlay             // Background scrim
DS.modal.container           // Modal body
DS.modal.header              // Modal header
DS.modal.flyoutHeader        // Flyout brand-colored header
DS.modal.flyoutContainer     // Flyout shell

// Patina extras (empty string in other modes)
DS.patina.divider            // Soft border color
DS.patina.summaryBg          // Summary panel tint
DS.patina.cardHeading        // Light heading weight
DS.patina.headerPadding      // Extra breathing room
DS.patina.columnGap          // Wider column gap

// Mode checks
DS.isCurrentDesign           // true in Today
DS.isPatina                  // true in Patina
```

---

*This document is the "how to build the DS." For what the checkout must do, see
[DETAILED-REQUIREMENTS.md](../reference/DETAILED-REQUIREMENTS.md). For the business rules that
constrain the design, see [BUSINESS-RULES.md](../reference/BUSINESS-RULES.md). For accessibility
requirements, see [ACCESSIBILITY.md](../engineering/ACCESSIBILITY.md).*
