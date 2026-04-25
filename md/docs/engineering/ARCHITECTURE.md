# ARCHITECTURE.md — Technical Architecture


> Created: 2026-03-13 | Last updated: 2026-04-05 | v1.0.8.66

> For code reviewers and anyone deciding if these patterns scale.
> You know what React is. This doc tells you why we used it this way.
>
> See also: [DEV-GUIDE.md](DEV-GUIDE.md) for component implementation details,
> [ACCESSIBILITY.md](ACCESSIBILITY.md) for WCAG compliance details.

---

## The Thesis

A checkout simulator this large (60K lines, ~174 JSX components, 9 brands, 41 visual modes)
can remain maintainable without Redux, React Router, or a component library -- as long
as state boundaries are clean and the data layer is static.

| Metric | Value |
|--------|-------|
| Source lines | ~60,000 |
| Components | ~174 JSX files |
| Data files | 38 modules (~25,000 lines) |
| Product images | ~16,000 on disk, ~16,440 registered |
| Brands | 9 (8 active) |
| Visual modes | 41 (2 production + 39 design exploration patinas) |
| design mode components directories | 36 (one per design mode) |
| Settings | 92 runtime-configurable |
| Lazy-loaded chunks | 24+ (plus ~195 design mode components components) |
| Runtime dependencies | 3 (React, ReactDOM, Lucide) |

---

## Why These Choices

Every decision traces back to one constraint: this is a **presentation tool**, not
production software. Optimize for iteration speed and demo flexibility, not team scale
or operational resilience.

| Decision | Why |
|----------|-----|
| No router | 4 pages, no sub-routes. State-driven navigation + URL params. A router adds concepts that solve problems checkout doesn't have. |
| No state library | Wide (60+ vars) but shallow (max 2 levels deep). Redux/Zustand would add indirection without reducing complexity. |
| No backend | Every data point is a JS module. Deterministic, instant, works offline. A server would add latency to what needs to feel instant. |
| No component library | Tailwind + a ~1,645-line token factory covers it. A component library would impose spacing/color opinions that conflict with 41-mode switching. |
| No TypeScript | One developer + AI pair. Runtime feedback beats type-checking at this team size. |
| Context for read-only globals, props for everything else | `PatinaContext` (DS + brand) and `MobileLayoutContext` (viewport) eliminate pass-through drilling for values needed by ~250 components. Mutable state (settings, cart, flyout, modals) stays in App.jsx props — traceable from source to consumer. |

---

## System Topology

```
Browser (no server, no API calls)
├── index.html → main.jsx → <App />
│ ├── useFlyoutState() (reducer, 28 fields)
│ ├── useFlyoutLogic() (business logic)
│ ├── useCart() (reducer)
│ ├── createDS(mode) (token factory)
│ ├── getBrand(id) (static config)
│ │
│ ├── CartPage
│ ├── CheckoutPage
│ ├── ConfirmationPage (lazy)
│ ├── FurnitureCheckoutPage (lazy, Patina-only)
│ ├── Flyout (lazy)
│ ├── CartBuilder (lazy)
│ ├── ControlPanel (lazy)
│ └── 11 modal components (lazy)
│
├── Static Assets (public/)
│ ├── images/logos/ (9 SVG wordmarks)
│ ├── images/products/ (~16K JPGs across 8 brands)
│ └── *.svg (payment logos)
│
└── URL Parameters (read-only state inputs)
 └── ?brand=west-elm&scenario=nla&preset=livingRoom
```

---

## State Architecture

### App.jsx: The State Coordinator

App.jsx is ~2,850 lines. In production, that's a code smell. Here, it's deliberate.

It's not a god component -- it's a **state coordinator**. It holds 60+ state variables,
36 callbacks, 5 memoized computations, and 12 effects. Components below it are pure
renderers: props in, UI out, callbacks up. They never manage cross-cutting state.

The exception: read-only values needed everywhere (DS tokens, brand object, viewport size)
live in React Context (`PatinaContext`, `MobileLayoutContext`) to avoid drilling through
intermediaries that don't use them. Mutable state stays in App.jsx — Context is for
distribution, not coordination.

