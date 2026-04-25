# VUE-PORT-STRATEGY.md — Porting Patina to Vue + Java + Tailwind 3


> Created: 2026-03-24 | Last updated: 2026-03-29 | v1.0.7.5

> **⚠️ Highly Hypothetical.** This document explores what a Vue port *could* look
> like in theory. The actual complexity of porting Patina's 60K-line React environment
> to a Vue + Java + Tailwind 3 production stack is unknown and likely significantly
> greater than what's outlined here. Treat this as a thought exercise, not a
> migration plan.
>
> A strategic guide for senior engineers who already know Vue, already know Java,
> and need to understand how 60K lines of validated checkout UX maps to their stack.
> Not a tutorial. A transfer plan.

---

## Executive Summary

The Patinan environment is 60,000 lines of React that encode something far more valuable
than React code: **validated checkout UX patterns, 150+ codified business rules, a
33-mode design system, and every edge case discovered across 9 brands and 200+ versions
in 5 weeks.**

The good news: most of what matters is framework-agnostic. The design system is a pure
function that returns Tailwind class strings. The brand registry is a static JavaScript
object. The copy system is a key-value lookup. The business rules are documented prose.
None of these care whether they run inside React, Vue, or a spreadsheet.

The port is not "rewrite Patina in Vue." It's "extract the validated patterns from
Patina and implement them in a Vue + Spring Boot production architecture." The
difference matters. Patina proved what the checkout should do. The port builds
the system that does it for real, with server-rendered data, authenticated sessions,
and actual payment processing.

**What transfers with zero rewriting:**
- `createDS(mode)` — the entire design system token factory (~1,343 lines of pure JS)
- `brands.js` — 9 brand definitions with colors, fonts, features, logos
- `copy system.js` — patina-specific copy registry (~2,350 lines, ~200 keys per patina)
- `BUSINESS-RULES.md` — 37 sections, 150+ rules (the most valuable artifact)
- All utility functions: pricing, formatting, eligibility, delivery date logic
- All static data: shipping rates, promo codes, store locations, product catalogs

**What needs translation (not rewriting):**
- JSX components → Vue SFCs (mechanical, pattern-for-pattern)
- `useReducer`/`useState` → Pinia stores (cleaner separation, actually)
- `React.lazy()` → Vue's `defineAsyncComponent()` (same concept, different API)
- Prop drilling → provide/inject or Pinia (Vue has better options here)
- design mode components delegation → Vue's `<component :is="">` (arguably more natural)

**What the production system gains that Patina didn't have:**
- Server-side cart persistence and inventory checks
- Real payment gateway integration
- Authenticated sessions with actual user data
- CDN-served product images instead of 16K bundled JPGs
- A/B testing infrastructure for the design modes Patina proved out

**Timeline estimate:** A team of 3-4 senior Vue engineers can port the core checkout
flow (cart, checkout, confirmation) in 8-10 weeks, with the design system and brand
infrastructure in place by week 3. The full 33-mode design system framework is a separate
phase — and the production team may not need all 33 modes. Patina proved which ones
resonate; production ships the winners.

---

## 1. What Transfers 1:1 (Copy-Paste and Ship)

These files are pure JavaScript with zero framework dependencies. They work in Vue,
React, Svelte, vanilla JS, or a Node.js backend. Copy them into your project, update
import paths, and they're done.

### The Design System: `createDS(mode)`

This is the crown jewel. A pure function — mode string in, token object out. No React
imports, no JSX, no hooks, no side effects. It returns an object whose values are
Tailwind CSS class strings.

```javascript
// This function works identically in Vue
import { createDS } from '@/utils/ds';

const DS = createDS('patina', { darkMode: true, brandId: 'pottery-barn' });

// DS.card.base → 'bg-white border border-gray-200 p-7'
// DS.button.primary(true) → 'w-full bg-gray-900 text-white ...'
// DS.isDark → true
// DS.isPatina → true (Patina mode)
```

In a Vue component, you'd use it in a computed property:

```vue
<script setup>
import { computed } from 'vue'
import { createDS } from '@/utils/ds'
import { useSettingsStore } from '@/stores/settings'

const settings = useSettingsStore()
const DS = computed(() => createDS(settings.stylingMode, {
 darkMode: settings.darkMode,
 brandId: settings.brandId,
}))
</script>

<template>
 <div :class="DS.card.base">
 <h2 :class="DS.text.heading">Order Summary</h2>
 </div>
</template>
```

The entire 1,343-line file transfers without modification. The 33 mode definitions,
the dark palette constants, the `getDarkBrandColor()` function, the WCAG luminance
calculation — all pure JS, all framework-agnostic.

### The Brand Registry: `brands.js`

Nine brand objects with colors, fonts, feature flags, logo paths, and favicon references.
The `getBrand(id)` helper that auto-derives `uiColor` from `primaryColor`. Pure data.

```javascript
// Works identically in Vue
import { getBrand } from '@/data/brands'

const brand = getBrand('pottery-barn')
// brand.primaryColor → '#000000'
// brand.font → "'Montserrat', 'Helvetica Neue', Arial, sans-serif"
// brand.features.bopis → true
```

### The Copy System: `copy system.js`

Three exported functions, all pure lookups:

- `copy resolver(DS, key)` — returns a patina-specific string or `null`
- `getToneStyle(DS)` — returns the patina's voice configuration object
- `copy batch resolver(DS, keys)` — fetches multiple keys at once

These read from a static `COPY_REGISTRY` registry (~200 keys per patina) and a
`COPY_TONES` configuration. No framework dependency. No state. No side effects.

```vue
<script setup>
import { copy resolver, getToneStyle } from '@/data/copy system'

const heading = computed(() =>
 copy resolver(DS.value, 'cart.heading') || 'Shopping Cart'
)
const tone = computed(() => getToneStyle(DS.value))
</script>

<template>
 <h1 :style="{ fontFamily: tone?.fontFamily }"
 :class="{ uppercase: tone?.casing === 'uppercase' }">
 {{ heading }}
 </h1>
</template>
```

### Utility Functions

Every file in `src/utils/` is pure JavaScript:

| File | Lines | What it does | Framework dependency |
|------|-------|-------------|---------------------|
| `ds.js` | ~1,343 | Design system tokens | None |
| `pricing.js` | ~80 | Price calculation, tax, discounts | None |
| `formatting.js` | ~120 | Currency format, color utilities | None |
| `eligibility.js` | ~60 | Item eligibility (protection plans, BOPIS) | None |
| `delivery.js` | ~90 | Delivery date parsing, window consolidation | None |
| `constants.js` | ~40 | Tax rate, thresholds, month names | None |
| `addressVerification.js` | ~50 | AVS simulation logic | None |
| `digitalData.js` | ~100 | Analytics data layer shape | None |
| `urlParams.js` | ~80 | URL deep linking parse/build | None |

### Static Data Files

All 39 data modules in `src/data/` are plain JavaScript objects and arrays. They
export product catalogs, shipping rates, promo codes, store locations, item type
definitions, room presets, and more. Total: ~28,000 lines of validated, curated
data. Zero framework coupling.

