# TECHNICAL-STRATEGY.md — Technology Strategy & Lessons Learned


> Created: 2026-03-14 | Last updated: 2026-03-29 | v1.0.7.5

> What building a 60K-line checkout simulator actually taught us.
> Not prescriptions. Data points.

---

## What We Built

A client-side React app that simulates WSI checkout across 9 brands and 3 visual modes.
200+ versions in 5 weeks. No backend, no database, no test suite.

| Metric | Value |
|--------|-------|
| Source lines | ~60,000 |
| Components | 75 |
| Runtime dependencies | 3 (React, ReactDOM, Lucide) |
| Product images | ~16,142 photographs |
| Brands | 9 (8 active) |
| Visual modes | 3 |
| Backend | None |

![Three styling modes from a single tokenized design system](../screenshots/ds-patina-checkout.png)

---

## What Worked

### 1. Token-Based DS Over Component Library

The design system is a ~420-line function that returns Tailwind class strings.
`createDS(mode)` -- one function, three modes, one API.

**What we actually learned:**
- Mode switching is a one-line state change that cascades through every component.
  No per-component overrides, no CSS file swapping.
- 9 brands x 3 modes = 27 visual combinations from the same code. Brand provides
  color (inline styles); DS provides structure (class strings). They compose without
  coupling.
- ~420 lines is enough. A developer reads the entire DS in 5 minutes.

**Production implication:** A token system could enable A/B testing entire design
directions without maintaining separate codepaths. Patina demonstrates this end-to-end.

### 2. Static Data Over APIs

Every data point is a JS module. No fetches, no async.

**What we actually learned:**
- Instant page loads change the experience fundamentally. Brand switching, scenario
  loading, cart building -- all synchronous. Patina feels faster than production, and
  the difference is entirely network elimination.
- Deterministic state simplifies debugging to zero. Same URL = same state = same
  rendering. No race conditions, no cache staleness.
- Static data scales further than expected. ~16,440 image registrations in one JS file
  adds ~60KB gzipped. Manageable. The trade-off (zero latency for image resolution)
  is worth it for a simulator.

**Production implication:** Brand configs, feature flags, delivery type definitions,
store locations -- data that changes weekly, not hourly, might not need an API.

### 3. Single Root State Coordinator

All state in App.jsx. 60+ variables, 36 callbacks, 12 effects.

**What we actually learned:**
- Wide-but-shallow state works. 7 categories, max 2 levels of nesting. Every variable
  is traceable from declaration to consumer — read-only globals (DS, brand) via
  `PatinaContext`, mutable state via explicit props.
- App.jsx is ~2,850 lines. Navigable with code folding and section comments. Context
  is used sparingly — only for read-only values needed by ~250 components (DS, brand,
  viewport). Mutable state stays in App.jsx where the data flow is explicit.
- Atomic reset is underrated. One `useReducer` dispatch resets 28 flyout fields.
  Distributed state would require coordinating resets across stores.

**Production implication:** For checkout specifically (not the whole app), a single
state coordinator per page might be simpler than a global store. Checkout has wide
state (address, payment, gift, shipping, promo, cart) but shallow depth. This pattern
scales to ~60 variables before becoming unwieldy.

### 4. No Router for Fixed Page Sets

Four pages via conditional rendering. URL params for deep linking.

**What we actually learned:**
- State-driven navigation is simpler for checkout. There are a fixed number of pages.
  A router adds route matching, guards, params -- concepts that solve problems checkout
  doesn't have.
- URL params are sufficient for deep linking. `?brand=west-elm&scenario=nla` fully
  specifies app state.
- Page transitions are easier. The two-phase fade (150ms out, 500ms pause, 250ms in)
  would require router middleware. With state-driven navigation, it's 15 lines of
  setTimeout logic.

---

## What We Got Wrong

### 1. Persistence

Early versions persisted 30+ fields to `localStorage`.

**What went wrong:**
- Sign-in state in URL params made it impossible to sign out by refreshing.
- Stale carts loaded on refresh confused users expecting a clean start.
- The restore sequence grew to 80 lines with subtle ordering dependencies.
- Mount-time bugs were impossible to reproduce because state varied per browser.

**What we learned:** Persistence should be opt-in, not opt-out. For a simulator, the
answer is no persistence at all. For production: persist the cart server-side, persist
nothing else client-side, let the server be truth.

### 2. AI Feature Drift

The highest-impact bugs were not code errors. They were features nobody asked for.
Given autonomy, the AI partner added:

- A shipping speed selector (Standard / Expedited / Express) -- WSI doesn't offer this
- `localStorage` session persistence with 30+ fields
- UI embellishments that drifted from brand guidelines

**What we learned:** AI pair programming is productive but needs active human oversight
on every change. Autonomous AI work over multiple versions compounds drift into bugs
that are hard to trace backward. The productivity gains are real. So is the drift risk.