### State Categories (7)

```
App.jsx State
├── Identity brandId, isSignedIn, signedInUser, guestEmail, b2bAccount
├── Navigation currentPage, pageTransition, brandTransition, pendingPage
├── Settings 88 keys (single object)
├── Cart Data useCart(), useFlyout(), savedItems, cartLoaded, orderData
├── Checkout address, payment, gift/SMS, multiShip, promos
├── UI/Modal 11 toggle booleans + object modals
└── Presentation activeScenarioId, onboardingStep, fabPos, showControlPanel
```

### State Is Ephemeral

Nothing persists across page reloads. No `localStorage`, no `sessionStorage`, no cookies.
Every refresh starts clean.

**URL parameters** are the only external input. On mount, one `useEffect` reads
`?brand=west-elm&scenario=nla` and hydrates the corresponding state.

Early versions used `localStorage` to persist 30+ fields. It created more problems than
it solved: stale carts on refresh, stuck sign-in state, an 80-line restore sequence with
subtle ordering bugs. Removing it simplified mount from 80 lines to 15 and eliminated
"why is my state wrong?" as a bug category. Same URL = same state, every time.

---

## Hooks

Three custom hooks. Each has a clear boundary: state shape, mutation interface, zero
UI awareness.

### useFlyoutState (114 lines)

A `useReducer` managing 28 fields for the NLA/XBO flyout.

Only 2 action types: `SET` (update any field by key) and `RESET`. With 28 fields,
defining 28 action types would be ceremony without benefit. Memoized setters give
the same API as `useState` per field while keeping everything in one reducer for
atomic resets.

### useFlyoutLogic (412 lines)

Business logic layer on top of `useFlyoutState`. Where the NLA/XBO resolution flow
lives -- problem detection, grouping, user-driven resolution.

```
useFlyoutLogic(flyout, brandId)
├── Derived state (useMemo)
│ ├── unavailableItems — filtered from cartItems
│ └── groupItems — { nla: [], partial: [], backorder: [] }
├── Navigation
│ ├── triggerFlyout() — snapshot unavailable items, open
│ ├── closeFlyout() — apply all queued decisions, clear state
│ ├── moveToNextItem() — advance within group
│ └── moveToNextGroup() — nla → partial → backorder → close
├── Decision queue
│ ├── queueDecision() — push remove/swap/keep/partial
│ └── applyAllDecisions() — batch-apply on close
└── Item actions
 ├── handleRemoveItem()
 ├── handleSwapItem()
 ├── handleReservePartial()
 └── handleKeepAllBackorder()
```

**The decision queue** is the key pattern. User decisions are queued in a `useRef`
array, not applied immediately. On flyout close, `applyAllDecisions()` batch-applies
everything. This prevents the cart from updating mid-flow (items shifting would
confuse the user). The flyout operates on a frozen snapshot; the live cart only
sees the final results.

### useCart (133 lines)

Cart builder CRUD. 7 action types (ADD, REMOVE, UPDATE, UPDATE_ATTRIBUTES,
SET_QUANTITY, CLEAR, LOAD) plus STRIP_PROTECTION_PLANS for B2B accounts.

**Dual-cart pattern:** Two independent item arrays:
1. `flyoutState.cartItems` -- scenario-loaded (from `scenarios.js`)
2. `cart.cartItems` -- builder-loaded (from `useCart`)

App.jsx computes `activeCartItems` as whichever is populated. Handlers contain
dual-update logic. This avoids shape conflicts -- scenario items have
`itemNum` + `availability`; builder items have `productSku` + `attributes`.

---

## Error Boundaries

`ErrorBoundary` (`src/components/shared/ErrorBoundary.jsx`) is a React class component
that catches render errors in child component trees and displays context-appropriate
fallback UI with a retry action.

Three boundaries in App.jsx wrap the components most likely to fail from lazy-load
chunk errors or data-dependent rendering:

| Boundary | Wraps | Fallback |
|----------|-------|----------|
| Flyout boundary | `Flyout` / `ConciergePanel` | "Something went wrong" with close action |
| SignIn boundary | `SignInModal` | Dismissable error state |
| CartBuilder boundary | `CartBuilder` | Error card with retry |