The production system will replace most of this with API calls to the Java backend.
But the data shapes — the field names, the relationships, the business rule encoding —
are the specification for your API contracts. When your Spring Boot service returns
a cart item, it should have the same fields Patina uses, because those fields
were validated against real WSI checkout behavior.

### Business Rules Documentation

`BUSINESS-RULES.md` is 37 sections of codified checkout rules. This document is
arguably more valuable than the code. It captures tribal knowledge that existed only
in people's heads — promo stacking logic, CBCC recognition across split payment,
B2B protection plan ineligibility, White Glove scheduling constraints.

The production team should treat this document as a requirements specification.
Every rule annotated with a real-production marker is a rule your Java services
need to enforce. Every rule annotated as an environment dramatization is a UX pattern
worth evaluating for production.

---

## 2. What Needs Translation

These patterns have direct Vue equivalents. The translation is mechanical — same
concept, different syntax. A senior Vue developer reads the React version and writes
the Vue version without needing to learn React.

### JSX Components → Vue Single File Components

React's JSX and Vue's SFC templates are different syntaxes for the same idea: declare
UI as a function of state. The mapping is consistent:

**React pattern:**
```jsx
function CartItemRow({ item, DS, brand, onRemove }) {
 const isOnSale = item.salePrice && item.salePrice < item.basePrice;

 return (
 <div className={DS.card.base}>
 <h3 className={DS.text.itemName}>{item.productName}</h3>
 {isOnSale && (
 <span className={DS.text.salePrice}>
 ${item.salePrice.toFixed(2)}
 </span>
 )}
 <button className={DS.button.secondary()} onClick={onRemove}>
 Remove
 </button>
 </div>
 );
}
```

**Vue equivalent:**
```vue
<script setup>
defineProps({
 item: Object,
 DS: Object,
 brand: Object,
})
const emit = defineEmits(['remove'])

const isOnSale = computed(() =>
 props.item.salePrice && props.item.salePrice < props.item.basePrice
)
</script>

<template>
 <div :class="DS.card.base">
 <h3 :class="DS.text.itemName">{{ item.productName }}</h3>
 <span v-if="isOnSale" :class="DS.text.salePrice">
 ${{ item.salePrice.toFixed(2) }}
 </span>
 <button :class="DS.button.secondary()" @click="emit('remove')">
 Remove
 </button>
 </div>
</template>
```