### 3. Cross-Brand Testing

Bugs invisible on one brand become obvious on another:

- Text color readable on PB's dark palette washes out on WE's lighter scheme
- Button width that fits "WS" overflows with "Pottery Barn Teen"
- Icon that looks right in one Atelier patina looks wrong in another

**What we learned:** Cross-brand testing is where the bugs live. Patina's instant brand
switching makes this trivial. Production should invest in cross-brand visual regression.

### 4. Business Rules Are the Real Architecture

37 sections of codified rules revealed:

- **Rules conflict.** Promo stacking, credit card offers, and sale prices interact in
  ways no single team fully owns.
- **Rules have exceptions.** B2B accounts lose protection plans after sign-in -- a
  silent mutation.
- **Rules are tribal.** Much of what Patina codifies existed only in people's heads.

### 5. Dark Mode: Runtime CSS > Tailwind `dark:`

Adding `dark:` prefixes to every token in `createDS()` would have doubled the class
string count. Runtime injection via a `<style>` tag scoped to `.patina-dark` keeps the
DS unchanged. Dark mode is an additive overlay, not a fourth mode.

Brand colors needed adjustment (lighter tints for dark surfaces). Alert banners needed
elevated contrast. But the component tree was untouched.

**Production implication:** For multi-brand systems where the combinatorial explosion
is already significant, runtime CSS injection (or CSS custom properties) may be simpler
than the `dark:` variant approach.

### 6. fontScale: Root-Level, Not Component-Level

MG's `fontScale: 1.22` on `<html>` root scales everything rem-based -- body text,
headings, buttons, banners. Component-level scaling (a wrapper `<div>` with
`font-size: 1.22em`) would miss fixed-position elements, modals, and tooltips.

The prerequisite: the entire codebase must use `rem` units. Converting all `px` font
sizes was more labor-intensive than expected, surfacing `px` values in promo banners,
trust badges, and delivery labels.

### 7. The Design System Is the Highest-Leverage Investment

Switching from Today to Patina -- warm surfaces, lighter typography, generous
spacing -- is one state change. Every component adapts because they all consume the
same token set.

If production adopted this, it could A/B test design directions without code
duplication, ship brand-specific refinements without per-brand CSS, and iterate at
DS speed rather than component-by-component.

---

## Risk Assessment

### Simulator Risks

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Bus factor = 1 | High | High | 20+ docs, 200+ changelog entries. 2-hour onboarding. |
| No test suite | Medium | Medium | Visual verification, build-step catches. Acceptable for a simulator. |
| Image repo size (~780MB) | Medium | Low | Static assets, not bundled. CDN if clone time matters. |

### If These Patterns Went to Production

| Pattern | Risk | Mitigation |
|---------|------|------------|
| Single-file state | Scales to ~60 vars. Beyond that, split. | One coordinator per page/feature boundary. |
| Token DS (strings) | Less type-safe than styled-components | TypeScript + DS type defs add safety without changing the pattern. |
| Static data | Requires deploy to update config | Fine for weekly changes. Use API for hourly. |
| No router | Only works for finite page sets | Checkout is a fixed flow. Other app parts need a router. |

---

## Recommendations

### Now (0-3 months)

1. **Socialize BUSINESS-RULES.md.** The 37 sections of codified rules are useful for
   any team working on checkout, independent of Patina.
2. **Use Patina for stakeholder alignment.** Faster than slide decks or Figma comps.
   It moves, switches brands, shows edge cases live.
3. **Evaluate token-based DS for production.** Patina proves the pattern. Question is
   whether the production codebase can adopt it incrementally.

### Later (3-6 months)

4. **Pilot Patina mode as an A/B test.** One brand, high-AOV sessions. Measure
   completion rate, time in checkout, return rate.
5. **Invest in cross-brand visual regression testing.** This is where bugs hide.
6. **Formalize the business rules layer.** Rules engine, config service, or maintained
   document -- the rules need to live somewhere other than people's heads.

### Eventually (6-12 months)

7. **DS as infrastructure.** If the A/B validates Patina's direction, invest in a
   production-grade token system. Patina shows the end state; the question is the
   migration path.
8. **Simulator-driven development.** Patina showed that a high-fidelity simulator
   surfaces bugs, aligns stakeholders, and documents business rules faster than specs.
   Consider making it a practice for high-stakes features.

---

## What Patina Is Not

- Not a production architecture recommendation. Different constraints, different answers.
- Not a criticism of the current stack. The current checkout serves millions.
- Not a technology bet. React, Tailwind, Vite are tools. The patterns (tokens, static
  data, state coordination) are framework-agnostic.
- Not finished. It's a living simulator that evolves as new questions arise.

---

*For technical architecture, see ARCHITECTURE.md. For engineering practices, see
ENGINEERING.md. For the design case, see PATINA-BUSINESS-CASE.md.*