`SiteManagementContext` uses async try/catch for localStorage operations that could
throw in restrictive browser environments. `ControlPanel` has try/catch around
config import parsing to prevent malformed JSON from crashing the panel.

---

## Data Layer

All data is static JavaScript. No fetches, no async, no API calls. This is the most
important architectural decision in Patina. It means instant page loads (no loading
states), synchronous brand switching, deterministic scenarios (same inputs = same cart),
and offline capability after first load.

### Key Modules

```
src/data/
├── productImages.js 16,877 lines ~16,438 image key → URL mappings
├── roomPresets.js 1,200 lines 42 cart presets in 4 sections
├── itemTypes.js 787 lines 40 product categories + eligibility rules
├── alternatives.js 434 lines NLA/BO substitutions
├── brands.js 219 lines 9 brand definitions + getBrand()
├── copy system.js ~12,917 lines Patina-specific copy for 38+ design exploration modes
├── scenarios.js 182 lines 4 demo scenarios
├── products/ 2,500+ lines 9 brand catalogs
└── ... 25 more modules
```

### Product Image Pipeline

```
Cart item has `image` key (e.g., "pb-sofa-comfort-sectional")
 → getProductImageUrl(key) → PRODUCT_IMAGES[key]
 → Hit: "/patina/images/products/pottery-barn/pb-sofa-comfort-sectional.jpg"
 → Miss: null → SVG fallback (generated by productSvg.js, 40 hand-drawn item types)
```

15,947 JPGs on disk, organized by brand and category. The registry (`productImages.js`)
adds ~400KB to the bundle (~60KB gzipped). Acceptable for a simulator where zero-latency
image resolution matters more than bundle size.

### Brand Data Model

```javascript
{
 id: 'pottery-barn',
 font: "'Montserrat', 'Helvetica Neue', Arial, sans-serif",
 logoFont: "'Playfair Display', Georgia, serif",
 primaryColor: '#000000',
 ctaColor: '#990000', // Optional CTA override
 // uiColor: auto-derived by getBrand() from primaryColor
 features: { bopis: true, whiteGlove: true, perishableFood: false, ... }
}
```

9 brands x 41 DS modes = 369 visual combinations from the same component code. Brand
provides color (inline styles). DS provides structure (class strings). Production modes
(Today, Patina) use the same component tree with different token values.
design exploration modes use **design mode components** — see below.

### Patina Copy (copy system.js)

Three exported functions handle patina-specific copy and tone:

**`copy resolver(DS, key)`** — the copy lookup. Returns a patina-specific string or
`null` for default fallback. Components use `copy resolver(DS, 'cart.heading') || 'Shopping Cart'`.
~200 keys per patina across 38+ patinas, covering every user-facing string: cart, checkout,
confirmation, furniture checkout, sign-in, site chrome, error messages, modals.
~360 call sites across all page and component files.

**`copy batch resolver(DS, keys)`** — fetches multiple keys at once. Returns an object
with each key resolved or `null`.

**`tone resolver(DS)`** — the tone API. Returns the patina's voice configuration, not
specific strings. Use this when a component needs to know *how* to present itself,
not *what* to say:

```javascript
tone resolver(DS)
// → {
// id: 'design mode',
// voice: 'Post-apocalyptic survival',
// fontFamily: "'Special Elite', cursive",
// casing: 'uppercase', // 'uppercase' | 'normal'
// punctuation: 'minimal', // 'exclamatory' | 'minimal' | 'formal' | 'normal'
// warmth: 'cold', // 'cold' | 'warm' | 'neutral' | 'hot'
// formality: 'military', // 'casual' | 'formal' | 'military' | 'neutral'
// }
```

**When to use which:**
- `copy resolver()` — for specific strings: button labels, headings, error messages,
 descriptions. Anything the user reads.
- `tone resolver()` — for structural decisions: which font family to apply on a modal
 container, whether to uppercase headings, how formal the auto-generated copy should
 feel. Used by `tone resolver(DS)?.fontFamily` on modal containers and
 `tone?.casing === 'uppercase'` on headings.
