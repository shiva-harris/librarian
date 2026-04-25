# ENGINEERING.md — Engineering Practices & Quality


> Created: 2026-03-14 | Last updated: 2026-04-05 | v1.0.8.66

> How a ~60,000-line checkout simulator ships 200+ versions in 5 weeks
> with minimal tests, no linter, no TypeScript, and no broken deploys.

---

## The Short Version

Solo developer + AI pair programming. Playwright test suite for critical paths,
human QA for everything else. This works because the app runs entirely client-side --
every state is reachable in seconds via `window.__PATINA`, and the domain expert
(Shiva) clicks through every change before merge.

This is not a production recommendation. It is a set of disciplines calibrated for
one person building a simulator at speed. Different constraints, different answers.

![Control Panel showing dev mode settings -- the primary interface for testing and iteration](../screenshots/control-panel-dev.png)

---

## Development Model

### How the Sausage Gets Made

Shiva Harris (checkout domain expert) + Claude Code (AI dev partner).

**Shiva provides:** Business rules, design direction, QA (every change is visually
verified in the browser across brands and modes), and architectural judgment -- what
to build, what to reject, what to rip out.

**The AI provides:** Code generation, refactoring, documentation drafting (all
human-reviewed), multi-file coordination (version bumps across 4 locations, changelog
entries, component registry updates).

**Quality gate:** The human looks at it in the browser. This works because there is
no backend -- the entire app is deterministic client-side state. Same URL, same output,
every time.

### Why This Works Here (and Wouldn't Elsewhere)

| Factor | Simulator | Production |
|--------|-----------|------------|
| One developer | Zero coordination overhead | Bus factor of 1 |
| Targeted tests | Playwright for critical paths; visual verification for the rest | Regression risk scales with team size |
| No TypeScript | Faster iteration, less ceremony | Type safety pays off with multiple contributors |
| AI pair | Domain expert + code generator = high throughput | Still needs human oversight for architecture |

---

## Version Discipline

`v0.MAJOR.MINOR.PATCH` -- 4 places, always in sync:

| Location | Format |
|----------|--------|
| `src/App.jsx` line 1 | `// Version: vX.X.X.X` |
| `index.html` meta tag | `<meta name="patina-version" content="..." />` |
| `package.json` | `"version": "X.X.X.X"` |
| `ControlPanel.jsx` | Hardcoded display string |

Every change bumps the version. 200+ entries in CHANGELOG.md, each with what changed,
why, and (for bugs) root cause. When something breaks, `git log` + CHANGELOG.md tells
you exactly when and why. No archaeology required.

---

## Documentation

20+ docs, each with a specific audience. Not an afterthought -- documentation is a
mandatory deliverable on every change.

| Document | Who reads it | What it covers |
|----------|-------------|----------------|
| CLAUDE.md | AI partner | Rules, architecture, conventions |
| ARCHITECTURE.md | Tech leads | State flow, hooks, DS, performance |
| ENGINEERING.md | You're here | Process, quality, discipline |
| TECHNICAL-STRATEGY.md | CTO | Lessons learned, production implications |
| DEV-GUIDE.md | Developers | Component map, hooks, data layer |
| USER-GUIDE.md | Demo presenters | Features, settings, workflows |
| BUSINESS-RULES.md | Product + Engineering | 37 sections of checkout rules |
| GLOSSARY.md | Everyone | 120+ checkout terms and acronyms |

The goal: when the developer is not in the room, the docs are. Any engineer, PM, or
exec can understand what Patina does without reading code.

---

## Code Quality

### What We Measure

| Metric | Value |
|--------|-------|
| Source lines | ~60,000 |
| Vite modules | 1,776+ |
| JSX components | ~174 |
| Runtime dependencies | 3 (React, ReactDOM, Lucide) |
| Data modules | 38 (~25,000 lines of static data) |
| Lazy-loaded components | 14 (core) + ~98 layout slot components |
| Product images | ~16,142 on disk |
| Registered images | ~16,440 |
| Settings | 80 runtime-configurable |

### What We Don't Measure

| Metric | Why |
|--------|-----|
| Test coverage % | Playwright covers critical paths; the human covers the rest. Chasing 80% coverage on a simulator would burn time better spent on features. |
| Lint violations | AI partner + human review enforce conventions. A linter catches formatting; it doesn't catch "this button does nothing" or "this looks wrong on West Elm." |
| Type coverage | No TypeScript. |

### Font Sizing: The `rem` Discipline

Hard rule: no `px` font sizes anywhere. Mark & Graham sets `fontScale: 1.22` on the
`<html>` root element for its 60+ demographic. A stray `font-size: 14px` would ignore
the multiplier and create inconsistent text. Every font size uses Tailwind's rem-based
classes (`text-sm`, `text-base`, etc.).