The translation patterns:
- `className={...}` → `:class="..."`
- `onClick={handler}` → `@click="handler"`
- `{condition && <Element />}` → `<Element v-if="condition" />`
- `{items.map(item => <Row key={item.id} />)}` → `<Row v-for="item in items" :key="item.id" />`
- `useState(initial)` → `ref(initial)` or Pinia store
- `useMemo(() => value, [deps])` → `computed(() => value)` (auto-tracks deps)
- `useEffect(() => { ... }, [deps])` → `watch(deps, () => { ... })` or `onMounted()`
- `useCallback(fn, [deps])` → just `fn` (Vue doesn't need this optimization)

### Conditional Rendering Differences

React uses JavaScript expressions; Vue uses directives. Both are fine. The mental
model is the same.

```jsx
// React: ternary for if/else
{isSignedIn ? <AddressCard /> : <AddressForm />}

// React: && for conditional render
{hasItems && <CheckoutButton />}
```

```vue
<!-- Vue: v-if/v-else for if/else -->
<AddressCard v-if="isSignedIn" />
<AddressForm v-else />

<!-- Vue: v-if for conditional render -->
<CheckoutButton v-if="hasItems" />
```

### Style Binding

Patina uses inline styles for brand-specific colors (because brand colors are
dynamic — they come from the brand object, not from Tailwind classes). Vue handles
this identically:

```jsx
// React
<div style={{ borderColor: brand.uiColor, color: brand.uiColor }}>
```

```vue
<!-- Vue -->
<div :style="{ borderColor: brand.uiColor, color: brand.uiColor }">
```

No difference. The DS provides structural classes via `:class`; the brand provides
colors via `:style`. This separation is the same in both frameworks.

---

## 3. The Design System Layer — Why It's Framework-Agnostic

The decision to make the design system a pure function that returns Tailwind class
strings was not accidental. It was the single most important architectural decision
for portability.

### How `createDS()` Works

The function takes a mode string and an options object. It returns a flat object
organized into 10 categories (~90 tokens total). Every token is either a string
(most tokens) or a function that returns a string (buttons, because they vary by
width context).

```
createDS(mode, opts) → {
 mode, // 'currentDesign' | 'patina' | 'design mode' | ...
 isCurrentDesign, // boolean flags for mode detection
 isTrendy, isPatina,
 isGalleria, isNeon, ... // 33 patina flags total
 isDark, // true for dark mode (opt-in or always-dark patinas)
 dark, // dark palette object (hex colors) or null

 button: {
 primary: (fullWidth) => '...', // function → class string
 secondary: (flex) => '...',
 flyout: (flex) => '...',
 outlined: () => '...',
 dark: () => '...',
 },
 card: { base, summary, summaryInner, section },
 modal: { overlay, container, header, ... },
 input: { base, inline, inlineLabel, ... },
 text: { heading, subheading, body, itemName, itemPrice, salePrice, ... },
 spacing: { section, small, medium, large, ... },
 border: { section, subtle, input, ... },
 bg: { page, surface, tint, error, warning, ... },
 page: { header, body, bgColor, ... },
 patina: { divider, summaryBg, cardHeading, ... },
}
```

### Why Strings, Not CSS-in-JS

The token values are raw Tailwind class strings:

```
DS.card.base → 'bg-white border border-gray-200 p-7'
DS.text.heading → 'text-xl font-semibold text-gray-900'
DS.button.primary(true) → 'w-full bg-gray-900 text-white text-sm ...'
```

This means the DS works with any framework that supports Tailwind CSS class names.
Vue's `:class` binding, React's `className`, Svelte's `class:`, or even server-
rendered HTML with `class="..."` — they all consume the same strings.

If the DS returned CSS objects (`{ backgroundColor: '#fff', border: '1px solid #e5e7eb' }`),
it would couple to a CSS-in-JS runtime. If it returned styled-components or Emotion
templates, it would couple to React. Tailwind class strings are the universal adapter.

### Vue Integration Pattern

In Vue, provide the DS at the app level and let components inject it:

```javascript
// stores/designSystem.js (Pinia)
export const useDesignSystemStore = defineStore('designSystem', () => {
 const settingsStore = useSettingsStore()

 const DS = computed(() => createDS(
 settingsStore.stylingMode,
 {
 darkMode: settingsStore.darkMode,
 brandId: settingsStore.brandId,
 }
 ))

 return { DS }
})
```

Or use Vue's provide/inject for prop-free access:

```javascript
// App.vue
const DS = computed(() => createDS(mode.value, opts.value))
provide('DS', DS)

// Any descendant component
const DS = inject('DS')
```

Both approaches are cleaner than Patina's React pattern, which prop-drills `DS`
through every component. Vue's provide/inject is conceptually identical to React's
Context but with less ceremony. This is one area where the port actually improves
on Patina.

### Tailwind v4 → v3.2.2: What Changes

Short answer: almost nothing at the DS level.

The DS outputs class strings like `bg-white`, `text-gray-900`, `border-gray-200`,
`p-7`, `text-sm`, `font-semibold`. These are all valid in both Tailwind v3 and v4.
The classes that Patina uses are stable across versions.

**What did change between v3 and v4:**

| Change | Impact on Patina DS | Action needed |
|--------|-------------------|---------------|
| Config format (JS → CSS) | None — DS doesn't read Tailwind config | None |
| `@tailwindcss/vite` plugin | Build tooling only | Use Tailwind 3's PostCSS plugin instead |
| New color palette names | DS uses standard palette (`gray-*`, `red-*`) | None — standard names didn't change |
| `@apply` deprecated in v4 | Patina uses minimal `@apply` in `index.css` | Expand the few `@apply` uses |
| JIT mode default | Already default in 3.2.2 | None |
| Arbitrary values `text-[#hex]` | Used in some patina-specific tokens | Supported since Tailwind 3.0 |
| Container queries (`@container`) | Used in mobile layout system | Need `@tailwindcss/container-queries` plugin for v3 |

The container query usage is the one real difference. Patina's mobile layout system
uses `@container` queries added in v0.9.99.67. Tailwind v3 supports these via the
official `@tailwindcss/container-queries` plugin. Add the plugin, and the same CSS
works.

**Build tooling change:**

```javascript
// Patina (Vite + Tailwind v4)
import tailwindcss from '@tailwindcss/vite'
plugins: [react(), tailwindcss()]

// Production (Vite + Tailwind v3.2.2)
// Use PostCSS config instead
// postcss.config.js:
module.exports = {
 plugins: {
 tailwindcss: {},
 autoprefixer: {},
 },
}
```

**Custom CSS:** Patina's `src/styles/index.css` has ~200 lines of custom CSS for
animations (flyout slide-in, page transitions, modal entrances) and dark mode
injection. All standard CSS — no v4-specific features. Transfers directly.

---

## 4. The Copy System In Depth

The copy system is one of Patina's most transferable innovations. It separates what
the UI says from how the UI renders, enabling 33 distinct "voices" from the same
component code.

### Architecture

Three layers:

1. **`COPY_REGISTRY` registry** — a nested object mapping patina IDs to key-value
 copy pairs. Each patina defines only the keys it customizes. Missing keys return
 `null`, signaling the component to use its default copy.

2. **`copy resolver(DS, key)`** — the lookup function. Resolves the active patina
 from the DS object, looks up the key, returns the string or `null`.

3. **`getToneStyle(DS)`** — the voice metadata. Returns structural information
 about how a patina communicates (font, casing, warmth, formality) rather than
 specific strings.

### Why This Matters for Production

In production, you probably won't ship 33 patinas. But the pattern — externalizing
copy from components — solves real problems:

- **A/B testing copy** without code changes (swap the registry, not the component)
- **Brand-specific copy** (WS says "kitchen" where PB says "home")
- **Locale/i18n preparation** (the registry structure is already a translation table)
- **Tone consistency** across 195+ components (one source of truth for voice)

The registry pattern transfers directly to Vue. No modification needed.

### Vue Integration

```vue
<script setup>
import { computed } from 'vue'
import { copy resolver } from '@/data/copy system'
import { useDesignSystemStore } from '@/stores/designSystem'

const { DS } = useDesignSystemStore()

// Reactive copy lookup — updates when patina changes
const placeOrderLabel = computed(() =>
 copy resolver(DS.value, 'checkout.placeOrder') || 'Place Order'
)
</script>

<template>
 <button :class="DS.button.primary(true)">
 {{ placeOrderLabel }}
 </button>
</template>
```

For production, the Java backend could serve the copy registry as JSON from a CMS
or config service. The frontend lookup pattern remains identical — the only
difference is where the data comes from (static import vs API response).

---

## 5. design mode components Architecture

This is Patina's most architecturally ambitious pattern: five core components that
delegate their entire rendering to patina-specific alternate components. Same data,
same props, completely different visual output.

### How It Works in React

Five host components each check the active patina flag on the DS object. If the flag
matches a patina, the host delegates to a lazy-loaded layout component instead of
rendering its own markup.

The pattern uses an `ATELIER_MAP` object to avoid long conditional chains:

```javascript
// React: CartItemRow.jsx (simplified)
const ATELIER_MAP = {
 isSlab: React.lazy(() => import('../layouts/design mode/SlabCartItemRow')),
 isMeadow: React.lazy(() => import('../layouts/design mode/MeadowCartItemRow')),
 // ... 16+ entries
};

function CartItemRow(props) {
 const { DS } = props;

 for (const [flag, Component] of Object.entries(ATELIER_MAP)) {
 if (DS?.[flag]) {
 return (
 <Suspense fallback={<div className="py-8" />}>
 <Component {...props} />
 </Suspense>
 );
 }
 }

 // Default rendering for CD/Patina
 return <div className={DS.card.base}>...</div>;
}
```

### How It Maps to Vue

Vue's `<component :is="">` is purpose-built for this exact pattern. It's arguably
more natural than React's approach:

```vue
<!-- Vue: CartItemRow.vue -->
<script setup>
import { computed, defineAsyncComponent } from 'vue'

const props = defineProps({
 item: Object,
 DS: Object,
 brand: Object,
})

const PATINA_MAP = {
 isSlab: defineAsyncComponent(() =>
 import('@/layouts/design mode/SlabCartItemRow.vue')),
 isMeadow: defineAsyncComponent(() =>
 import('@/layouts/design mode/MeadowCartItemRow.vue')),
 // ... 16+ entries
}

const slotComponent = computed(() => {
 for (const [flag, component] of Object.entries(PATINA_MAP)) {
 if (props.DS?.[flag]) return component
 }
 return null
})
</script>

<template>
 <!-- Patina-specific rendering -->
 <component v-if="slotComponent"
 :is="slotComponent"
 v-bind="$props" />

 <!-- Default rendering -->
 <div v-else :class="DS.card.base">
 <!-- standard cart item markup -->
 </div>
</template>
```

Vue's `<component :is="">` handles the dynamic component switching natively.
`defineAsyncComponent` provides the same code-splitting that `React.lazy()` does —
only the active patina's code loads.

### Production Considerations

The production team should evaluate which patinas ship. Patina's 33 patinas served
a specific purpose: proving the architecture handles anything. Production might
ship 3-5 modes (the current design, one premium upgrade, maybe one brand-expression
variant). Each mode not shipped is ~5 layout components that don't need porting.

The design mode components architecture itself — the pattern of host components delegating to
patina-specific renderers — is worth keeping. It enables A/B testing entire design
directions without maintaining conditional branches in every component file.

---

## 6. State Management — useReducer/useState → Pinia

This is an area where Vue has natural advantages. Patina now uses React Context for
read-only globals (DS, brand, viewport via `PatinaContext` and `MobileLayoutContext`)
but still props for mutable state. Vue's Pinia stores provide better ergonomics for
both read and write state.

### Patina's Current State Architecture

All state lives in `App.jsx`: 60+ variables, 36 callbacks, 12 effects. Seven
categories: Identity, Navigation, Settings, Cart Data, Checkout, UI/Modal, and
Presentation. Components receive state via props and communicate changes via
callback props.

This works for a decision environment. For production, it creates two problems:
1. Deep prop chains (4-5 levels of pass-through for some props)
2. A 2,850-line root component that coordinates everything

### Pinia Store Design

Map Patina's 7 state categories to Pinia stores:

```javascript
// stores/identity.js
export const useIdentityStore = defineStore('identity', () => {
 const brandId = ref('pottery-barn')
 const isSignedIn = ref(false)
 const signedInUser = ref(null)
 const guestEmail = ref('')
 const b2bAccount = ref(null)

 const brand = computed(() => getBrand(brandId.value))

 function signIn(user) {
 isSignedIn.value = true
 signedInUser.value = user
 }

 function signOut() {
 isSignedIn.value = false
 signedInUser.value = null
 }

 return { brandId, isSignedIn, signedInUser,
 guestEmail, b2bAccount, brand,
 signIn, signOut }
})
```

```javascript
// stores/cart.js
export const useCartStore = defineStore('cart', () => {
 const items = ref([])
 const savedItems = ref([])

 function addItem(item) { /* ... */ }
 function removeItem(id) { /* ... */ }
 function updateQuantity(id, qty) { /* ... */ }

 const subtotal = computed(() =>
 items.value.reduce((sum, item) =>
 sum + (item.salePrice || item.basePrice) * item.quantity, 0)
 )

 return { items, savedItems, subtotal,
 addItem, removeItem, updateQuantity }
})
```

```javascript
// stores/checkout.js
export const useCheckoutStore = defineStore('checkout', () => {
 const selectedAddress = ref(null)
 const selectedPayment = ref(null)
 const giftOptions = ref({ message: '', wrapSelected: false })
 const splitPayment = ref({ enabled: false })
 const shippingSpeed = ref('standard')
 const financingChoice = ref('rewards')

 return { selectedAddress, selectedPayment, giftOptions,
 splitPayment, shippingSpeed, financingChoice }
})
```

```javascript
// stores/settings.js
export const useSettingsStore = defineStore('settings', () => {
 const stylingMode = ref('currentDesign')
 const darkMode = ref(false)
 const demoMode = ref(false)
 // ... 92 settings total

 return { stylingMode, darkMode, demoMode, /* ... */ }
})
```

### The Flyout State: useReducer → Pinia

Patina's flyout uses `useReducer` with 28 fields and only 2 action types (`SET` and
`RESET`). This maps cleanly to a Pinia store with reactive refs:

```javascript
// stores/flyout.js
export const useFlyoutStore = defineStore('flyout', () => {
 // 28 reactive fields
 const showFlyout = ref(false)
 const flyoutType = ref('nla')
 const currentItemIndex = ref(0)
 const cartItems = ref([])
 const pendingDecisions = ref([])
 // ... remaining fields

 function reset(cart = []) {
 showFlyout.value = false
 flyoutType.value = 'nla'
 currentItemIndex.value = 0
 cartItems.value = cart
 pendingDecisions.value = []
 // ... reset all fields
 }

 return { showFlyout, flyoutType, currentItemIndex,
 cartItems, pendingDecisions, reset, /* ... */ }
})
```

The advantage: no `dispatch({ type: 'SET', key: 'showFlyout', value: true })`.
Just `flyoutStore.showFlyout = true`. Pinia's reactivity tracks the mutation
automatically.

### Decision Queue Pattern

Patina's flyout queues user decisions (remove, swap, keep) during the resolution
flow and batch-applies them on close. This prevents the cart from updating mid-flow.
The pattern is framework-agnostic — it's just an array of pending actions:

```javascript
// In the flyout store
const pendingDecisions = ref([])

function queueDecision(decision) {
 pendingDecisions.value.push(decision)
}

function applyAllDecisions() {
 const cartStore = useCartStore()
 for (const decision of pendingDecisions.value) {
 switch (decision.type) {
 case 'remove': cartStore.removeItem(decision.itemId); break
 case 'swap': cartStore.swapItem(decision.itemId, decision.replacement); break
 case 'keep': /* no-op, item stays */ break
 }
 }
 pendingDecisions.value = []
}
```

---

## 7. Component Migration Strategy

Not all 195 components are equal. Some are foundational (used everywhere), some are
leaf nodes (used once). Port them in dependency order, not alphabetical order.

### Phase 1: Infrastructure (Weeks 1-3)

Port the foundation that everything else depends on.

**Priority 1 — Data Layer:**
- `ds.js` → copy directly (zero changes)
- `brands.js` → copy directly
- `copy system.js` → copy directly
- Utility files (`pricing.js`, `formatting.js`, `eligibility.js`, etc.) → copy directly
- Pinia stores (4-5 stores replacing App.jsx state) → write new

**Priority 2 — Site Chrome:**
- `SiteChrome.vue` (page wrapper)
- `UtilityBar.vue` (sister brand links)
- `Masthead.vue` (logo, search, account, cart icons)
- `PrimaryNav.vue` + `CategoryNav.vue`
- `SiteFooter.vue`

These are the components that appear on every page. Getting them right means every
subsequent page has its frame.

**Priority 3 — Shared Components:**
- `LoadingSpinner.vue`
- `ScreenID.vue` (dev tool)
- `ExternalLinkModal.vue`

### Phase 2: Cart Page (Weeks 3-5)

The cart page is the landing experience. It exercises the most brand-specific
rendering and the most DS token coverage.

- `CartPage.vue` (layout orchestrator)
- `CartItemRow.vue` (the most complex single component — pricing, attributes, protection plans, personalization)
- `DeliveryGroup.vue` (groups items by delivery type)
- `CartOrderSummary.vue` (sticky sidebar with totals)
- `ProductCarousel.vue` (horizontal product strips)
- `CategoryGrid.vue` (brand-aware category tiles)

### Phase 3: Checkout (Weeks 5-8)

Checkout has the most business logic and the most modal dependencies.

- `CheckoutPage.vue` (main layout)
- `InlineAddressForm.vue` + `InlinePaymentForm.vue` (guest checkout)
- `AddressBookModal.vue` + `PaymentMethodModal.vue` (signed-in checkout)
- `GiftOptionsModal.vue`
- `CheckoutSignInGate.vue`
- Key Rewards, SMS, multi-ship panels

### Phase 4: Confirmation + Furniture (Weeks 8-10)

- `ConfirmationPage.vue`
- `FurnitureCheckoutPage.vue` (Patina-only routing)
- `FurnitureConfirmationPage.vue`
- `DeliveryDetailCard.vue` (White Glove delivery cards)

### Phase 5: design exploration Patinas (Optional, Weeks 10+)

Only port the patinas that earned their way into production. Each patina is 4-5 design mode components components. A patina port takes 2-3 days for an engineer who understands the
architecture.

### Dependency Graph