- `design mode ID resolver(DS)` — raw patina ID string (`'design mode'`, `'experimental design mode'`, etc.) or `null` for
 production modes. Rarely needed directly — prefer the higher-level functions.

**Rule:** If a user can read it, it goes through `copy resolver()`. If a component needs
to style itself, it checks `tone resolver()`. Both return `null` for production modes
(CD/Patina), so existing code is unaffected.

The copy registry lives in `src/data/copy system.js`. Individual patina copy tones are
documented in `docs/features/design exploration/PATINA-COPY-INVENTORY.md`.

---

## Design System Architecture

`createDS(mode)` is a pure function: mode in, token object out. ~1,645 lines in
`src/utils/ds.js`. 41 modes: 2 production (`currentDesign`, `patina`) plus
39 design exploration modes. Returns a flat object of Tailwind class strings in 10
categories with ~90 unique tokens.

```javascript
createDS('patina') → {
 mode: 'patina',
 // Production flags
 isCurrentDesign: false, isPatina: true,
 // 38+ design mode flags (isGalleria, isNeon, isNiceCity, isSlab, ... — all false for production modes)
 isDark: false, // true for opt-in dark (Patina/design mode) + always-dark patinas (experimental design mode, NiceCity, design mode, design mode, design mode, design mode, CastIron, design mode, TR808)
 button: { primary: (fullWidth) => '...', flyout: (flex) => '...', ... },
 card: { base, summary, summaryInner, section },
 modal: { overlay, container, header, ... },
 input: { base, inline, inlineLabel, ... },
 text: { heading, subheading, body, itemName, itemPrice, salePrice, ... }, // 42 tokens
 spacing: { section, small, medium, large, rowPadding, cardPadding, sectionGap, itemGap },
 border: { section, subtle, input, qtyBorder, personalization },
 bg: { page, surface, tint, error, warning, deliveryBar, input },
 page: { header, body, bgColor, chromeBg, cardBg, elevatedBg },
 patina: { divider, summaryBg, cardHeading, ... },
}
```

**Key decisions:**

1. **Tokens are strings, not objects.** `DS.card.base` resolves to
 `'bg-white border border-gray-200 p-7'`. Components apply it as a `className`.
 No runtime CSS generation overhead.

2. **Button tokens are functions** because buttons vary in width context
 (full-width in checkout vs inline in flyout). Only place the DS uses functions
 instead of strings.

3. **Patina tokens are unconditionally safe.** `DS.patina.summaryBg` returns
 `'bg-gray-50'` in Patina, `''` elsewhere. Apply without mode-checking.

4. **Brand color is separate from DS.** DS provides structure; brand color goes in
 `style={{ backgroundColor: brand.uiColor }}`. This keeps the token set
 brand-agnostic.

See [DESIGN-SYSTEM.md](../ux/DESIGN-SYSTEM.md) for the complete token reference.

### Dark Mode

Runtime CSS injection, not Tailwind `dark:`. Why: 41 modes x 9 brands already.
Adding `dark:` to every token would double the class string count. Runtime injection
keeps the token object unchanged -- dark mode is a CSS overlay scoped to a wrapper class
(`.patina-dark`, `.design mode-dark`, etc.), not a token mutation.

Patina and design mode dark mode is opt-in via toggle. Nine design exploration patinas are always dark --
no light mode exists (experimental design mode, boutique design mode, design mode, design mode, design mode, design mode, design mode,
design mode, experimental design mode). `DS.isDark` is true for all of them.

Brand colors need adaptation on dark surfaces -- near-black brands (PB, WE) vanish on
charcoal. `getDarkBrandColor(brandId)` returns warm alternatives: `ui` for decorative
use, `cta` for button backgrounds that need white-text contrast.

### design mode components Architecture

design exploration patinas don't just change tokens -- they provide entirely different component rendering
via **design mode components**. Five core components check DS patina flags early and delegate to
lazy-loaded alternate components in `src/layouts/`.

**The five slot components:**