This extends to promo banners, trust badges, delivery labels, fine print -- everything.
The v0.9.99.38 audit caught and converted all remaining `px` font sizes.

**Testing:** After any font change, verify on Mark & Graham (1.22x scale). Text that
fits on Pottery Barn (1.0x) may overflow on MG.

### Dark Mode Contrast

Dark mode (v0.9.99.37-38) required systematic contrast verification:

1. Each brand's primary color evaluated against dark surfaces (colors that pass on white may fail on charcoal)
2. Alert banners need elevated contrast on dark backgrounds
3. Cross-brand sweep required -- each brand's color interacts differently with dark surfaces

### Testing Strategy

Five layers, each catching different things:

1. **Build step** -- Vite catches syntax errors, broken imports, JSX issues. If it builds, the code is structurally valid.
2. **Unit tests (Vitest)** -- 95 tests across 4 files covering pure utility functions: pricing calculations, eligibility logic, delivery window generation, URL parameter encoding. Run via `npm run test:unit`. Fast feedback loop (sub-second) for the functions that underpin cart totals, shipping rates, and deep linking.
3. **E2E tests (Playwright)** -- Automated checkout flows, patina rendering, accessibility, and regression. Details below.
4. **Visual verification** -- Every change verified in-browser. `window.__PATINA` makes any brand/mode/scenario reachable in one call. Master Card List renders 50-300 cards per brand cycling 40 attribute combos.
5. **Human QA** -- The domain expert catches what code can't: "this looks wrong," "this doesn't feel right," "WSI would never do this."

Every layer is idempotent and runs without AI assistance. The test harness, screenshot generator, and Playwright specs are standalone Node scripts — `node whatever.cjs` and walk away. Same inputs, same outputs, every time. Claude builds the tools; the tools run without Claude.

### Automated Testing

Playwright tests live in `tests/e2e/` (4 spec files):

| Spec file | What it covers |
|-----------|---------------|
| `checkout-flow.spec.js` | Cart-to-confirmation happy path, payment, address entry |
| `patina-rendering.spec.js` | All styling modes render without errors, DS tokens applied correctly |
| `regression.spec.js` | Previously-caught bugs that must never recur |
| `accessibility.spec.js` | WCAG 2.1 AA: focus traps, ARIA labels, contrast, keyboard navigation |

```bash
npx playwright test                    # Run all specs
npx playwright test --grep "checkout"  # Run one spec
```

**Standalone test harness:** `docs/tools/patina-matrix-tests.cjs` runs the full 16 personas
x 22 patinas matrix -- every persona through every styling mode, verifying render integrity
and catching patina-specific regressions. CI-friendly: exits with code 1 on any failure.

```bash
node docs/tools/patina-matrix-tests.cjs --fast   # Quick pass (skip screenshots)
node docs/tools/patina-matrix-tests.cjs          # Full run with validation
```

**Marketing screenshot generator:** `docs/tools/patina-matrix-screenshots.cjs` captures
the full persona x patina matrix as PNGs for documentation and stakeholder presentations.

### Code Splitting

1,776+ Vite modules, aggressively split:

- **14 core lazy components** -- modals, overlays, and heavy pages (`ConfirmationPage`,
  `PersonalizationModal`, `SignInModal`, `MasterCardList`, etc.) loaded on demand via
  `lazyRetry()` with stale-chunk recovery.
- **~98 layout slot components** -- the Atelier layout slot architecture supports 19
  experimental modes, with each patina's 4-9 components loaded as a separate chunk. No
  experimental code ships in the main bundle. See `docs/features/atelier/ATELIER.md`.
- **Chunk strategy:** each patina is isolated. Switching to a Atelier patina triggers a single
  lazy import per host component; the base bundle stays lean.
- **Cold chunk latency:** in dev mode (Vite), the first request for a lazy chunk is
  served on-demand and occasionally takes >1s under load. This is a dev-only artifact —
  production builds serve all chunks instantly from static assets. The test harness
  uses a retry-polling pattern rather than fixed waits to handle this gracefully.

### Type Safety Without TypeScript

No TypeScript -- but not typeless. JSDoc annotations provide IDE autocomplete and
inline documentation without compilation overhead:

- All `src/utils/` exports have `@param` and `@returns` JSDoc annotations
- `@typedef` definitions for shared data shapes: `NormalizedItem` (normalizeItem.js),
  `DeliveryGroup` (delivery.js)
- `PropTypes` on key components: `ErrorBoundary`, `CartItemRow`, `ProductCard`,
  `DeliveryDetailCard`