```
ds.js ← brands.js ← copy system.js
 ↓ ↓ ↓
Pinia Stores (settings, identity, cart, checkout, flyout)
 ↓
SiteChrome (UtilityBar, Masthead, Nav, Footer)
 ↓
CartPage → CartItemRow, DeliveryGroup, OrderSummary, Carousel
 ↓
CheckoutPage → AddressForm, PaymentForm, Modals
 ↓
ConfirmationPage
 ↓
FurnitureCheckoutPage (conditional routing)
 ↓
design mode components (per patina, on demand)
```

---

## 8. The Java Backend — What Changes

Patina has no backend. Everything is static JavaScript. Production has a Java
backend (likely Spring Boot). This section maps Patina's client-side patterns to
server-side responsibilities.

### What the Server Owns

In Patina, these are all static data or client-side logic. In production, they
become API endpoints:

| Patina (client-side) | Production (server-side) | Why |
|---------------------|-------------------------|-----|
| `scenarios.js` — 4 demo carts | Cart API — real cart persistence | Real carts need server state |
| `addresses.js` — 100 random addresses | Address Book API — real saved addresses | User data is server-owned |
| `paymentCards.js` — 6 mock cards | Payment API — tokenized card references | PCI compliance |
| `productImages.js` — 16K image URLs | CDN + product catalog API | Images served from CDN, not bundle |
| `stores.js` — BOPIS store locations | Store locator API | Real-time availability |
| `shippingRates.js` — rate tables | Shipping API — real carrier rates | Dynamic pricing |
| `promoCodes.js` — promo dictionary | Promo engine API | Server-side validation |
| `alternatives.js` — NLA replacements | Inventory API — real alternatives | Real-time stock |

### What the Server Does NOT Own

The design system, brand configuration, and copy system remain on the frontend.
They're presentation logic — the server doesn't need to know that Pottery Barn
uses Montserrat or that design mode has green accent colors.

```
Server → { cartItems, addresses, paymentTokens, inventory, pricing }
Client → { DS tokens, brand config, patina copy, design mode components, animations }
```

The API contract is clean: the server provides data, the client provides presentation.
The DS never calls an API. The brand registry never calls an API. The copy system
never calls an API.

### Spring Boot Integration Pattern

```java
// CartController.java
@RestController
@RequestMapping("/api/cart")
public class CartController {

 @GetMapping("/{cartId}")
 public CartResponse getCart(@PathVariable String cartId) {
 // Returns the same shape Patina's useCart() manages
 // { items: [{ id, productName, basePrice, salePrice,
 // quantity, attributes, image, brandId }] }
 }

 @PostMapping("/{cartId}/items")
 public CartResponse addItem(
 @PathVariable String cartId,
 @RequestBody AddItemRequest request) {
 // Server-side inventory check before adding
 // Returns updated cart matching Patina's item shape
 }
}
```

The Vue frontend calls these APIs instead of managing cart state locally. But the
component rendering logic — how a cart item row looks, which DS tokens it uses,
what copy the patina shows — is identical to Patina.

```javascript
// stores/cart.js (production version)
export const useCartStore = defineStore('cart', () => {
 const items = ref([])
 const loading = ref(false)

 async function fetchCart(cartId) {
 loading.value = true
 const response = await fetch(`/api/cart/${cartId}`)
 items.value = (await response.json()).items
 loading.value = false
 }

 async function addItem(item) {
 const response = await fetch(`/api/cart/${cartId}/items`, {
 method: 'POST',
 body: JSON.stringify(item),
 })
 items.value = (await response.json()).items
 }

 return { items, loading, fetchCart, addItem }
})
```

### Loading States

Patina has zero loading states because all data is synchronous. Production needs
them. The DS should include loading state tokens:

```javascript
// Consider adding to createDS()
loading: {
 skeleton: 'animate-pulse bg-gray-200 rounded',
 spinner: 'animate-spin text-gray-400',
 overlay: 'absolute inset-0 bg-white/80 flex items-center justify-center',
}
```

This is new work — not a port, but an extension. Patina deliberately avoided loading
states (they add latency perception to a demo). Production needs them designed with
the same care as the rest of the DS.

---

## 9. Dark Mode Strategy

Patina's dark mode uses runtime CSS injection, not Tailwind's `dark:` prefix. This
was deliberate — 33 modes with `dark:` variants would double the class string count
in the DS. The runtime injection approach keeps the DS tokens unchanged and applies
dark styles as a CSS overlay.

### How It Works

A `<style>` tag is injected at runtime with CSS rules scoped to wrapper classes
(`.patina-dark`, `.design mode-dark`, `.experimental design mode`, etc.). These rules override backgrounds,
text colors, borders, and input styles. The DS provides a `dark` palette object
with hex values for components that need inline style colors.

```javascript
// DS.dark is available when DS.isDark is true
DS.dark.pageBg // '#1a1714' — warm near-black
DS.dark.surfaceBg // '#242120' — card surfaces
DS.dark.textPrimary // '#f5f0eb' — headings
DS.dark.border // '#4a4543' — warm borders
```

### Production Recommendation

For production with fewer modes, the calculus might change. If you're shipping
3 modes instead of 33, Tailwind's `dark:` prefix is viable and arguably simpler.
The trade-off:

| Approach | Pros | Cons |
|----------|------|------|
| Runtime CSS injection (Patina's approach) | DS tokens unchanged, works for 33+ modes, dark mode is an additive layer | Extra `<style>` tag, CSS specificity management, harder to debug |
| Tailwind `dark:` prefix | Native Tailwind, no runtime injection, easy to debug | DS token strings double in length, need `darkMode: 'class'` in config |
| CSS custom properties | Mode-agnostic tokens, single set of class strings | Need to define all variables per mode, more setup |

For 3-5 production modes, CSS custom properties might be the best path. Define
tokens as CSS variables, swap the variable values per mode:

```css
/* Light mode */
:root {
 --surface-bg: #ffffff;
 --text-primary: #111827;
 --border-color: #e5e7eb;
}

/* Dark mode */
.dark {
 --surface-bg: #242120;
 --text-primary: #f5f0eb;
 --border-color: #4a4543;
}
```

```javascript
// DS tokens reference CSS variables instead of hardcoded colors
card: {
 base: 'bg-[var(--surface-bg)] border border-[var(--border-color)] p-7'
}
```

This gives you mode switching without runtime injection and without doubling the
class strings. Tailwind 3.2.2 supports arbitrary CSS variable values in class names.

---

## 10. Brand System — Fully Portable

The brand system is the simplest piece to port because it's already perfectly
framework-agnostic. Nine objects in a file. A lookup function. Feature flags.

### What Each Brand Provides

```
Brand Object {
 id — slug identifier ('pottery-barn', 'west-elm')
 abbr — two-letter abbreviation ('PB', 'WE')
 name — display name ('Pottery Barn')
 font — UI font family CSS string
 logoFont — logo/header font family CSS string
 logoSvg — path to SVG wordmark
 favicon — path to favicon PNG
 faviconBg — hex color sampled from favicon
 primaryColor — brand's primary hex color
 ctaColor — CTA button background (optional override)
 categories — array of product category slugs
 features — { bopis, whiteGlove, giftWrap, monogram, perishableFood }
 fontScale — root font size multiplier (MG = 1.22)
}
```

### fontScale Implementation

Mark & Graham sets `fontScale: 1.22`, which multiplies all rem-based text sizes
by 1.22x. The implementation sets `document.documentElement.style.fontSize`:

```javascript
// React (App.jsx useEffect)
document.documentElement.style.fontSize =
 brand.fontScale ? `${brand.fontScale * 100}%` : '';
```

```javascript
// Vue (App.vue watch)
watch(() => identityStore.brand.fontScale, (scale) => {
 document.documentElement.style.fontSize =
 scale ? `${scale * 100}%` : ''
}, { immediate: true })
```

Same mechanism. Same effect. All rem-based Tailwind classes scale automatically.
This is why fixed pixel font sizes are banned in Patina — and should be banned in
the production codebase too.

### Brand Colors as Inline Styles

Brand colors are applied via inline styles, not Tailwind classes. This is intentional:
Tailwind classes are static strings in the DS; brand colors are dynamic values that
change when the user switches brands. The separation is clean:

```vue
<template>
 <!-- DS provides structure (class), brand provides color (style) -->
 <header :class="DS.page.header"
 :style="{ backgroundColor: brand.primaryColor }">
 <img :src="brand.logoSvg" :alt="brand.name" />
 </header>
</template>
```

This pattern is identical in React and Vue. No change needed.

---

## 11. Testing Strategy — Verifying Parity

Patina is the specification. The production build should look and behave
identically to Patina for every validated flow. Here's how to verify that.

### Visual Regression Testing

Patina already has a Playwright screenshot engine (`docs/tools/take-screenshots.cjs`)
that captures 90+ PNGs across brands, modes, and pages. The production team should:

1. **Capture baseline screenshots** from the Patina environment across all target brands
 and modes
2. **Capture comparison screenshots** from the Vue production build at the same viewport
 sizes, brands, and modes
3. **Pixel-diff the pairs** using tools like `pixelmatch` or Percy

The DS tokens produce the same Tailwind classes in both frameworks. If a component
looks different, either the Vue template doesn't apply the same classes, or the
component structure differs. Visual regression catches both.

### Token Parity Tests

Write a test that imports `createDS()` and verifies every token value matches
expectations for each mode:

```javascript
// tests/ds-parity.test.js
import { createDS } from '@/utils/ds'

describe('DS token parity', () => {
 const modes = ['currentDesign', 'patina', 'design mode']

 modes.forEach(mode => {
 it(`${mode} tokens match baseline`, () => {
 const DS = createDS(mode)
 // Snapshot test — any token change is visible
 expect(DS.card.base).toMatchSnapshot()
 expect(DS.button.primary(true)).toMatchSnapshot()
 expect(DS.text.heading).toMatchSnapshot()
 })
 })
})
```

Since `createDS()` is a pure function with no framework dependency, these tests
run identically in the React project and the Vue project. If the snapshot files
match, token parity is guaranteed.

### Copy Parity Tests

Same approach for the copy system:

```javascript
import { copy resolver, getToneStyle } from '@/data/copy system'
import { createDS } from '@/utils/ds'

describe('Copy parity', () => {
 it('design mode copy matches', () => {
 const DS = createDS('design mode')
 expect(copy resolver(DS, 'cart.heading')).toBe('Cart')
 expect(copy resolver(DS, 'checkout.placeOrder')).toBe('Place Order')
 })

 it('tone styles match', () => {
 const DS = createDS('experimental design mode')
 const tone = getToneStyle(DS)
 expect(tone.casing).toBe('uppercase')
 expect(tone.warmth).toBe('cold')
 })
})
```

### Business Rule Verification

The business rules document has 37 sections. Each section should have corresponding
integration tests in the Vue production build. Patina validated the rules
through interactive testing; production should validate them through automated tests.

Priority rules to test first:
- Protection plan eligibility (which categories, which account types)
- Promo code stacking (which promos combine, which don't)
- CBCC recognition (across single and split payment)
- B2B account mutations (protection plan removal on sign-in)
- White Glove routing (which items trigger furniture checkout)
- Delivery type grouping (6 types, correct display order)

### Cross-Brand Smoke Tests

Patina revealed that bugs cluster at brand boundaries — text readable on one brand's
palette washes out on another. Automated smoke tests should:

1. Render the cart page for each of the 8 active brands
2. Verify no JavaScript errors in console
3. Verify key elements are visible (cart heading, item rows, order summary)
4. Capture screenshots for visual review

```javascript
// tests/cross-brand.spec.js (Playwright)
const brands = [
 'pottery-barn', 'williams-sonoma', 'west-elm',
 'pottery-barn-kids', 'pottery-barn-teen',
 'mark-and-graham', 'rejuvenation', 'green-row'
]

brands.forEach(brand => {
 test(`${brand} cart page renders`, async ({ page }) => {
 await page.goto(`/?brand=${brand}`)
 await expect(page.locator('[data-testid="cart-heading"]')).toBeVisible()
 await expect(page.locator('[data-testid="order-summary"]')).toBeVisible()
 await page.screenshot({ path: `screenshots/${brand}-cart.png` })
 })
})
```

---

## 12. Risk Assessment — What's Harder Than It Looks

### Risk 1: The 2,850-Line App.jsx

Patina's `App.jsx` is a state coordinator with 60+ variables, 36 callbacks, and
12 effects. Porting it isn't "translate one file." It's "decompose one file into
5 Pinia stores, a router (if you add one), and an App.vue that wires them together."

**Mitigation:** Do the decomposition as the first task, before porting any
components. Map every state variable, every callback, and every effect to its
target store. Verify the Pinia stores compile and the reactive relationships work
before touching any component.

### Risk 2: Implicit React Behavior

React has behaviors that developers rely on without thinking about them:

- **Reconciliation:** React diffs the virtual DOM and only updates changed elements.
 Vue does this too, but the heuristics differ slightly. Edge cases in list rendering
 (especially with `key` changes) may produce different update patterns.

- **Batched state updates:** React batches `setState` calls within event handlers.
 Vue's reactivity is synchronous by default. This affects patterns where multiple
 state changes fire in sequence and the component reads intermediate values.

- **Cleanup functions in useEffect:** React's cleanup-on-rerun pattern doesn't have
 a 1:1 Vue equivalent. Vue uses `onUnmounted` + `watchEffect`'s cleanup, but the
 mental model is different.

**Mitigation:** None of these are blocking. They're "things that work slightly
differently and might cause a half-day of debugging when you encounter them." Flag
them for the team during kickoff.

### Risk 3: CSS Specificity in Dark Mode

Patina's dark mode relies on CSS specificity — injected `<style>` rules scoped to
wrapper classes override default Tailwind classes. Moving to Tailwind 3.2.2 doesn't
change this, but if the production build uses a different CSS architecture (CSS
Modules, scoped styles), the specificity relationships may differ.

**Mitigation:** Test dark mode early (week 2). Decide on the dark mode strategy
(runtime injection, `dark:` prefix, or CSS custom properties) before porting any
components. Retrofitting dark mode later is expensive.

### Risk 4: Modal Orchestration

Patina has 11 modals, each with its own open/close state, focus trap, and animation.
They share a common pattern (DS-aware containers, escape-key close, focus
management), but the orchestration is ad hoc — 11 boolean state variables in
App.jsx.

In Vue, this could be cleaner (a modal store with a stack) or messier (if each
modal manages its own state). Either way, getting 11 modals working with proper
focus traps, animations, and z-index stacking is real work.

**Mitigation:** Port modals last. Get the pages working first. Then port one modal
(AddressBookModal — the most complex), validate the pattern, and replicate it for
the other 10.

### Risk 5: design mode components Component Volume

Patina has ~159 design mode components components across 31 patina directories. Even if production
ships 5 patinas, that's still 25+ components to port. Each is relatively simple
(a few hundred lines of JSX-to-template translation), but the volume adds up.

**Mitigation:** Port design mode components last. They're the least critical for MVP and the
most parallelizable (each patina's slots are independent). Assign one patina per
engineer for the final phase.

### Risk 6: Animation and Transition Timing

Patina has specific animation timings throughout — page transitions (150ms out,
500ms pause, 250ms in), flyout slide-in, modal entrances, toast notifications. These
are CSS animations and JavaScript setTimeout sequences. They transfer directly in
principle, but the "feel" of the transitions may differ subtly between React's
commit-phase rendering and Vue's next-tick reactivity.

**Mitigation:** Port the animations as-is first. Then tune timing in the Vue build
if the feel is off. The CSS animations are identical; only the JavaScript-triggered
transitions might need adjustment.

### Risk 7: Product Image Volume

Patina bundles ~16,000 product images in the `public/` directory and registers them
in a 16,877-line JS file. Production will serve images from a CDN. But the
image key system (each item has an `image` key that maps to a URL) is worth keeping —
just point the URLs at CDN paths instead of local files.

**Mitigation:** Create an image service that the Vue app calls for product image
URLs. The key → URL mapping can live in the Java backend or a CDN configuration.
The frontend pattern (`getProductImageUrl(key)`) remains identical.

---

## 13. Recommended Approach — Phased Rollout

### Pre-Phase: Architecture Decisions (1 week)

Before writing any Vue code, make four decisions:

1. **State management:** Pinia (recommended). Map the 7 state categories from
 App.jsx to Pinia stores. Write the store interfaces before writing components.

2. **Dark mode strategy:** Runtime injection (Patina's approach), Tailwind `dark:`
 prefix, or CSS custom properties. See section 9 for trade-offs.

3. **Routing:** Vue Router or state-driven (Patina's approach). For checkout's
 4 pages, state-driven is simpler. If the production app has more pages, use
 Vue Router with nested routes.

4. **Which patinas ship:** Decide upfront. Each patina not shipped saves 5 design mode components components from the port. Patina proved which ones resonate with
 stakeholders — pick the winners.

### Phase 1: Foundation (Weeks 1-3)

- Copy all pure JS files (`ds.js`, `brands.js`, `copy system.js`, utilities, data)
- Build Pinia stores for all 7 state categories
- Port site chrome (UtilityBar, Masthead, Nav, Footer)
- Verify DS tokens produce correct visual output
- Verify dark mode works for at least one mode

**Exit criteria:** The app renders a styled page frame with correct brand colors,
fonts, and logos for all 8 brands. DS mode switching works. Dark mode toggles correctly.

### Phase 2: Cart Experience (Weeks 3-5)

- Port CartPage, CartItemRow, DeliveryGroup, CartOrderSummary
- Port ProductCarousel, CategoryGrid
- Port empty cart state (Recently Viewed, Shop by Category)
- Connect to Java cart API (replace static data with API calls)

**Exit criteria:** A user can view their cart with correct item rendering, pricing,
delivery grouping, and brand-specific styling across all 8 brands.

### Phase 3: Checkout Flow (Weeks 5-8)

- Port CheckoutPage and all form components
- Port AddressBookModal, PaymentMethodModal, GiftOptionsModal
- Port CheckoutSignInGate and sign-in flow
- Connect to Java address, payment, and order APIs
- Implement address verification (AVS) flow

**Exit criteria:** A user can complete checkout from cart through Place Order with
correct business rule enforcement (promo stacking, CBCC recognition, protection
plan eligibility).

### Phase 4: Confirmation + Furniture (Weeks 8-10)

- Port ConfirmationPage
- Port FurnitureCheckoutPage (if furniture checkout ships)
- Port remaining modals (SMS, multi-ship, personalization)
- Comprehensive cross-brand testing

**Exit criteria:** The full checkout flow works end-to-end for all 8 brands in
all target design modes.

### Phase 5: design exploration Patinas (Weeks 10+, Optional)

- Port winning patina design mode components (5 components per patina)
- Port patina copy entries for shipped patinas
- Visual regression testing against Patina screenshots

**Exit criteria:** Each shipped patina renders identically to Patina across
all 8 brands.

---

## 14. What the Environment Has Already Proven

This section exists so the production team doesn't re-litigate decisions the
environment already validated through 200+ iterations.

### Proven: Token-Based DS Over Component Library

Patina demonstrated that a ~1,343-line pure function can drive 33 visual modes
across 9 brands — 297 combinations from one API. A component library would have
imposed spacing and color opinions that conflict with multi-brand, multi-mode
switching. The token approach lets brand provide color while DS provides structure,
composing without coupling.

**Production implication:** Don't adopt a component library (Vuetify, Element Plus,
PrimeVue). Build your components with Tailwind classes from the DS. The components
are simple; the DS is what makes them powerful.

### Proven: Copy Externalization

Separating what the UI says from how the UI renders enabled 33 distinct tones from
the same component code. The production team probably won't ship 33 patinas, but the
pattern is directly applicable to brand-specific copy, A/B testing, and i18n
preparation.

**Production implication:** Keep the copy lookup pattern (`copy resolver(DS, key)
|| defaultString`). Even with one production patina, externalized copy is easier to
audit, translate, and A/B test than copy scattered across 195 component files.

### Proven: design mode components Architecture

Five host components delegating to patina-specific renderers proved that the same
data and business logic can power radically different visual presentations. The
architecture survived 33 patinas without the host components growing more complex —
each new patina is additive (new files in `src/layouts/`), not multiplicative (no
changes to existing code).

**Production implication:** Even with 3 modes, design mode components are cleaner than
conditional branches. `<component :is="slotComponent">` in Vue is more natural
than React's `ATELIER_MAP` loop. Use it.

### Proven: Cross-Brand Color Adaptation

The dark mode color adaptation system — 9 brands, each with warm complementary
tones for dark surfaces — solved a problem nobody anticipated: near-black brand
colors (PB, WE) vanish on dark backgrounds. The `getDarkBrandColor()` function
with WCAG luminance calculation is production-ready.

**Production implication:** Copy `getDarkBrandColor()` and the `DARK_BRAND_COLORS`
map directly. They're 30 lines of pure JavaScript that prevent an entire class of
accessibility bugs.

### Proven: Business Rules Are the Architecture

Building 150+ business rules into Patina revealed that rules conflict (promo
stacking vs credit card offers), rules have exceptions (B2B accounts silently lose
protection plans), and rules are tribal (much of this existed only in people's heads).
The production team now has a single reference document instead of a scavenger hunt
across Confluence and Jira.

**Production implication:** `BUSINESS-RULES.md` is the requirements specification
for your Java services. Every rule needs a corresponding server-side implementation
and a test case. Start here, not from product requirements documents that may be
stale.

### Proven: Edge Cases Found Before Production

Patina surfaced dozens of edge cases that would otherwise have been discovered
by customers: B2B protection plan mutations, split payment CBCC recognition, AVS
mismatch recovery flows, payment decline states, and more. Each edge case discovered
in a simulator is one that doesn't reach a customer.

**Production implication:** Use Patina's edge case catalog (documented in
VALUE-PROP.md and the UAT test cases) as your integration test plan. These are the
scenarios your QA team should run first, because they're the scenarios most likely
to break.

### Proven: Instant Brand Switching Changes Testing

Patina's instant brand switching (one click, entire experience updates) revealed
that cross-brand bugs are the most common regression category. Text readable on
PB's dark palette washes out on WE. Button widths that fit "WS" overflow with
"Pottery Barn Teen." Icon styles that work in one mode look wrong in another.

**Production implication:** Invest in cross-brand visual regression from day one.
Patina made this trivial (same app, instant switch). Production needs automated
screenshot comparison across brands in CI.

---

## 15. Architecture Decision Records

Decisions the production team should make explicitly, documented here so they're
not made by default.

### ADR-1: Vue Router vs State-Driven Navigation

Patina uses state-driven navigation (a `currentPage` string that conditionally
renders one of 4 page components). This works because checkout has a fixed,
small number of pages.

**Recommendation:** Use Vue Router. Production checkout will have URLs that users
bookmark, share, and return to. State-driven navigation can't do this without
reimplementing URL synchronization — which is what a router does. The complexity
cost is minimal for a fixed page set.

```javascript
// router/index.js
const routes = [
 { path: '/cart', component: CartPage },
 { path: '/checkout', component: CheckoutPage },
 { path: '/checkout/furniture', component: FurnitureCheckoutPage },
 { path: '/confirmation/:orderId', component: ConfirmationPage },
]
```

### ADR-2: Prop Drilling vs Provide/Inject vs Pinia

Patina prop-drills everything. In React, this was a deliberate choice — Context adds
indirection that wasn't worth it for one developer. In Vue, the calculus differs.

**Recommendation:** Pinia for cross-cutting state (brand, settings, cart, checkout).
Provide/inject for the DS object (created at App.vue level, consumed everywhere).
Props for component-specific data (item details, modal config).

```javascript
// App.vue — provide DS and brand
const DS = computed(() => createDS(settingsStore.stylingMode, opts))
const brand = computed(() => getBrand(identityStore.brandId))
provide('DS', DS)
provide('brand', brand)

// Any descendant — inject without prop chain
const DS = inject('DS')
const brand = inject('brand')
```

### ADR-3: Server-Side Rendering

Patina is fully client-rendered. Production checkout might benefit from SSR for
initial page load performance and SEO (though checkout pages are rarely SEO targets).

**Recommendation:** Start without SSR. Checkout is behind authentication for
signed-in users and behind cart state for guests. Neither scenario benefits from
SSR. If performance metrics warrant it, add Nuxt later — the Pinia stores and
Vue components transfer to Nuxt without modification.

### ADR-4: Feature Toggles

Patina has 83 runtime-configurable settings in a sidebar panel. Production needs
feature toggles too, but server-managed (LaunchDarkly, Split, or a Spring Boot
config service) rather than client-side.

**Recommendation:** Design the settings interface as a thin adapter. In development,
it reads from a local control panel (like Patina's). In production, it reads from
the feature flag service. The components don't care where the boolean comes from.

```javascript
// stores/features.js
export const useFeatureStore = defineStore('features', () => {
 // Dev: local state, toggleable in UI
 // Prod: initialized from server config, read-only
 const splitPayment = ref(false)
 const rushShipping = ref(false)
 const darkMode = ref(false)

 async function loadFromServer() {
 const response = await fetch('/api/features')
 const flags = await response.json()
 splitPayment.value = flags.splitPayment
 rushShipping.value = flags.rushShipping
 // ...
 }

 return { splitPayment, rushShipping, darkMode, loadFromServer }
})
```

---

## 16. What Not to Port

Not everything in Patina is production-relevant. Some features exist purely for
demo and presentation purposes. Save time by not porting them.

| Feature | Why it exists | Port? |
|---------|-------------|-------|
| Control Panel (92 settings sidebar) | Live demo switching | No — replace with server-side feature flags |
| Cart Builder (42 presets) | Build demo carts | No — production carts come from real shopping |
| Master Card List | Visual QA matrix | No — use automated visual regression instead |
| NLA/XBO Scenarios (4 presets) | Demo inventory resolution | No — production uses real inventory data |
| Screen ID badges | Developer debugging | Maybe — useful during development, strip in prod |
| Easter eggs (pineapple, splines) | Fun | No |
| Cinematic intro | First-visit presentation | No |
| Onboarding walkthrough | Demo guidance | No |
| Dev API (`window.__PATINA`) | Development shortcuts | No — use Vue DevTools instead |
| Config export/import | Share demo state | No |
| Split screen comparison | Side-by-side brands | No — use automated visual regression |
| 30+ design exploration patinas | Prove architecture flexibility | Port only winners (2-3 max) |

---

## 17. Timeline Summary

| Phase | Duration | Deliverable | Team size |
|-------|----------|-------------|-----------|
| Pre-Phase: Architecture Decisions | 1 week | ADRs, store interfaces, dark mode strategy | Lead + 1 |
| Phase 1: Foundation | 2 weeks | DS, brands, stores, site chrome, dark mode | 2 engineers |
| Phase 2: Cart | 2 weeks | Full cart page with API integration | 2-3 engineers |
| Phase 3: Checkout | 3 weeks | Checkout flow with modals and business rules | 3-4 engineers |
| Phase 4: Confirmation + Furniture | 2 weeks | Confirmation, furniture checkout, remaining modals | 2-3 engineers |
| Phase 5: design exploration Patinas (optional) | 1-2 weeks per patina | design mode components for winning patinas | 1 engineer per patina |

**Total for core checkout:** 10 weeks with 3-4 engineers.
**Total with 3 design exploration patinas:** 12-13 weeks.

This is aggressive but realistic. Patina did the hard work: it figured out
what to build, how it should look, and what the business rules are. The production
team's job is to build it right — with real APIs, real auth, real payments — using a
validated specification instead of a blank canvas.

---

## Closing Thought

The most expensive part of building checkout isn't the code. It's the decisions.
Which business rules apply when. What happens at edge-case intersections. How 9
brands maintain visual identity through a shared funnel. How dark mode adapts
near-black brand colors without breaking accessibility.

Patina made those decisions visible, testable, and documented. The Vue port doesn't
start from zero — it starts from 200+ validated iterations, 150+ codified business
rules, and a design system proven across 297 brand-mode combinations.

The code is the easy part. The knowledge is what transfers.