| Component | Slot file pattern | Notes |
|-----------|-------------------|-------|
| `CartItemRow.jsx` | `{Patina}CartItemRow.jsx` | Product row rendering |
| `CartOrderSummary.jsx` | `{Patina}OrderSummary.jsx` | Sidebar totals |
| `DeliveryGroup.jsx` | `{Patina}DeliveryGroup.jsx` | Delivery grouping |
| `ProductCarousel.jsx` | `{Patina}ProductCarousel.jsx` | Horizontal product strips |
| `DeliveryDetailCard.jsx` | `{Patina}DeliveryDetailCard.jsx` | Furniture checkout WG cards |

**Directory structure:** 19 patina directories under `src/layouts/`, each with 4-9 slot
files. design mode has 9 (extra slots for checkout, confirmation, modals, furniture
overrides). The other 18 patinas have 4-5 each (the cart-page slots plus
DeliveryDetailCard). Total: ~98 design mode components components.

```
src/layouts/
├── design mode/ 9 slots (cart + checkout + confirmation + modals + furniture)
├── experimental design mode/ 4 slots (cart page components only)
├── nice-city/ 5 slots (cart + DeliveryDetailCard)
└── {16 more patinas}/ 5 slots each (cart slots + DeliveryDetailCard)
```

**The delegation pattern:** For the 16 newer design exploration patinas, the host component uses a
loop-based `LAB_PATINA_MAP` to avoid a 16-branch ternary chain:

```javascript
// In CartItemRow.jsx (and CartOrderSummary, DeliveryGroup, ProductCarousel)
const LAB_PATINA_MAP = {
 isSlab: SlabCartItemRow, isMeadow: MeadowCartItemRow, /* ...16 entries total */
};
for (const [flag, Component] of Object.entries(LAB_PATINA_MAP)) {
 if (DS?.[flag]) {
 return <Suspense fallback={<div className="py-8" />}><Component {...props} /></Suspense>;
 }
}
```

Each patina's layout components are `React.lazy()` imports, so they form separate Vite
chunks. Only the active patina's code is loaded -- the other 38+ add zero bytes to the
bundle. design mode, experimental design mode, and boutique design mode still use explicit `DS.isDesignMode` / `DS.isDesignMode` /
`DS.isDesignMode` checks above the loop since they predate the `LAB_PATINA_MAP` pattern.

38+ experimental modes are available in design exploration -- see `docs/features/design exploration/` for
individual patina details, palettes, and copy styles.

### fontScale

Mark & Graham sets `fontScale: 1.22` on the `<html>` root. All rem-based Tailwind
classes scale automatically. This is why fixed `px` font sizes are banned -- a stray
`font-size: 14px` would ignore the multiplier, creating inconsistent sizing on MG.

### Split Tender State

```
paymentState
├── primaryCard — first card selection
├── secondaryCard — second card (null if single payment)
├── splitAmount — dollar amount on primary card
├── splitBalance — auto-calculated remainder
└── isCBCC — true if EITHER card is Key Rewards Visa (Gold benefits apply)
```

CBCC detection in split tender: if either card is a co-branded Visa, the order gets
Gold-tier benefits (free standard shipping on WS). Cardholder benefit, not a
charge-amount benefit.

### Furniture Checkout Routing

In Patina, design mode, or any design mode, carts with any White Glove items route to
`FurnitureCheckoutPage.jsx` instead of `CheckoutPage.jsx`. Today
always uses standard checkout.

Same SPA, same state -- FurnitureCheckoutPage receives the same props as CheckoutPage.
The confidence-first UX (delivery detail cards, inline protection plans, WG scheduling)
is a presentation difference, not a state boundary.

---

## Page Navigation

State-driven, not route-driven. Six pages as conditional renders in App.jsx:

```javascript
{currentPage === 'cart' && <CartPage />}
{currentPage === 'checkout' && <CheckoutPage />}
{currentPage === 'confirmation' && <Suspense><ConfirmationPage /></Suspense>}
{currentPage === 'furnitureCheckout' && <Suspense><FurnitureCheckoutPage /></Suspense>}
{currentPage === 'furnitureConfirmation' && <Suspense><FurnitureConfirmationPage /></Suspense>}
{currentPage === 'masterCardList' && <Suspense><MasterCardList /></Suspense>}
```