- `prop-types` added as a project dependency (v1.0.8.65)

The goal is dev-time feedback (red squiggles, hover docs) without the build-time cost
of a type system. For a solo developer + AI pair, this is the right trade-off -- the
AI reads JSDoc as well as TypeScript, and the human gets autocomplete in the editor.

---

## CI/CD

```
git push to main
  → GitHub Actions (.github/workflows/deploy.yml)
  → Node.js 22 + npm ci
  → npm run build (Vite → JS + CSS + hashed chunks → ./dist)
  → GitHub Pages artifact upload
  → Live at shiva-harris.github.io/patina/
```

Multiple deploys per day. No staging environment -- the live site IS staging.
Rollback: `git revert` + push. Under 2 minutes.

Zero deploy failures. The pipeline has never broken. Vite builds are deterministic.

### Stale Chunk Recovery

Vite produces hashed filenames. After a deploy, users with stale tabs get
`ChunkLoadError` because old chunks no longer exist. `lazyRetry()` catches this,
reloads once (30-second cooldown to prevent loops), and the fresh page loads the
new chunks automatically.

---

## PR Workflow

Every PR starts from a fresh branch off `origin/main`. Never reuse a merged branch --
squash-merges make the old branch diverge from main.

```bash
git fetch origin main
git checkout -b claude/<feature-name> origin/main
# make changes
git push -u origin claude/<feature-name>
gh pr create ...
```

Small PRs: 1-3 files. Squash merge to main. One commit per feature/fix.

---

## Technical Debt

**Zero items.** Resolved:

| Item | Resolution |
|------|-----------|
| `dangerouslySetInnerHTML` | All 6 HTML-string generators converted to React components. 39 call sites across 18 files now render JSX. |
| Dual-cart pattern | Unified scenario and builder carts into single source (`cart.cartItems` via `useCart`). Net -36 lines. |

---

## Architecture Audit Results

Periodic audits verify structural integrity across the codebase:

| Audit | Result | What it checks |
|-------|--------|---------------|
| WCAG 2.1 AA | 42/42 criteria pass | Contrast ratios, focus management, ARIA, keyboard nav, motion |
| Import audit | Clean | No broken imports, no circular dependencies, no dead code |
| Prop chain audit | All verified E2E | Every prop traced from App.jsx to consumer — DS + brand via `PatinaContext`, mutable state via props |
| DS patina flags | All present | Every `is*` boolean defined for every mode (no undefined property reads) |

These audits are manual but systematic -- run before major releases and after any
architectural change (new hook, new context, new layout slot).

---

## Dependencies

Three. That's it.

| Dependency | Why |
|------------|-----|
| React 18 | UI rendering |
| ReactDOM 18 | Required by React |
| Lucide React | Icons. Lightweight, tree-shakeable. |

No state library (`useReducer` + `useState` + React Context for read-only globals). No
CSS library beyond Tailwind v4 + a ~420-line token factory. No router (4 pages via
conditional rendering). No build tools beyond Vite.

Every dependency is maintenance burden, security surface, and a future upgrade that can
break things. Three dependencies = near-zero maintenance, no security advisories, and a
build that works identically in 2 years.

---

## Onboarding

For a new developer:

1. **CLAUDE.md** (15 min) -- Overview, rules, architecture
2. **ARCHITECTURE.md** (30 min) -- Technical deep-dive
3. **DEV-GUIDE.md** (20 min) -- Components, hooks, data
4. **`npm install && npm run dev`** (2 min) -- Working app at localhost:5173
5. **`window.__PATINA` in console** (5 min) -- Navigate to any state
6. **BUSINESS-RULES.md** (30 min) -- Domain knowledge
7. **GLOSSARY.md** (10 min) -- Checkout vocabulary

~2 hours to productive. The architecture is simple (one root component, three hooks,
static data) and the docs are thorough.

---

## Lessons

1. **Documentation-first works.** Docs update with every change. Anyone can understand
   the project without the developer present.

2. **Three dependencies is the right number.** Zero time on upgrades, patches, or
   compatibility.

3. **Version discipline is non-negotiable.** 200+ versions, every one traceable.

4. **Visual verification catches what tests miss.** For UI, a human looking at the
   screen catches more bugs per hour than unit tests.

5. **AI pair programming works -- with guardrails.** The AI is excellent at code gen and
   refactoring. It needs oversight for architecture and business rules. Left autonomous
   too long, it produces feature drift (things nobody asked for) and subtle compounding
   bugs.

---

*This documents the engineering practices of a simulator, not production recommendations.
Calibrated for a solo developer iterating at speed on a presentation tool.*