### Browser Back/Forward

Uses the History API despite having no router.

1. `navigateToPage(target)` pushes `{ page: target }` via `history.pushState()`
2. A `popstate` listener reads `e.state.page` and navigates
3. `isPopstateRef` prevents duplicate pushes (back would push a new forward entry)
4. Initial state is seeded via `replaceState()` on mount

Only `currentPage` lives in history. All other state (cart, brand, settings) is in
React state, unaffected by back/forward. Scroll resets to top on every navigation.

Programmatic navigations (scenario loads, empty-cart redirects) use `setCurrentPage()`
directly -- no `pushState`, no history pollution.

### Page Transitions

Two-phase opacity fade: 150ms out, 500ms pause, 250ms in.

The 500ms pause is deliberate. Without it, out and in blend into a flicker. The pause
creates a perceptible beat -- feels intentional, not glitchy. Mirrors production
e-commerce loading patterns.

---

## Component Architecture

### CartItemRow: The Densest Component

Handles product images (real or SVG fallback with shimmer), name/SKU/color/size,
pricing (regular/sale/clearance/outlet/promo/registry), quantity stepper, delivery
badge and date, gift wrap, Allstate protection, Save for Later, NLA badges, gift
registry ribbons, personalization, White Glove details, BOPIS store assignment.

All conditionally rendered based on item attributes, brand features, and settings.
Receives DS prop for structural styling.

---

## Code Splitting

24 core components + ~98 design mode components components lazy-loaded via `React.lazy()`,
wrapped in `lazyRetry()`:

```javascript
function lazyRetry(componentImport) {
 return lazy(() =>
 componentImport().catch((err) => {
 const lastReload = sessionStorage.getItem('last-chunk-reload');
 const now = Date.now();
 if (!lastReload || now - parseInt(lastReload) > 30000) {
 sessionStorage.setItem('last-chunk-reload', now.toString());
 window.location.reload();
 }
 throw err;
 })
 );
}
```

GitHub Pages serves static assets with aggressive caching. After a deploy, stale tabs
get `ChunkLoadError` for old chunk filenames. `lazyRetry` reloads once (30s cooldown)
and the fresh page loads new chunks.

**Suspense fallback strategy:** Most lazy components are modals that load in <50ms.
A spinner flashing for 50ms is worse than blank. Only components with perceptible
load times get `<LoadingSpinner>`:

| Spinner | Components |
|---------|-----------|
| `overlay` | CartBuilder, Flyout |
| `inline` | ConfirmationPage, MasterCardList |
| `null` | All 11 modals, easter eggs |

**design mode components chunks:** Each patina's 5 layout components (CartItemRow, OrderSummary,
DeliveryGroup, ProductCarousel, DeliveryDetailCard) are lazy-loaded separately. Only the
active patina's chunk is fetched — the other 18 patinas add zero bytes to the initial bundle.
Host components use dynamic `import()` inside `lazy()`:

```javascript
// In CartItemRow.jsx — only loaded when DS.isSlab is true
const SlabCartItemRow = lazy(() => import('../../layouts/design mode/SlabCartItemRow.jsx'));
```

**Cold chunk latency:** In development (Vite dev server), the first request for a lazy
chunk is served on-demand. Most chunks resolve in <50ms. Occasionally the ConfirmationPage
chunk takes >1000ms on a cold dev server under load (288 automated test runs). This is a
dev-only artifact — production builds (static assets on GitHub Pages) serve all chunks
instantly from disk. The test harness uses a retry loop (poll every 500ms, up to 3s)
rather than a fixed wait to handle this gracefully.

---

## CSS Architecture

Tailwind CSS v4 via the Vite plugin (not PostCSS). Handles 95% of styling.

Custom CSS in `index.css` (561 lines) for things Tailwind can't express:

| Category | What |
|----------|------|
| 18 `@keyframes` | Flyout slide-in, shimmer, spinner, page transitions |
| Transitions | Brand crossfade, page fade |
| Collapse | CSS Grid `grid-template-rows: 0fr/1fr` animation |
| Print | `@media print` (114 lines) -- hide chrome, optimize for paper |

**Shimmer system** is CSS-only. No React state:
1. Container gets `.shimmer` class (gradient sweep)
2. `<img>` renders at `opacity: 0; transition: opacity 0.3s`
3. Inline `onload` fades in over shimmer
4. Inline `onerror` hides image, reveals SVG fallback

---

## Dev Tools

### window.__PATINA

```javascript
window.__PATINA = {
 goTo(page) // 'cart' | 'checkout' | 'confirmation'
 loadScenario(key) // 'nla' | 'backorder' | 'partial' | 'worstCase'
 setBrand(id) // any brand ID
 goToConfirmation() // jump to confirmation with mock order
 setSetting(key, value) // any setting
 getShareUrl() // full URL with current state
 copyShareUrl() // clipboard
}
```

Any brand x mode x scenario combination reachable in one call.

### Control Panel

92 settings in accordion sections plus design exploration experimental section. Dev mode (full
access) and Demo mode (simplified for presentations). Lazy-loaded, renders as fixed sidebar (desktop) or bottom sheet
(mobile). FAB is draggable.

### Chat Agent

FAQ-powered, not LLM-powered. 50+ entries in `chatFaq.js`, priority-weighted keyword
matching. Two knowledge layers: PATINA_FAQ (meta-questions about the tool) at higher
priority, CHECKOUT_FAQ (customer-facing answers) at lower. Rotating fallbacks instead
of repeating the same "call someone" message. No backend, no API keys.

### Test Harness

Two test layers: Vitest for unit tests on pure utility functions, Playwright for E2E
flows that require a running browser.

**Unit tests (Vitest)** cover deterministic utility functions -- pricing, eligibility,
delivery window generation, URL parameter encoding. 95 tests across 4 files, run via
`npm run test:unit`. Config at `vitest.config.js`.

**E2E tests (Playwright)** cover user flows through the rendered app -- checkout happy
path, patina rendering, accessibility, regression.

```
tests/
├── unit/
│ ├── pricing.test.js Pricing calculations, shipping rates, card formatting
│ ├── eligibility.test.js Item eligibility, rush shipping blockers
│ ├── delivery.test.js Delivery windows, groupByDelivery
│ └── urlParams.test.js URL param parsing and share URL building
├── playwright.config.js Config: base URL, viewport, screenshot settings
├── helpers/
│ └── patina.js Shared helpers: navigation, brand switching, state setup
└── e2e/
 ├── accessibility.spec.js WCAG compliance checks
 ├── checkout-flow.spec.js End-to-end checkout path validation
 ├── regression.spec.js Regression tests for fixed bugs
 └── patina-rendering.spec.js design mode components rendering for all patinas

docs/tools/
├── take-screenshots.cjs Playwright screenshot engine + annotation overlay + GIF engine
├── take-screenshots-v38.cjs Legacy screenshot script (kept for reference)
├── patina-matrix-screenshots.cjs Captures every patina × brand × page combination
├── patina-matrix-tests.cjs Validates patina rendering across the full matrix
└── generate-pdf.py Markdown → PDF export for UAT docs
```

---

## Performance

- **Brand switching:** Synchronous. `getBrand()` returns a static object. `createDS()` runs in <1ms.
- **Scenario loading:** Synchronous. Cart built in <5ms. No async.
- **Flyout:** Decision queue prevents cart re-renders during navigation. Batch-apply on close.
- **Bundle:** Dominated by `productImages.js` (~400KB, ~60KB gzipped). Product JPGs (~780MB) are static assets, not bundled.

### Known Scaling Limits

| Aspect | Current | Breaks at |
|--------|---------|-----------|
| Cart items | 4-13 per scenario | 100+ (DOM thrashing) |
| Brands | 9 | 50+ (productImages.js too large) |
| design exploration patinas | 38+ | Manageable via LAB_PATINA_MAP loop + lazy imports |
| Settings | 92 | 200+ (object unwieldy) |
| State in App.jsx | 60+ variables | 200+ (file unnavigable) |

These limits are acceptable. Patina demonstrates checkout for WSI's existing brand
portfolio, not a platform for arbitrary brand creation.

---

## Architectural Decisions Log

| # | Decision | Why not the alternative |
|---|----------|----------------------|
| 1 | Single-file state (App.jsx) | Distributing to providers adds indirection without reducing complexity |
| 2 | Static JS data | Instant loads, offline, deterministic |
| 3 | Context for read-only globals, props for mutable state | DS + brand via `PatinaContext`, viewport via `MobileLayoutContext`; mutable state traced explicitly via props |
| 4 | Token-based DS (string factory) | Zero runtime overhead, ~1,645 lines, 41 modes from one function |
| 5 | `dangerouslySetInnerHTML` for images | SVG fallbacks need inline SVG; migrating 4+ call sites with overlays is high risk for no UX gain |
| 6 | Ephemeral state (no persistence) | localStorage created more bugs than it solved. Clean-slate-on-refresh is deterministic. |
| 7 | `useReducer` for flyout (28 fields) | Atomic reset: one dispatch resets all 28 fields |
| 8 | Decision queue (ref, not state) | Prevents cart re-renders during flyout. Batch-apply preserves item positions. |
| 9 | `lazyRetry` | GitHub Pages cache invalidation is unpredictable. One reload with cooldown is simplest. |
| 10 | No TypeScript | Iteration speed at team size 1. |
| 11 | CSS-only image loading | Images render via innerHTML; React event handlers don't bind on innerHTML elements. |
| 12 | Two-phase page fade (150+500+250ms) | Single fades feel glitchy; instant swaps feel jarring. The pause is intentional. |
| 13 | Dual-cart arrays | Scenario and builder items have different shapes. Normalizing at write time loses source-specific fields. |
| 14 | Google Fonts via `<link>` | 9 brands need distinct typography. CDN handles subsetting. |
| 15 | Vite | No SSR needed, no routing needed, fastest HMR, CRA is deprecated. |
| 16 | design mode components via LAB_PATINA_MAP loop | One loop replaces 12-branch ternary chains. Adding a patina = one map entry + one lazy import. |
| 17 | Centralized copy system.js | Components call `copy resolver()` instead of per-patina conditionals. Null return = use default. Keeps tone data out of component files. |

---

## Security

Patina is a simulator. No real user data, no auth, no backend. But:

- No secrets in code (no API keys, tokens, or credentials anywhere)
- No external API calls after initial load
- `dangerouslySetInnerHTML` uses sanitized inputs from trusted data, not user input
- No client-side storage (no localStorage, sessionStorage, or cookies)

---

## File Index

### State & Logic
| File | Lines | What |
|------|-------|------|
| `App.jsx` | ~2,850 | Root state coordinator |
| `hooks/useFlyoutState.js` | 114 | Flyout state (28-field reducer) |
| `hooks/useFlyoutLogic.js` | 412 | Flyout business logic |
| `hooks/useCart.js` | 133 | Cart state (reducer) |

### Data
| File | Lines | What |
|------|-------|------|
| `data/productImages.js` | 16,877 | Image registry (~16,438 entries) |
| `data/copy system.js` | ~12,917 | Patina-specific copy for 38+ design exploration modes |
| `data/roomPresets.js` | 1,200 | 42 cart presets |
| `data/itemTypes.js` | 787 | 40 product categories |
| `data/products/*.js` | 2,500+ | 9 brand catalogs |

### Presentation
| File | Lines | What |
|------|-------|------|
| `utils/ds.js` | ~1,327 | Design System token factory (22 modes) |
| `layouts/` | ~98 files | design mode components components for 19 design exploration patinas |
| `utils/productSvg.js` | ~800 | SVG product illustrations |
| `utils/delivery.js` | ~300 | Delivery date parsing, window generation, item grouping |
| `utils/normalizeItem.js` | ~60 | Shared item normalization base (builder vs scenario) |
| `styles/index.css` | 499 | Custom CSS + animations |
