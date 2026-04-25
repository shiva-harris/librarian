# Developer & Operations Guide


> Created: 2026-02-28 | Last updated: 2026-04-05 | v1.0.8.66

Daily reference for anyone writing code in this repo. Component map, hooks, data layer,
flows. If you need to find something, start here.

---

## Setup & Development

### Prerequisites
- Node.js 20+
- npm

### Commands
```bash
npm install # Install dependencies
npm run dev # Dev server → http://localhost:5173 (with HMR)
npm run build # Production build → ./dist
npm run preview # Preview production build locally
```

### Tech Stack
- **React 18** + **Vite 6** (with `@vitejs/plugin-react`)
- **Tailwind CSS v4** (via `@tailwindcss/vite` plugin)
- **Lucide React** for icons
- No router, no state library — `App.jsx` coordinates all state, `PatinaContext` distributes read-only globals (DS, brand)

### Vite Config
```javascript
// vite.config.js
base: '/patina/' // GitHub Pages base path
plugins: [react(), tailwindcss()]
server: { port: 5173, open: true }
build: {
 rollupOptions: {
 input: {
 main: 'index.html',
 furniture: 'furniture/index.html'
 }
 }
}
```

### Multi-Page Architecture

Single entry point. Furniture checkout is integrated inline.

| Entry Point | URL | Root Component | Purpose |
|-------------|-----|----------------|---------|
| `index.html` | `/patina/` | `App.jsx` | Main app (furniture checkout auto-routes inline) |

When the cart has White Glove items and Patina mode is active, `App.jsx` renders
`FurnitureCheckoutPage.jsx` instead of `CheckoutPage.jsx`. Same state, different page.

### Furniture Checkout Architecture

Confidence-first checkout for White Glove purchases. Delivery details and protection
plans surfaced inline rather than hidden behind modals.

![Annotated furniture checkout anatomy diagram](../screenshots/annotated/annotated-furniture-checkout.png)
*Annotated anatomy diagram showing the furniture checkout layout with callout zones.*

![Animated walkthrough of the furniture checkout flow from cart to confirmation](../screenshots/animated/flow-furniture-checkout.gif)
*Animated walkthrough: cart page with furniture items through checkout to order review.*

**Component tree (rendered inline from App.jsx):**
```
App.jsx (auto-routes to furniture checkout when cart has WG items + any non-Today mode)
├── FurnitureCheckoutPage.jsx ← Main checkout layout (4-step progress)
│ ├── DeliveryDetailCard.jsx ← Rich WG delivery card (window bar, checklist, radio)
│ ├── ProtectionPlanCard.jsx ← Inline protection plan toggle cards
│ ├── OrderReviewSection.jsx ← "Review Your Order" summary before Place Order
│ └── SupportBanner.jsx ← Support contact bar (phone + chat)
└── FurnitureConfirmationPage.jsx ← Order confirmation page
```

**How it differs from main checkout:**
- **Shared state** -- Same App.jsx state (brand, cart, settings, dark mode). Not a separate app.
- **Inline everything** -- Delivery windows, services, protection plans shown on the page, not behind modals.
- **WG items first** -- Rendered with `DeliveryDetailCard` (delivery window bar, "What's Included" checklist, scheduling); Ship to Home items get simpler cards.
- **Dark mode** -- Full adaptation via the same runtime CSS injection system.

![Furniture checkout in dark mode](../screenshots/furniture-checkout-dark.png)
*Furniture checkout with dark mode enabled, showing warm palette adaptation.*

![Dark mode delivery detail card](../screenshots/furniture-delivery-dark.png)
*DeliveryDetailCard in dark mode with adapted colors and contrast.*

![Dark mode order review section](../screenshots/furniture-order-review-dark.png)
*OrderReviewSection in dark mode with adapted item cards and status indicators.*

**Routing:** When `activePresetId === 'furnitureOnly'` in the main app, clicking "Proceed to Checkout" redirects to `/patina/furniture/` via `window.location.href`. This is an intentional state isolation boundary.

---

## Architecture Overview

> Deep-dive: [ARCHITECTURE.md](ARCHITECTURE.md)

### Single-Page App, No Router

Four "pages" toggled by `currentPage` in App.jsx. All state in App.jsx, flows down via props.

```
App.jsx (root — owns ALL state)
├── settings {} → ControlPanel (reads/writes via onSettingChange)
├── flyoutState → useFlyoutState (reducer, 28 fields)
├── flyoutLogic → useFlyoutLogic (trigger, navigate, resolve)
├── cart → useCart (cart builder items)
├── DS → createDS(mode) — memoized design system tokens
├── brand → getBrand(brandId) from brands.js
├── currentPage → 'cart' | 'checkout' | 'confirmation' | 'masterCardList'
├── orderData → snapshot of order details for confirmation page
├── financingChoice → 'rewards' | 'financing' — earn rewards vs 0% APR toggle
├── splitPayment → { enabled, secondCardId, secondCardAmount, secondCardGuest }
├── showSecondCardModal → controls secondary PaymentMethodModal visibility
├── handlePaymentChange → wrapper that resets financing + split state on card change
├── shippingSpeed → 'standard' | 'nextDay' — rush shipping selection, reset on ineligible cart changes
└── modals → address/payment/gift/SMS/multi-ship open/close state
```

![Control Panel sidebar showing dev mode settings and brand picker](../screenshots/control-panel-dev.png)

### Lazy Loading

Static imports (always loaded):
- `CheckoutPage`, `CartPage`

Lazy imports (loaded on demand via `React.lazy`):
- `ControlPanel`, `CartBuilder`, `Flyout`, `ConfirmationPage`, `MasterCardList`
- `AddressBookModal`, `PaymentMethodModal`, `GiftOptionsModal`, `PersonalizationModal`, `GiftCardModal`, `ShareCartModal`
- `SMSSettingsPanel`, `MultiShipPanel`
- `OnboardingModal`, `PineappleExplosion`, `ReticulatingSplines`

All lazy components are wrapped in `<Suspense fallback={null}>`.

![Checkout page showing shipping, payment, and order summary sections](../screenshots/checkout-full-pottery-barn.png)

---

## Component Map

```
App.jsx
├── ControlPanel (lazy) # Left sidebar: brands, scenarios, settings
│
├── CartPage # Shopping cart view
│ └── SiteChrome # Full page wrapper
│ ├── UtilityBar # Dark top bar: sister brand links
│ ├── Masthead # Search, logo, account/cart icons
│ ├── PrimaryNav # Lifestyle links (Inspiration, Shop by Room...)
│ ├── CategoryNav # Brand-specific categories (Furniture, Bedding...)
│ ├── main # Page content:
│ │ ├── SignInBanner # "Sign in or create an account..."
│ │ ├── CartItemRow ×N # 5-zone layout: product → actions → gift → delivery → utility
│ │ ├── DeliveryGroup # Text header with deliveryWindow + actionLink
│ │ └── CartOrderSummary # Sticky sidebar: totals + checkout buttons
│ ├── ProductCarousel ×2 # "You May Also Like" + "Recently Viewed"
│ └── SiteFooter # 5-column footer
│
├── CheckoutPage # Checkout view
│ ├── Shipping address section # With "Change Address" button
│ ├── Payment section # With "Change Payment" button
│ ├── Cart items (delivery grouped) # Same grouping as CartPage
│ │ └── DeliveryDatePicker # Inline CYODD calendar for perishable items
│ ├── Gift options, SMS, Multi-ship # Secondary features
│ └── Order Summary sidebar # Totals + Place Order
│
├── ConfirmationPage (lazy) # Order confirmation view
│ ├── Success header + order number # Green checkmark + generated order #
│ ├── Shipping details # Address + estimated delivery
│ ├── Delivery-grouped item cards # Items from the placed order
│ ├── Payment & billing totals # Card used + order total breakdown
│ └── "You May Also Like" sidebar # Cross-sell product recommendations
│
├── Flyout (lazy) # NLA/XBO/Partial resolution system
│ └── FlyoutContainer # Shell: header + scrollable body + footer
│ ├── GroupSummaryScreen # All items in a group (grouped mode)
│ ├── ItemDetailScreen # Single item detail
│ │ └── AlternativesPanel # Replacement suggestions
│ │ └── ProductCard ×N # Individual alternative cards
│ └── FlyoutFooter # Action buttons (remove/swap/keep)
│

![NLA flyout showing group summary of unavailable items](../screenshots/flyout-nla-group.png)

├── Modals (all lazy)
│ ├── AddressBookModal # 100 addresses, search, A-Z nav
│ ├── PaymentMethodModal # Saved cards + PayPal + Apple Pay
│ ├── GiftOptionsModal # Gift message + wrap
│ ├── PersonalizationModal # 3-step monogram editor (design → text/color → apply)
│ ├── GiftCardModal # Gift card detail editor (physical + eGift forms)
│ ├── SMSSettingsPanel # 3 notification toggles
│ └── MultiShipPanel # Per-item address assignment
│
├── CartBuilder (lazy) # Custom cart overlay
│ ├── ItemTypePicker # Category grid
│ ├── AttributePanel # Attribute toggles
│ └── CartPreview # Right panel with items + totals
│
├── LegalModal (lazy) # Terms & Conditions / Privacy Policy popup
│
├── OnboardingModal (lazy) # Walkthrough tutorial
│ └── CoachMark # Contextual hints inside flyout
│
└── Easter Eggs (lazy)
 ├── PineappleExplosion # Ctrl+Shift+P
 └── ReticulatingSplines # Ctrl+Shift+L
```

---

## State & Hooks

### React Contexts

Three contexts eliminate prop drilling for values needed across many components:

| Context | Hook(s) | Provides | Provider Location |
|---------|---------|----------|-------------------|
| `PatinaContext` | `useDS()`, `useBrand()`, `usePatinaContext()` | DS tokens + brand object | App.jsx (inside MobileLayout, outside SiteManagement) |
| `MobileLayoutContext` | `useMobileLayout()` | `{ isMobileLayout, isTabletLayout }` | App.jsx (outermost) |
| `SiteManagementContext` | `useSiteManagement()` | Dev-only content override system | App.jsx (inside PatinaContext) |

**PatinaContext** (v1.0.8.44) — `DS` and `brand` are created once in App.jsx and needed by
~250 components. Before this context, they were drilled 3–5 levels deep through intermediate
components that didn't use them. Components can adopt `useDS()` / `useBrand()` incrementally;
existing prop-based access continues to work during migration.

**Migration status:** SiteChrome subtree fully migrated (UtilityBar, Masthead, PrimaryNav,
CategoryNav, ProductCarousel, SiteFooter). CartPage, CheckoutPage, and FurnitureCheckoutPage
subtrees still use props — migrating incrementally in future PRs.

### useFlyoutState (28 fields)

Manages the flyout panel state via `useReducer`. Key fields:

| Field | Type | Purpose |
|-------|------|---------|
| `showFlyout` | boolean | Main visibility toggle |
| `flyoutType` | string | `'nla'` / `'backorder'` / `'partial'` / `'addressBook'` / etc. |
| `cartItems` | array | Copy of cart items with `availability` field |
| `currentGroup` | string | Grouped mode: `'nla'` / `'partial'` / `'backorder'` |
| `currentGroupIndex` | number | Index within current group |
| `showGroupSummary` | boolean | Show group overview vs. item detail |
| `showAlternatives` | boolean | Show alternatives carousel |
| `flyoutSnapshot` | array | Snapshot of unavailable items at trigger time |
| `pendingDecisions` | array | Queued `{type, item, replacement/qty}` decisions |
| `cartConfirmations` | array | Toast notifications after resolution |

Returns the state object plus individual setters for each field.

### useFlyoutLogic

Business logic layer on top of flyoutState. Key functions:

| Function | What It Does |
|----------|-------------|
| `triggerFlyout(isGroupedMode)` | Snapshots unavailable items, groups by type, opens flyout |
| `handleRemoveItem()` | Queues a remove decision, advances to next item |
| `handleSwapItem(alt)` | Queues a swap decision with the chosen alternative |
| `handleReservePartial()` | Queues a partial reserve (keep available qty only) |
| `handleKeepAllBackorder()` | Accepts all backorder items at once |
| `handleSeeAlternatives()` | Toggles to alternatives view |
| `moveToNextItem()` | Navigates to next unavailable item or next group |
| `closeFlyout()` | Applies all pending decisions to the cart, shows confirmation toasts |

**Decision queue pattern:** User actions don't modify the cart immediately. Each action (remove, swap, reserve) is queued in `pendingDecisionsRef`. When the flyout closes, all decisions are applied in a single batch via `applyAllDecisions()`.

### useCart

Simple CRUD for cart builder items:

| Function | Purpose |
|----------|---------|
| `addItem(item)` | Add an item to the builder cart |
| `removeItem(id)` | Remove by ID |
| `updateItem(id, updates)` | Partial update |
| `setQuantity(id, qty)` | Update quantity |
| `clearCart()` | Empty the cart |
| `loadCart(items)` | Replace cart with an array of items |

### Settings Object

35 keys in `DEFAULT_SETTINGS` (App.jsx). Props, not context. Copy tone derived from
`stylingMode` (Today = Functional, Patina = Warm).
`onSettingChange(key, value)` updates individual keys. Full reference: USER-GUIDE.md.

New in v0.9.38.0:
- `detailsStyle` (`'current'` | `'styled'`) — Visual treatment for item detail boxes. Styled mode adds a 3px brand-colored left border, tinted background, logo-font header with icon, ring on color swatches, and indented quote treatment for messages.
- `pbLinkColor` (`'current'` | `'lilac'`) — Action link color for Pottery Barn. Lilac (#7B5E7B) applies plum-lilac with semi-bold weight to action links (Remove, Save for Later, Edit, etc.). Legal links stay blue. Only visible in Control Panel when PB is the active brand.

New in v0.9.40.0:
- `cyoddDisplay` (`'on'` | `'off'`) — Controls visibility of the CYODD (Choose Your Own Delivery Date) inline calendar picker on perishable items in the checkout page. Default: `'on'`.

---

## Key Flows

### Scenario → Flyout → Resolution

```
1. User clicks scenario button (e.g., "Worst Case")
 → handleLoadScenario('worstCase')
 → flyoutState.cartItems = SCENARIOS.worstCase.cart (or getCart(brandId) for dynamic scenarios)
 → currentPage = scenario.targetPage || 'checkout'

2. User clicks "Trigger Flyout"
 → triggerFlyout(isGroupedMode)
 → Snapshot unavailable items
 → Group by availability type (nla/partial/backorder)
 → showFlyout = true

3. Flyout renders GroupSummaryScreen (grouped mode)
 → Shows all NLA items as a group
 → User clicks "Continue" → ItemDetailScreen for first NLA item

4. User resolves each item
 → handleRemoveItem() / handleSwapItem(alt) / handleReservePartial()
 → Decision queued in pendingDecisionsRef
 → moveToNextItem() → next item or next group

5. All items resolved → closeFlyout()
 → applyAllDecisions() mutates cartItems
 → Confirmation toast summarizes changes
```

### Cart Builder → Cart Page → Checkout

```
1. User clicks "Build Cart" → CartBuilder overlay opens
2. Choice screen (portrait layout): "Quick Start" or "Custom Cart"
3a. Preset mode: Multi-select presets → items accumulate, tagged with presetId
3b. Custom mode: Pick item types, configure attributes, add one at a time
4. Clicks "Load Cart"
 → handleLoadCart(builderItems)
 → currentPage = 'cart'

5. CartPage renders with SiteChrome
 → Items normalized via normalizeItem()
 → resolveDeliveryGroupType() reads item attributes to determine group
 → Special items routed: giftCard/donation → 'digital', freeSwatch → 'freeSwatch'
 → Grouped into up to 9 delivery types via groupByDelivery()
 → Groups ordered by DELIVERY_GROUP_ORDER (Ship to Home → Doorstep → White Glove → BOPIS → Ship to Store → Backorder → Perishable → Digital → Free Swatch)

6. User clicks "CHECKOUT" in CartOrderSummary
 → currentPage = 'checkout'
```

**Multi-room state:** `loadedPresetIds` is a `Set` of preset IDs. In preset mode, clicking a preset toggles it: adds its items (tagged with `presetId`) or removes them. In custom mode, presets always append.

**Preset sections:** `PRESET_SECTIONS` groups the 28 presets into 4 labeled sections (Quick Builds, Rooms, Unique Rooms, Events). CartBuilder iterates sections for grouped rendering with thin headers. `PRESET_MAP` provides O(1) lookup by preset ID.

**Special preset fields** (used by non-room presets):
- `isQuickCart: true` — `buildPresetCart` dynamically generates 3–8 random items from all available `ITEM_TYPES` for the brand.
- `pickRange: [min, max]` — randomly samples between min and max items (inclusive) from the pool (e.g., Average Cart picks 1–4).
- `pickCount: N` — randomly samples exactly N items from the pool via Fisher-Yates shuffle.
- `brandItems: { groupKey: itemSpec[] }` + `brandMap: { brandId: groupKey }` — per-brand item lists. `buildPresetCart` resolves the brand group via `brandMap[brandId] || 'home'` (e.g., Gift Registry loads baby items for PBK, kitchen for WS).
- `brandOnly: ['brand-id', ...]` — restricts the preset to specific brands. CartBuilder shows brand abbreviation badges on the tile (e.g., "PBK / PBT only") and disables the preset when the active brand is not in the list.
- `giftMessages: { brandId: [...messages] }` — per-brand pool of gift card messages. `buildPresetCart` picks a random message and applies it as `giftCardDetails` on gift card items.

### Legal Modal Threading

`LegalModal` is lazy-loaded and rendered at the App.jsx level. A `setLegalModal` callback is threaded down through multiple paths:

```
App.jsx (legalModal state + LegalModal rendering)
├── CartPage → CartOrderSummary (terms/privacy links)
├── CartPage → SiteChrome → SiteFooter (footer legal bar)
└── CheckoutPage (order summary, footer, security modal)
```

All legal links use consistent WSI blue: `text-[#11618c]` with `font-semibold` and `underline`.

### Brand Switching

```
1. User clicks brand tile (e.g., "WS")
 → setBrandId('williams-sonoma')

2. App.jsx recomputes:
 → brand = getBrand('williams-sonoma')
 → DS = createDS(settings.stylingMode) // memoized, doesn't depend on brand
 → Brand font applied via style={{fontFamily}} on root div

3. Components re-render with new brand:
 → Masthead: new logo
 → CategoryNav: brand-specific categories from navigation.js
 → ControlPanel: brand color on active states
 → Checkout/Cart: brand.primaryColor on buttons
```

---

## Data Layer

| File | Purpose | Key Exports |
|------|---------|-------------|
| `src/data/shippingRates.js` | Real WSI shipping rate tables — standard parcel (order-total tiers), White Glove (flat rate per order by zone), doorstep (flat rate per order by zone), delivery type classifiers, ZIP-to-zone mapping. | `STANDARD_PARCEL_TIERS`, `WHITE_GLOVE_RATES`, `DOORSTEP_RATES`, `DEFAULT_ZONE`, `FREE_DELIVERY_TYPES`, `PARCEL_DELIVERY_TYPES`, `ZIP_ZONE_MAP`, `getZoneForZip()` |
| `src/data/deliveryTypes.js` | 9 delivery group type definitions (visual metadata, colors, icons, badges, date params, actionLink). Includes `perishable` type with `isCYODD: true`. | `DELIVERY_GROUP_TYPES`, `DELIVERY_GROUP_ORDER` |
| `src/data/deliveryRoutes.js` | CYODD route schedules (mwf, tts, mt, ws, daily), zip prefix→route mapping, delivery date calculation | `getRouteForZip()`, `getAvailableDeliveryDates()`, `formatDeliveryDate()` |
| `src/data/scenarios.js` | 5 preset carts with availability fields. BOPIS Order uses dynamic `getCart(brandId)` pattern. Random Order Difficulty engine (~1% checkout trigger). | `SCENARIOS` (keyed by ID), `generateRandomDifficulty()`, `ORDER_DIFFICULTY_PROBABILITY` |
| `src/data/alternatives.js` | Replacement items per unavailable itemNum | `ALTERNATIVE_ITEMS`, `getAlternatives()` |
| `src/data/brands.js` | 9 WSI brands with colors, fonts, logos, features | `BRANDS`, `getBrand()`, `BRAND_IDS` |
| `src/data/navigation.js` | Per-brand categories, sister brands, lifestyle nav, footer | `BRAND_CATEGORIES`, `SISTER_BRANDS`, `LIFESTYLE_NAV`, `getFooterColumns()` |
| `src/data/promoCodes.js` | Shared demo promo code dictionary (6 codes: percent, flat, freeShipping) | `PROMO_CODES` |
| `src/data/charities.js` | Brand-specific charity data for donation widget + SVG logos | `BRAND_CHARITIES`, `getCharity()`, `getCharityLogoSVG()`, `CHARITY_LOGOS` |
| `src/data/protectionPlanData.js` | Allstate protection plan coverage data by item category (5 categories: upholstered, hardSurface, lighting, rug, electric) | `getCoverageDetails()`, `getPlanCategoryLabel()`, `PLAN_CATEGORIES`, `COVERAGE` |
| `src/data/productImages.js` | Image key → URL registry (~16,506 real product photos, 100% coverage) | `getProductImageUrl()` |
| `src/data/products/` | Per-brand product catalogs (9 files) + gift card + physical gift card denominations + free swatch packs | `getCatalog()`, `getRandomProduct()` |
| `src/data/addresses.js` | Seeded random address generator | `generateRandomAddresses(n)` |
| `src/data/stores.js` | Real WSI brand store locations (SF Bay Area / Sacramento) for BOPIS | `getStoresForBrand()`, `sortStoresByDistance()`, `filterByRadius()` |
| `src/data/itemTypes.js` | 40 item type definitions (31 standard + 5 personalized + 4 special) + eligibility rules + behavioral flags | `ITEM_TYPES`, `getItemType()` |
| `src/data/onboardingSteps.js` | Walkthrough steps + coach mark hints | `getOnboardingSteps()` |
| `src/data/paymentCards.js` | Centralized saved credit card data + Key Rewards earn-rate logic | `SAVED_CARDS`, `getCard()`, `isKeyRewardsCard()`, `getEarnRate()` |
| `src/data/personalizationDesigns.js` | 8 monogram/embroidery design templates, thread color palettes, brand-aware ordering helpers | `PERSONALIZATION_DESIGNS`, `THREAD_COLORS`, `getDesignsForBrand()`, `getColorsForBrand()` |
| `src/data/copy system.js` | Patina-specific copy + tone API for 38+ patinas (~12,917 lines). `copy resolver(DS, key)` for user-facing strings (~200 keys/patina, ~360 call sites). `tone resolver(DS)` for structural tone config (fontFamily, casing, warmth, formality). Both return `null` for production modes. | `copy resolver()`, `copy batch resolver()`, `design mode ID resolver()`, `tone resolver()` |
| `src/data/emptyCartData.js` | Products for empty cart carousels + category image map | `RECENTLY_VIEWED_ITEMS`, `RECOMMENDATION_ITEMS`, `CATEGORY_IMAGE_MAP` |
| `src/data/roomPresets.js` | 42 preset scenarios in 4 sections (Quick Builds, Rooms, Unique Rooms, Events). Supports `isQuickCart` (dynamic random), `pickRange` (random range), `pickCount` (fixed sample), `brandItems`/`brandMap` (per-brand lists), `preferCollection` (collection-matching), `brandOnly` (brand restriction), and `giftMessages` (gift card message pools). `HOLIDAY_PATINA_MAP` maps holiday IDs to seasonal patina IDs for auto-switch. | `ROOM_PRESETS`, `PRESET_SECTIONS`, `PRESET_MAP`, `HOLIDAY_PATINA_MAP`, `buildPresetCart()`, `generateEmailFromName()`, `generateFutureDate()` |
| `src/utils/productSvg.jsx` | Product image HTML, category SVG placeholders, credit card SVG | `getProductImageHtml()`, `generateCategorySVG()`, `generateCreditCardSVG()` |
| `src/utils/urlParams.js` | URL deep linking: parse and build shareable URL parameters. Two layers: first-class params (`brand`, `mode`, `page`, `scenario`, `preset`, `demo`, `device`, `signedIn`, `user`) and generic `s.*` params for any setting. Only non-default values appear in URL. | `parseUrlParams()`, `buildUrlParams()`, `buildShareUrl()`, `URL_DEFAULTS` |

### Item Shapes

Two item shapes exist and are normalized to a common format:

**Scenario items** (from `scenarios.js`):
```javascript
{ name, itemNum, image, price, salePrice, qty, delivery, deliveryType, availability }
```

**Cart builder items** (from `useCart`):
```javascript
{ id, itemTypeId, productName, productSku, basePrice, quantity, attributes, brandId }
```

Both are normalized by `normalizeItem()` in CartPage.jsx and CheckoutPage.jsx into a common shape for rendering.

### Registry Completion Discount (v1.0.8.48)

The completion discount flow is triggered by loading the "Complete the Registry" Cart Builder preset. Key mechanics:

- **Auto sign-in**: The `registryCompletion` preset has a `registrant` field on cart items (`{ email, firstName, lastName }`). App.jsx detects this field and automatically signs in as the registrant across all 3 load paths (handleLoadCart, URL param loader, `window.__PATINA.loadPreset`). No manual sign-in required in demos.
- **RegistryCompletionBanner**: Patina-only cart banner rendered above items when `registryCompletion` is active. Shows eligible/expired states, occasion label, per-item NLA and backorder rows, and an excluded-items section. `completionWindowEnd` drives the window close date display.
- **CartItemRow delivery bar**: NLA items get a red ✕ + "Not available" row. Backorder items get an amber ◷ + "Ships around [Month Year]" row with the discount callout for completion items. The **60-day gate** suppresses backorder status for items restocking sooner than 60 days — they show as available.
- **SignInBanner**: Receives `registryCompletion` and `completionWindowEnd` props from CartPage. The signed-in greeting adapts based on `status` and proximity to the window close date (30-day expired gate).
- **Backorder date formatting**: All date display uses `formatBackorderDate(isoDate)` from `formatting.js`. Single source of truth — changing the format updates CartItemRow, ItemDetailScreen, ProductCard, and ConciergePanel simultaneously.
- **Exclusion categories**: Lighting, lamps, kitchen electrics (stand mixers, espresso machines), perishable foods, clearance items, and gift cards are excluded from the 15% discount. Shown in the excluded items section of RegistryCompletionBanner.

### Allstate Protection Plan (CartItemRow + ProtectionPlanModal)

Warranty-eligible items show an opt-in Allstate protection plan checkbox and a "What's covered" details popup. Key details:

- **Eligibility**: Determined by `WARRANTY_ELIGIBLE_TYPES` set (built from `itemTypes.js` entries with `warrantyEligible: true`). Includes furniture, lighting, rugs, and electrics (WS-only). Builder items check `attributes.warrantyEligible`; scenario items check `itemTypeId` against the set.
- **Pricing**: ~11% of the item's effective unit price (sale price if on sale, regular otherwise), rounded to the nearest dollar. Promos don't affect it.
- **Brand copy**: `PROTECTION_COPY` map in CartItemRow.jsx provides brand-specific headlines (e.g., PB → "Worth Protecting", WS → "Safeguard Your Investment"). Falls back to "Protect Your Purchase". In **Today mode**, all brands show the plain functional label "Add:" instead — the brand personality taglines only appear in Patina mode.
- **"What's covered" popup**: Opens `ProtectionPlanModal` (popup mode) or renders `ProtectionPlanBody` inside the flyout shell (flyout mode), depending on the `modalDisplay` setting. Content is category-specific — 6 image categories: upholstered, hardSurface, lighting, rug, electric, kids.
- **Accident imagery**: Real stock photography (Unsplash, free commercial use) in `public/images/products/protection-plans/`. 6 category-specific "life happens" photos: wine glass splash (upholstered), coffee stain (hard surface), spilled coffee (rug), shattered glass (lighting), flour mess (electrics), paint-covered hands (kids). `getAccidentImage(itemTypeId, brandId)` selects the right photo — PBK, PBT, and Dormify always get kid-specific imagery regardless of item category.
- **Category headlines**: Unified "For every '___' moment" pattern: 'oh no' (upholstered), 'oops' (hard surface), 'not the rug!' (rug), 'watch out!' (lighting), 'did that just happen?' (electric), "it wasn't me!" (kids).
- **CTA verbs**: `PROTECTION_CTA` map in ProtectionPlanModal.jsx: PB → "Protect It", WS → "Safeguard It", PBK → "Kid-Proof It", WE → "Keep It Flawless", RJ → "Preserve It", GR → "Sustain It", DM → "Dorm-Proof It". Stacked footer: brand-colored primary CTA ("Protect It for $XX") + "Not Now" secondary.
- **Coverage data**: `src/data/protectionPlanData.js` exports `getCoverageDetails(itemTypeId)` which maps each itemTypeId to a plan category and returns duration, label, covered[], notCovered[], claimProcess[], and terms.
- **Callback**: `onShowProtectionDetails` threaded from App.jsx → CartPage → CartItemRow. App.jsx checks `modalDisplay` setting to route to popup or flyout. `onAddProtectionPlan` wired through App.jsx → Flyout.jsx for functional plan-add from flyout mode.
- **Status indicators**: "In Stock & Ready to Ship" and "Free Shipping" use green dots (non-interactive), not checkmarks, to avoid implying interactivity. Dots sit in `w-4` containers matching the checkbox width for alignment.

### Special Item Types (v0.9.28.0)

Four special item types live in a `special` category: `giftCard`, `physicalGiftCard`, `freeSwatch`, and `donation`. (Five additional personalized item types live in a separate `personalized` category — see Personalization System below.) Special items use a `specialItemType` field and behavioral flags defined in `itemTypes.js`:

| Flag | giftCard | physicalGiftCard | freeSwatch | donation |
|------|:--------:|:----------------:|:----------:|:--------:|
| `isPhysical` | false | true | true | false |
| `isFree` | false | false | true | true |
| `isDonation` | false | false | false | true |
| `skipQuantity` | false | false | false | false |
| `skipProtection` | true | true | true | true |

**Detection pattern** (CartItemRow.jsx): Items are identified via helper booleans (`isGiftCard`, `isFreeSwatch`, `isDonation`, `isSpecialItem`) derived from `specialItemType` on the normalized item.

**Conditional rendering** for special items:
- Physical gift cards show real product photos (`object-cover`, ~1:1 ratio) from `{prefix}-physical-gift-card` image keys (8 brands, no Dormify)
- eGift cards show brand faceplate images (`object-contain`, 5:3 ratio) from `{prefix}-egift-card-faceplate` image keys
- Free swatches fall back to violet Palette icon
- Delivery status row hidden for non-physical items
- Protection plan hidden when `skipProtection` is true
- Donation items show charity logo via `getCharityLogoSVG()`
- Free swatch items show static "Quantity: X" text instead of quantity stepper
- Only "Remove" action shown (no "Save for Later" or "Move to Wishlist")

**Delivery routing** (CartPage.jsx `resolveDeliveryGroupType()`): `giftCard` and `donation` route to the `digital` delivery group; `freeSwatch` routes to its own `freeSwatch` delivery group.

**Digital delivery group** (deliveryTypes.js): Teal-colored group with "Sent via Email" label, email icon, and "Instant" badge. Seventh entry in `DELIVERY_GROUP_ORDER`.

**Free Swatch delivery group** (deliveryTypes.js): Group with `actionLink` field for an inline action link rendered in the header. Eighth entry in `DELIVERY_GROUP_ORDER`.

**Donation state**: Donation items are managed as cart items (not local state). `CartOrderSummary` derives the donation total from cart items and displays it as a line item. `calculateCartTotals()` in `pricing.js` tracks donations separately and returns a `donationTotal` field. `handleAddDonation()` in App.jsx adds a donation item to the cart.

**Cart builder**: `donation` is filtered out of the `ItemTypePicker` grid since donations are added via the dedicated donation widget. All 9 brands include `'special'` in their `categories` array.

**Product catalogs**: Each brand now exports `giftCard` (eGift Card, 5 denominations: $25, $50, $100, $150, $250), `physicalGiftCard` (Physical Gift Card, 5 denominations: $25, $50, $100, $150, $250), and `freeSwatch` (2-4 fabric swatch packs) product arrays.

### Personalization System (v0.9.34.0)

Five item types in the `personalized` category have `personalizationRequired: true`: `personalizedBlanket`, `personalizedBackpack`, `personalizedTowel`, `personalizedLuggage`, and `personalizedGift`. These items always include personalization — it is not an optional toggle.

**Attribute shape:** Personalized cart items carry an `attributes.personalization` object:
```javascript
{
 text: 'ABC', // Monogram/embroidery text
 designId: 'classicSerif', // Design template ID
 designName: 'Classic Serif',
 colorId: 'navy', // Thread color ID
 colorName: 'Navy',
 colorHex: '#1e3a5f', // Hex for rendering the swatch dot
 price: 17, // Flat $17 personalization fee
 type: 'monogram' // Personalization type
}
```

**PersonalizationModal** (`src/components/checkout/PersonalizationModal.jsx`): Lazy-loaded 3-step editor for customizing monogram/embroidery on personalized items.

| Step | Screen | What Happens |
|------|--------|-------------|
| 1 | Select Design | 8 font/monogram styles shown in a 3x3 grid. Order varies by brand personality (formal-first for PB/MG, playful-first for PBK/PBT/DM). |
| 2 | Edit Design | Text input for monogram + thread color picker. Base palette shared across all brands; each brand adds 2-3 extra colors via `getColorsForBrand()`. |
| 3 | Summary + Apply | Preview of final design. "Apply" updates the cart item's `attributes.personalization`. |

**Design data** (`src/data/personalizationDesigns.js`): Contains 8 design templates (`PERSONALIZATION_DESIGNS`), thread color palettes (`THREAD_COLORS`), and brand-aware ordering/color helpers (`getDesignsForBrand()`, `getColorsForBrand()`).

**Cart rendering** (CartItemRow.jsx): Personalized items show the design name, monogram text, thread color with a colored swatch dot, and the $17 fee below the product details. An "Edit Design" button opens the PersonalizationModal.

**Brand coverage**: PBK, PBT, and MG have real product photos for personalized items. Other brands use the standard SVG placeholder system.

### Gift Card System (v0.9.35.0)

Two gift card item types exist: `giftCard` (eGift Card, digital delivery) and `physicalGiftCard` (Physical Gift Card, ship-to-home delivery). The `giftCard` label was renamed from "E-Gift Card" to "eGift Card" in this version. Physical gift cards are shippable, gift-wrap eligible, and BOPIS eligible.

**Attribute shape:** Gift card cart items carry an `attributes.giftCardDetails` object:
```javascript
{
 to: 'Jane', // Recipient name
 from: 'John', // Sender name
 message: 'Happy Birthday!', // Message line 1 (50 chars for physical, 250 for eGift)
 messageLine2: 'Enjoy!', // Message line 2 (50 chars, physical only)
 recipientEmail: 'j@mail.com', // Recipient email (eGift only)
 deliveryDate: '2026-03-15', // Scheduled delivery date (eGift only)
 isEGift: true // true for eGift, false for physical
}
```

**GiftCardModal** (`src/components/checkout/GiftCardModal.jsx`): Lazy-loaded modal with two form modes depending on card type. Physical cards show To/From fields and two 50-character message lines. eGift cards show To/From/Email fields, a single 250-character message, and a custom inline calendar grid for delivery date selection.

**Cart rendering** (CartItemRow.jsx): Both gift card types display To/From and message details below the product info. eGift cards additionally show an "Edit" button that opens the GiftCardModal for editing details.

**Demo data** (CartPage.jsx): `normalizeItem()` auto-generates demo gift card details when items are loaded without explicit `giftCardDetails`, so gift cards always display with realistic placeholder data.

**Product catalogs**: Each brand exports `physicalGiftCard` (5 denominations: $25, $50, $100, $150, $250) alongside the existing `giftCard` denominations.

### Cart Polish Props (v0.9.38.0)

Three new features add 4 new props threaded from App.jsx through CartPage to CartItemRow, plus 3 props to CheckoutPage:

| Prop | Type | Source | Consumed By | Purpose |
|------|------|--------|-------------|---------|
| `onToggleGift` | `(itemId) => void` | App.jsx (`handleToggleGift`) | CartItemRow | Toggles `isGift` on `item.attributes` for eligible items |
| `detailsStyle` | `'current'` \| `'styled'` | App.jsx (setting) | CartItemRow | Controls visual treatment of detail boxes (color swatches, messages, personalization) |
| `linkColor` | string (hex) | App.jsx (computed) | CartItemRow, CheckoutPage | Action link color — default blue or PB lilac (#7B5E7B) |
| `linkWeight` | string | App.jsx (computed) | CartItemRow, CheckoutPage | Link font weight — default or `font-semibold` for lilac |
| `giftItemCount` | number | App.jsx (computed) | CheckoutPage | Count of items with `isGift` attribute for Gift Options badge |

**Gift eligibility**: Non-special items (not eGift Card, Physical Gift Card, Free Swatch, Donation) and non-White-Glove items are eligible for the gift checkbox.

**Styled details mode**: When `detailsStyle === 'styled'`, detail boxes get a 3px left border in `brand.uiColor`, a subtle tinted background (`brandAccent + '08'`), logo-font header with icon, ring outline on color swatches, and indented quote treatment for gift messages.

**PB lilac links**: When `pbLinkColor === 'lilac'` and the active brand is Pottery Barn, `linkColor` resolves to `#7B5E7B` and `linkWeight` to `font-semibold`. Applied to action links (Remove, Save for Later, Edit, Change Address, Change Payment). Legal links (Terms, Privacy) are excluded and remain WSI blue.

### UI Component Inventory

Per-component reference (props, DS tokens, brand awareness, responsive behavior):
[`UI-COMPONENT-INVENTORY.md`](../reference/UI-COMPONENT-INVENTORY.md) -- 49 components across 9 directories.

### Component Registry

Last-modified version for every source file. Update this table when you touch a file.

#### Components

| File | Last Modified | Notes |
|------|:------------:|-------|
| `App.jsx` | v1.0.8.58 | Root: all state, 73 settings incl. `splitName` (copyTone removed — now derived from stylingMode) (removed swapCTAMode, removeAction, partialReserveInstead), modal wiring, full reset (now resets holidayMode + saleMode on cart clear), handleAddDonation, handleToggleGift, PersonalizationModal + GiftCardModal state, orderData + handlePlaceOrder + handleContinueShopping, 4-page navigation (cart/checkout/confirmation/masterCardList), computed linkColor/linkWeight/giftItemCount, cyoddDisplay setting, BOPIS Order scenario with targetPage support, lazy-loaded MasterCardList, devicePreview setting + device frame wrapper + isMobilePreview prop threading to Flyout. Sign-in state: showSignIn, isSignedIn, signedInUser + handleOpenSignIn/handleSignIn/handleSignOut + lazy SignInModal render block. handleSignIn now restores 2–3 saved-for-later items from the brand catalog when cart is empty. onEditPersonalization + detailsStyle wired to CheckoutPage. onCreateAccount wired to ConfirmationPage (sets isSignedIn + signedInUser). $99,999 order ceiling via handleProceedToCheckoutWithCeiling + checkoutError state. Now passes `modalDisplay` to Flyout for popup/flyout mode. Protection plan: showProtectionDetails state + handleShowProtectionDetails (popup/flyout routing) + ProtectionPlanModal render block + onShowProtectionDetails threaded to CartPage. Payment enhancements: financingChoice state ('rewards' / 'financing'), splitPayment state ({ enabled, secondCardId, secondCardAmount, secondCardGuest }), showSecondCardModal for secondary PaymentMethodModal, handlePaymentChange wrapper that resets financing + split state on card change. Rush shipping: `shippingSpeed` state ('standard' / 'nextDay'), passed to CheckoutPage as prop, snapshotted in orderData, auto-resets on ineligible cart changes. New settings: `selectAllOnFocus` (default true), `useDifferentAddress` (default true) — threaded to InlineAddressForm and InlinePaymentForm. **Auto sign-in for completion presets**: presets with a `registrant` field on any cart item auto-sign-in as that registrant across all 3 loading paths (handleLoadCart, URL param loader, window.__PATINA.loadPreset). Enables registry completion discount without manual sign-in in demos. |
| `main.jsx` | v0.7.0.0 | React entry point (unchanged since foundation) |
| **furniture/** | | |
| `FurnitureCheckoutPage.jsx` | v1.0.8.64 | Confidence-first checkout for furniture orders. 4-step progress (Cart → Checkout → Review → Confirmation). White Glove items first, larger product images, wider spacing. DeliveryDetailCard for WG items, ProtectionPlanCard inline, OrderReviewSection before Place Order, SupportBanner. Uses WhiteGloveIcon for WG delivery groups (conditional 32px sizing). Uses `ctaColor` for Place Order buttons. Dark mode fully adapted. B2B/associate account support: tier discounts, tax exemption, company/employee banners. `coverageDisplay` prop for inline vs modal protection plan coverage. Guest checkout: gift card / reward cert entry and split tender rendered for guests. `selectAllOnFocus` and `useDifferentAddress` props threaded to InlineAddressForm and InlinePaymentForm. WG banner copy fixed to "included for your furniture" (was "all items") — non-furniture items ship separately and are explicitly noted. |
| `FurnitureConfirmationPage.jsx` | v0.9.99.65 | Order confirmation page for the furniture checkout sandbox. Print/Preview Email buttons, Start Over section + sandbox disclaimer. |
| `DeliveryDetailCard.jsx` | v0.9.99.50 | Rich delivery detail card for White Glove items: visual delivery window bar, "What's included" checklist, scheduling copy, optional WG/doorstep radio card selector. Sharp corners throughout (no rounded-sm/rounded-full). WhiteGloveIcon at 26px (header) / 24px (radio). Dark mode adapted with warm palette. |
| `ProtectionPlanCard.jsx` | v1.0.8.59 | Inline protection plan cards for furniture items with coverage details, brand-tinted selected state, toggle button. Plans priced at ~11% of effective unit price. Dark mode adapted. Inline coverage expansion mode via `coverageDisplay` prop: 'inline' toggles an expanded section showing covered/not-covered lists, claim process, and terms from protectionPlanData.js; 'modal' calls `onShowCoverage` to open AllstateModal. Inline styles extracted to useMemo. |
| `OrderReviewSection.jsx` | v0.9.99.50 | "Review Your Order" summary before Place Order. Each item with delivery method/window and protection status. WhiteGloveIcon at 18px. Dark mode adapted. |
| `SupportBanner.jsx` | v1.0.8.59 | "Questions about your order?" bar with phone number and Design Specialist chat link. Dark mode adapted. Inline styles extracted to module constants. |
| **cart-builder/** | | |
| `CartBuilder.jsx` | v1.0.4.1 | Choice screen + preset/custom modes, section-grouped presets, brand-aware styling, brandOnly badges, isHolidayEvent item count display (4–7 items), holiday preset → patina auto-switch via `HOLIDAY_PATINA_MAP` |
| `CartPreview.jsx` | v0.9.26.0 | Right panel: items + totals, brand-colored load button |
| `AttributePanel.jsx` | v0.9.74.0 | Attribute toggles per item (limitedTimeOffer, lowStock, personalization badge). Clearance auto-enables Final Sale. |
| `ItemTypePicker.jsx` | v0.9.35.0 | Category grid (37 item types, donation filtered out) |
| **cart-page/** | | |
| `CartPage.jsx` | v1.0.8.64 | Cart layout + normalizeItem + 9 delivery group types, special item routing, perishable routing, donation from cart, sale/holiday, saved items carousel, sort order, SHARE link, auto-generated monogram/madeToOrder/socialProof data, accentColor + deliveryWindow threading. Dynamic BOPIS group labels from itemStoreMap. Shopping Cart header top-aligned with Order Summary. Personalization data threading. Auto-generated gift card details for demo. Threads onToggleGift, detailsStyle, linkColor, linkWeight, onShowProtectionDetails to CartItemRow. Delivery consolidation: 2-week rule merges near-overlapping Ship to Home and White Glove delivery windows. isMobilePreview: conditional single-column layout + threads isMobilePreview to CartItemRow, CategoryGrid, ProductCarousel in empty cart. Sign-in prop threading: onOpenSignIn, isSignedIn, signedInUser, onSignOut → SiteChrome, SignInBanner, empty cart button, Save for Later link. Sign-in-aware empty cart: buttons change to "Track My Order / Start Shopping", subtitle updates contextually, Save for Later copy changes when signed in. Empty cart buttons use explicit `cursor-pointer` (Tailwind v4 fix). normalizeItem now preserves itemTypeId for scenario items (enables protection plan eligibility). Now passes `registryCompletion` and `completionWindowEnd` (from first matching registry item) to SignInBanner for completion-aware greeting. |
| `CartItemRow.jsx` | v1.0.8.48 | 5-zone layout (product → actions → gift → delivery → utility). 3-column flex layout + grey delivery status block with multi-line checkmarks. isMobilePreview: compact 100px images (from 250px), 70px price column (from 140px), dynamic BOPIS store address + "Change Store" / "Switch to Shipping" links, "Switch to In-Store Pickup" on eligible ship-to-home items, social proof, White Glove/Doorstep eligibility box. Brand-colored protection plan checkbox with "What's covered" link → opens ProtectionPlanModal via `onShowProtectionDetails` callback. Red made-to-order + final-sale warnings. Personalization display (design, text, color swatch, fee) + Edit Design button. Gift card details display + Edit button on eGift cards. Gift indicator checkbox (onToggleGift). Styled details boxes (detailsStyle). PB lilac action links (linkColor, linkWeight). Perishable items: Snowflake icon + cold-chain delivery bar. "Free Shipping" badge only for genuinely free delivery types (BOPIS, ship-to-store, digital, free swatch). Physical gift cards show real product photos (object-cover, ~1:1); eGift cards show brand faceplates (object-contain, 5:3). Dormify excluded from physical gift cards. **NLA/backorder delivery bar states**: NLA items show red ✕ + "Not available — this item won't be included in your order." Backorder items show amber ◷ + "Ships around [date] when restocked." — plus "Your 15% discount applies when it ships." for registry completion items. **60-day gate**: backorder status only surfaced when inventory reservation date is 60+ days out; items restocking sooner render as available. |
| `RegistryCompletionBanner.jsx` | v1.0.8.48 | NEW. Patina-only cart banner for registry completion shopping. Occasion-aware header ("YOUR WEDDING REGISTRY", etc.) from registrant's occasion field. Eligible state: 15% discount callout + window end date. Expired state: "Your completion discount window has closed" message. Per-item NLA rows (image + "No longer available — this item won't ship with your order") and backorder rows (image + "Ships around [Month Year] when restocked. Your 15% discount applies when it ships"). Excluded items section ("N items excluded from the completion discount") with per-item "Ships at full price" rows + ⓘ popover explaining exclusion policy. Seven occasion labels: wedding, birthday, graduation, anniversary, baby, housewarming, retirement. Props: `registryCompletion`, `registryItems`, `unavailableItems`, `brand`, `DS`, `isDark`. |
| `AllstateModal.jsx` | v0.9.96.5 | NEW. Allstate protection plan detail modal for cart page. |
| `ProtectionPlanModal.jsx` | v0.9.99.18 | Allstate "What's Covered" coverage popup. Exports `ProtectionPlanBody` (shared content for both popup + flyout) and default `ProtectionPlanModal` (popup wrapper with backdrop, brand accent strip, header, footer CTAs). Category-specific coverage from protectionPlanData.js. Real stock photography per plan category (Unsplash) with "For every '___' moment" headlines. Brand-specific CTA verbs (PROTECTION_CTA map: "Protect It", "Safeguard It", "Kid-Proof It", etc.). Brand-aware image selection: PBK/PBT/Dormify get kid-specific imagery. Stacked footer: primary CTA + "Not Now" secondary. Section headers use uppercase tracking (not icons). |
| `ShareCartModal.jsx` | v0.9.99.3 | Two-tab Share Cart modal (Copy Link + Email). Generated share URLs now include all active deep link params (brand, mode, settings, etc.) so recipients see the same presentation state. Dual render mode: `renderMode='standalone'` (popup) or `'flyoutBody'` (inside flyout shell). DS-aware styling. |
| `MeasureGuideFlyout.jsx` | v0.9.99.40 | NEW. Measure Guide flyout for furniture, rug, and chandelier cart items (Patina mode only). Interactive measurement checklist, parsed dimensions, and pro tips. 10 categories supported. |
| `HolidayCountdownBanner.jsx` | v1.0.4.1 | NEW. Live countdown timer banner for Holiday Mode. 11 holiday-specific color palettes (light + dark), countdown segments (days/hours/min/sec) as styled pills, holiday-specific CTA text, urgency pulse when < 1 hour remains, "Deadline Passed" state. Patina-integrated: font, copy, dark mode, rounded corners. Toggled via `holidayCountdownStyle` setting (countdown vs classic). |
| `StorePickerFlyout.jsx` | v0.9.99.11 | Right-sliding BOPIS store selector. ZIP search + miles filter + brand store list. "Free Store Pickup" CTA per store. Lazy-loaded. ScreenID badge. Now uses DS tokens (flyoutContainer, button.flyout, input.small). Accepts `isMobilePreview` prop for Device Preview support. |
| `PuncPickerFlyout.jsx` | v1.0.8.0 | NEW. PBT-exclusive 3-step right-sliding campus pickup selector. Step 1: college typeahead search (~50 US colleges, matches name/city/state). Step 2: nearby store selection with Haversine distance calc, radius filter (10/25/50 mi). Step 3: pickup date calendar (3-90 days). PBT forest green (#2d4a2d) accent. Dark mode + DS-aware (getToneStyle, getPatinaCtaColor). Escape to close. ARIA combobox/listbox on search. |
| `CartOrderSummary.jsx` | v0.9.99.42 | Sticky sidebar: totals in bg-gray-50 panel with restructured savings layout (Regular Price → Your Savings → Subtotal as result, collapses to just subtotal when no savings), zone-aware shipping via `calculateShipping()` + inline ZIP editor, inline Lucide icons (Package, Truck, Tag, Ticket) on summary lines, checkout buttons, donation line item. **Promo code input** (Patina only — hidden in Today to match production PB): collapsible "Have a promo code?" section with text input + brand-colored Apply button, applied promo pill with discount amount + X remove. Promo discount line between Subtotal and Shipping. SHIP4FREE overrides shipping to FREE. Sign-in-gated promo tile: only signed-in Gold members see their tier badge; everyone else (not signed in, Silver, non-member) sees the "Earn 10% back / Apply Today" acquisition promo. Uses `getEarnRate()` + `isKeyRewardsCard()` from paymentCards.js. KeyHouseIcon SVG for Gold thank-you tile. Accepts `isSignedIn` prop from CartPage. Promo props from App.jsx: `appliedPromo`, `promoInput`, `promoError`, `onApplyPromo`, `onClearPromo`, `onPromoInputChange`. |
| `CategoryGrid.jsx` | v0.9.99.7 | Brand-aware category tile grid. isMobilePreview: forces 2-column grid. |
| `DeliveryGroup.jsx` | v0.9.99.37 | Delivery group header with Lucide icon + brand-colored left-border accent. Accepts `brandColor` prop (overrides per-type accentColor). Shows sublabel text when available. ICON_MAP maps icon names to components (includes WhiteGloveIcon at 28px, other icons at 17px). Today mode: icons hidden (`!DS?.isCurrentDesign`), border already gated. |
| **checkout/** | | |
| `ChatWidget.jsx` | v0.9.99.51 | Simulated Design Specialist chat FAB + slide-up panel. FAQ knowledge base with 50+ topics via chatFaq.js. Priority-weighted keyword matching covers checkout topics (shipping, returns, payments, protection plans, promo codes) and Patina meta-knowledge (modes, brands, control panel, shortcuts, easter eggs). |
| `CheckoutSignInGate.jsx` | v0.9.99.40 | Lazy-loaded checkout sign-in gate modal. 7-screen state machine (initial → accountFound / guestConfirm, accountFound → forgotPassword → codeEntry → newPassword / magicLink). Email entry + social sign-in (Google/Apple) on initial screen. Account found: password + "Forgot your password?" link + "Continue as Guest" secondary option. No account: editable email + guest checkout CTA. Forgot password: radio card method selector (reset code vs. magic link). Code entry: 6-digit input with auto-advance + paste support. Magic link: brand-tinted checkmark confirmation + resend. New password: dual fields with match validation. Dual popup/flyout rendering modes. Business rule: signing in from gate does NOT restore saved-for-later items. ScreenID badges: MODAL-CHECKOUT-GATE, MODAL-CHECKOUT-GATE-PASSWORD, MODAL-CHECKOUT-GATE-GUEST, MODAL-CHECKOUT-GATE-FORGOT, MODAL-CHECKOUT-GATE-CODE, MODAL-CHECKOUT-GATE-MAGIC, MODAL-CHECKOUT-GATE-NEWPASS. |
| `CheckoutPage.jsx` | v1.0.8.64 | Main checkout layout + guest checkout inline forms (InlineAddressForm with inline/autocomplete modes, InlinePaymentForm with card type auto-detection and billing address toggle) + `splitName` prop threading to InlineAddressForm and InlinePaymentForm + 4 PM PT rush cutoff conditional note + tier-aware payment section: Gold/Silver/non-member badges (KeyHouseIcon SVG for both Gold and Silver, phone enrollment CTA for non-members). Card data from paymentCards.js. Tier-aware sidebar promo tile (Gold+Visa thank-you, Gold+other switch nudge, Silver upgrade, Non-member 10% signup). Replaces hardcoded CARD_DATA, delivery icons + accent bars on all group headers, promo ticket SVG on applied codes, shipping label SVG on address section. selectedPayment prop drives display + DS-aware headings (`DS.text.heading`), header padding (`DS.patina.headerPadding`), column gap (`DS.patina.columnGap`), section spacing (`DS.spacing.section`) + registry address privacy (hides street address, shows registrant name) + round-up donation nudge + onPlaceOrder prop wiring + gift count badge on Gift Options button (giftItemCount) + lilac action links (linkColor, linkWeight) + CYODD: isPerishable in normalizeItem, perishable bucket in groupCartItems, scheduledDates state, inline DeliveryDatePicker rendering, cyoddDisplay prop + brand-aware theming: header accent strip, delivery separators, info banners, CYODD controls, delete modal, brandTint() helper + isMobilePreview: conditional single-column layout, mobile Place Order button visibility + realistic shipping via `calculateShipping()` rate tables + functional promo codes (6 discount + 2 error demo), gift card redemption, express checkout (Apple Pay + PayPal, gated by `expressCheckout` prop), checkout error states with processing spinner. CBCC free shipping detection via `isCbccFreeShippingEligible()` + promotional banner, financing choice card (rewards vs 0% APR toggle via `isFinancingEligible()` + `calculateMonthlyPayment()`), split payment UI (second card selection + amount allocation), order summary updates for split payment + financing display. Rush shipping: "Shipping Speed" card between address and payment sections with standard/next-day radio, order-level eligibility via `getNextDayEligibility()`, $27.50 surcharge math, blocker callouts (up to 3), auto-reset on ineligible cart changes, tone-aware copy. A/B Address Book test (Today only): when `abAddressBook` setting is ON and user is signed in, replaces inline address carousel with a single default-address card + "Change >" and "Select Existing Address >" links that open AddressBookModal; includes "Other Shipping Options" section with multi-ship link. Guest checkout: gift card / reward cert entry and split tender now render for guests. `selectAllOnFocus` and `useDifferentAddress` props threaded to InlineAddressForm and InlinePaymentForm. |
| `InlineAddressForm.jsx` | v1.0.8.13 | Guest checkout address entry form (extracted from CheckoutPage). Inline/autocomplete address input modes. `splitName` prop: conditionally renders Full Name (default) or First Name / Last Name fields. Today overrides: forces Full Name (ignores splitName), adds Email (read-only) and Phone fields, removes redundant heading, uses full-width container. **Address autocomplete**: typing 2+ characters in the Street Address field triggers a debounced (200ms) dropdown of matching addresses from a 20-address static pool (simulating Bing Maps). Selecting a suggestion auto-populates street, city, state, zip. Keyboard navigation (↑↓ Enter Escape), click-outside dismiss, ARIA combobox pattern (`role="combobox"`, `role="listbox"`, `role="option"`, `aria-autocomplete="list"`, `aria-expanded`). "Powered by Bing Maps" footer. Works in all 3 design modes with mode-appropriate styling. `selectAllOnFocus` prop: selects all input text on focus. `useDifferentAddress` prop: shows a "Use a different address" clear link below the form. |
| `InlinePaymentForm.jsx` | v1.0.8.13 | Guest checkout payment entry form (extracted from CheckoutPage). Card type auto-detection and billing address toggle (full-row tappable target). `splitName` prop: conditionally renders Full Name or First Name / Last Name in billing address section. **"Change Payment" link** in heading row opens PaymentMethodModal (Apple Pay, PayPal, Affirm). `selectAllOnFocus` prop: selects all input text on focus. `useDifferentAddress` prop: shows a "Use a different card" clear link below the card fields. `onOpenPaymentMethod` prop wires to PaymentMethodModal. |
| `DeliveryDatePicker.jsx` | v0.9.99.48 | Inline calendar picker for CYODD (Choose Your Own Delivery Date) on perishable items. Route-aware date availability via deliveryRoutes.js. |
| `AddressBookModal.jsx` | v0.9.99.50 | 100-address modal with search + A-Z nav + "Ship to Multiple Addresses" footer link (onOpenMultiShip). "ADD NEW ADDRESS" button opens InlineAddressForm inside the modal with full autocomplete support, Save/Cancel buttons. New props: `brand`, `onAddAddress`. |
| `PaymentMethodModal.jsx` | v0.9.99.7 | Card selection modal with card art thumbnails (56px, tilted) for Visa/MC/Amex. Uses generateCreditCardSVG per network. Card data imported from paymentCards.js (was inline SAVED_CARDS). Key Rewards Visa row shows Gold/Silver tier chip when applicable. New `mode` prop ('primary' / 'secondary') and `excludeCardId` prop for split payment — secondary mode filters out the primary card from the list. |
| `GiftOptionsModal.jsx` | v1.0.8.62 | Item-aware gift options: per-item thumbnails, gift toggles, gift wrap ($9.50), eligibility filtering, summary footer. Checkbox 18×18px with rounded corners, text-[13px], mt-3.5 spacing between gift/wrap checkboxes. |
| `LegalModal.jsx` | v0.9.99.7 | Terms & Privacy popup. ScreenID badge (dynamic: TERMS / PRIVACY). |
| `ConfirmationPopover.jsx` | v0.9.2.0 | "Leave checkout?" bubble |
| `SMSSettingsPanel.jsx` | v0.9.99.48 | SMS notification toggles + contextual phone input (replaces hardcoded masked number), edit mode, "Use delivery phone" convenience link when whiteGlovePhone exists. Accepts `isMobilePreview` prop for Device Preview support. |
| `MultiShipPanel.jsx` | v0.9.99.11 | Per-item address assignment with real product images (falls back to itemTypeId for builder items). Accepts `isMobilePreview` prop for Device Preview support. |
| `PersonalizationModal.jsx` | v0.9.99.48 | Lazy-loaded 3-step monogram editor: policy "cannot" warnings rewritten to explanatory language. design grid → text/color input → summary/apply. ScreenID badge. |
| `EmailPreviewModal.jsx` | v0.9.99.6 | Email preview modal for order confirmation. Brand-styled inbox mockup with delivery-grouped items, payment summary, and branded footer. ScreenID badge added v0.9.99.2. |
| `KeyRewardsEnrollment.jsx` | v0.9.99.67 | Key Rewards phone enrollment widget for payment section. Three states: new customer (pre-checked opt-in with billing phone), already enrolled (tier badge), CBCC user (hidden). |
| `AddressVerificationModal.jsx` | v0.9.99.68 | AVS simulation modal: close-match suggestion (corrected address vs original) and not-found error states. Triggered on address submit when `addressVerification` setting is on. |
| `GiftCardModal.jsx` | v0.9.99.48 | Lazy-loaded gift card detail editor with gift card art preview at top (generateGiftCardSVG). Physical (To/From/message) and eGift (To/From/Email/message/calendar date picker) forms. ScreenID badge. |
| `ConfirmationPage.jsx` | v1.0.8.64 | Lazy-loaded order confirmation + Key Rewards earned summary (rewardsTier prop, getEarnRate() from paymentCards.js). PAYMENT_DETAILS derived from SAVED_CARDS import (was inline) + delivery icons + accent bars on group headers, shipping label SVG on address section wrapped in full SiteChrome. Now uses DS tokens: `DS.card.base` for item cards, `DS.patina.divider` for section and inner card dividers. Success header with 4-column layout: Col 1 (order info + Print Order Details), Cols 2-4 (Create Account: message | form fields + CTA | password rules) separated by vertical gray line. Create Account: pre-filled editable email, password with real-time 5-rule validation, brand-colored CTA below password field. Account creation shows success message with sign-in link (no auto-sign-in). Print Order Details as secondary white button, vertically aligned with Create Account CTA. Package icon for order success, UserPlus for account creation. Shipping details, delivery-grouped item cards, payment & billing totals with realistic shipping via `calculateShipping()` rate tables, "You May Also Like" sidebar. SiteChrome carousels suppressed (page has own recs). isMobilePreview: single-column stacked layout, vertical detail rows, 80px item images, horizontal-scroll recommendations. Split payment: dual card display when order was split across two cards. Financing: displays 0% APR monthly payment breakdown when financing was selected. Rush shipping: shows rush label + surcharge in totals when next-day was selected. ScreenID badge. |
| **controls/** | | |
| `ControlPanel.jsx` | v1.0.8.58 | Draggable FAB. Copy Tone toggle removed (now derived from Styling Mode) (gear icon, drag-to-move, click-to-toggle) + floating panel. Desktop: `fixed left-4 top-4 bottom-4 w-[432px] rounded-xl` with opacity+scale animation. Mobile (<768px): full-width bottom sheet with Apple Sheet slide-up animation, swipe-to-dismiss (grab handle pill, 100px threshold + velocity detection, rubber-band resistance). Backdrop click + ESC + X button + FAB re-click to close. Wide pill brand selector, page-aware accordions, brand-aware styling. Global Settings section (all pages): Styling Mode (●Today / ●Patina with colored identity dots + active tagline) at top, Modal Display (Popup/Flyout), Flyout Width (25–50%, dual-tone slider). Checkout-only General Layout: CVN, 3rd-Party Payments, Holiday Mode, Delivery Groups, Device Preview. Address & Payment Entry section: Name Field toggle (splitName: Full Name vs First/Last). detailsStyle + pbLinkColor + cyoddDisplay toggles, BOPIS Order scenario button (brand-gated), Master Card List button (dev mode). Mobile detection consolidated to single `matchMedia('(max-width: 767px)')` source. |
| **dev/** | | |
| `MasterCardList.jsx` | v0.9.86.0 | Comprehensive combo matrix: pulls all products from brand catalog via `getCatalog()`, cycles 40 attribute combos (pricing × qty × flags × delivery types × WG-specific), groups by product category. 50–300 cards per brand, each with a unique real product + attribute configuration. `makeItem()` auto-bridges `image` → `imageKey`. Personalization demo prices standardized to $17. Lazy-loaded. No-op `onShowProtectionDetails` prop. |

![Master Card List showing all CartItemRow variations](../screenshots/dev-master-card-list.png)

| `AnalyticsPanel.jsx` | v0.9.99.68 | Simulated Adobe `digitalData` analytics object display + event log panel. Toggled via `showAnalytics` setting or Ctrl+Shift+A. |
| `ScreenID.jsx` | v0.9.86.0 | Debug screen ID badges. Added FLYOUT-PROTECTION-PLAN screen ID. |
| `SplitScreenContainer.jsx` | v0.9.99.68 | Side-by-side brand comparison view for design review. |
| `SMPanel.jsx` | v1.0.8.37 | Site Management Hypervisor main panel (lazy-loaded). Left-side slide-out with 3 tabs: Content, Headlines, Changesets. Ctrl+Shift+E toggle. Active when `showDebugTools && !demoMode`. |
| `SMContentBrowser.jsx` | v1.0.8.35 | Scrollable content list with search, category filters, inline string editing via SMStringEditor. |
| `SMFilterBar.jsx` | v1.0.8.35 | Filter controls: content type (copy/headline/label), page scope, override status. |
| `SMStringEditor.jsx` | v1.0.8.35 | Inline editor: original value, override textarea, save/revert, diff view toggle. |
| `SMDiffView.jsx` | v1.0.8.35 | Character-level diff visualization between original and override strings. |
| `SMHeadlineCurator.jsx` | v1.0.8.37 | Headline array editor: numbered list of 100 headlines per patina, search, "edited only" filter, inline edit with Ctrl+Enter save, amber override indicators, live preview on cart page. |
| `SMChangesetPanel.jsx` | v1.0.8.38 | Changeset list with status badges (Draft/Submitted/Approved/Committed/Rejected). |
| `SMChangesetDetail.jsx` | v1.0.8.38 | Single changeset view: override diff list, review comments, status transition actions, role-aware buttons (Editor vs Approver). |
| **easter-eggs/** | | |
| `PineappleExplosion.jsx` | v0.9.2.0 | Ctrl+Shift+P |
| `ReticulatingSplines.jsx` | v0.9.87.1 | Ctrl+Shift+L. Animated "SimCity" → "WsiCity" letter transformation (5-phase: shake → beam → scatter → rearrange → settle). Subtitle crossfade "Maxis" → "Williams-Sonoma". Delayed typewriter + progress bar. Auto-dismisses 5s after animation. Uses useLayoutEffect for pixel-accurate letter repositioning. Speech synthesis pre-caches voices via `voiceschanged` listener for reliable female voice playback. |
| **gamification/** | | |
| `themes.js` | v1.0.4.0 | Theme registry mapping patina IDs to collectible configs. Exports `getGamificationTheme(patinaId)` and `hasGamification(patinaId)`. seasonal design mode is first consumer. |
| `CollectiblesEngine.jsx` | v1.0.4.0 | Main engine: placement via anchor zones, seeded shuffle, sessionStorage progress, renders items + counter badge + celebration overlay. Patina-agnostic. |
| `CollectibleItem.jsx` | v1.0.4.0 | Individual collectible: 4 decorated egg SVGs, grass tufts, random wiggle, wobble-crack + confetti burst on click. Uses React `useId()` for unique SVG clipPath IDs. |
| `CounterBadge.jsx` | v1.0.4.0 | Fixed bottom-left progress badge with pulse animation on count change. Adapts to dark/light mode. |
| `CelebrationOverlay.jsx` | v1.0.4.0 | Full-screen portal overlay with confetti rain + center card on hunt completion. Auto-dismisses after 4s. |
| **flyout/** | | |
| `Flyout.jsx` | v1.0.8.58 | Orchestrator: picks body + footer. Copy tone now derived from styling mode. Uses `logic.getAlternativesForCurrent(isGroupedMode)` for brand-aware alternative lookup (passes full item object + brandId). Accepts `modalDisplay` prop and passes it to FlyoutContainer + ModalFlyoutContent. Threads isMobilePreview for bottom-sheet rendering. |
| `FlyoutContainer.jsx` | v0.9.99.10 | Shell: header, scroll body, footer. Copy strings updated for empathy pass. Dual rendering: `modalDisplay='flyout'` (default) = slide-in side panel, `modalDisplay='popup'` = centered modal dialog (720px/900px, 90vh, rounded-lg). Shared header/body/footer JSX extracted for both modes. isMobilePreview: forces full-width bottom-sheet layout. |
| `FlyoutFooter.jsx` | v0.9.99.37 | Action buttons: unified CTA copy — "Remove item", "Keep this item", "Update Qty to X for $Y". NLA/Partial use "See Similar In-Stock Items", Backorder uses "See Similar Ready To Ship Items". ctaPriority='reversed' still promotes fastest-exit action. Checkmark mode shows "Update My Order" confirm. |
| `GroupSummaryScreen.jsx` | v0.9.96.2 | All NLA or BO items as a group |
| `ItemDetailScreen.jsx` | v1.0.8.49 | Single item with alternatives. Inline partial reserve uses "Update Qty to X for $Y" format. Removed swapCTAMode/partialReserveInstead props. Copy tone derived from styling mode; empathy pass on all subtitle strings. Backorder date display uses `formatBackorderDate()` from formatting.js. |
| `AlternativesPanel.jsx` | v0.9.99.10 | Carousel/stacked/grid replacements. Full-tile clickable `<button>` cards with 2px brand-colored hover/selected borders. Stacked cards: CTA below info (no truncation). Per-card CTA: "Replace with this item" / "✓ Continue with this item". |
| `ProductCard.jsx` | v1.0.8.49 | Product card (image, price, badge). Backorder date display uses `formatBackorderDate()` from formatting.js. |
| `ConciergePanel.jsx` | v1.0.8.62 | Warm personal-shopper-style inventory resolution panel (Patina mode). Backorder date display uses `formatBackorderDate()` from formatting.js. |
| `ConfirmationToasts.jsx` | v0.9.99.6 | Toast notifications after resolve |
| **layout/** | | |
| `SiteChrome.jsx` | v1.0.8.44 | Full page wrapper. DS + brand from PatinaContext (no longer prop-drilled). Children (UtilityBar, Masthead, PrimaryNav, CategoryNav, ProductCarousel, SiteFooter) each consume context directly. All chrome wrapped in `no-print` containers. |
| `Masthead.jsx` | v1.0.8.44 | Search bar (desktop) / hamburger + search icon (mobile). DS + brand from PatinaContext. Logo abs-centered, account/cart icons with sign-in integration. Full-screen mobile menu. |
| `SignInModal.jsx` | v0.9.99.101 | Multi-screen sign-in component (~480 lines, lazy-loaded). 7 screens: email entry, password, not found, create account, forgot password, code entry, magic link, new password. No success screen — all flows complete via `completeSignIn()` (fires onSignIn + onClose directly). Dual display: centered popup or FlyoutContainer flyout (controlled by `modalDisplay` setting). Simulated auth with delays. Separate `socialLoading` state for Google/Apple buttons (doesn't trigger email CONTINUE spinner). |
| `UtilityBar.jsx` | v1.0.8.44 | Dark top bar: sister brand links. DS + brand from PatinaContext. Hidden on mobile. |
| `PrimaryNav.jsx` | v1.0.8.44 | Lifestyle links. DS from PatinaContext. Hidden on mobile. |
| `CategoryNav.jsx` | v1.0.8.44 | Brand-specific categories. DS + brand from PatinaContext. Hidden on mobile — categories live in Masthead hamburger drawer. |
| `ProductCarousel.jsx` | v1.0.8.44 | Horizontal product card strip + Live Photo hover. DS + brand from PatinaContext (with prop fallback for unmigrated callers). |
| `SignInBanner.jsx` | v1.0.8.52 | Sign-in prompt with onClick handler. When signed in, shows "Welcome back, [Name]!" by default. Two new props: `registryCompletion` (object with `status: 'eligible'|'expired'`) and `completionWindowEnd` (ISO date string). When both are set, the signed-in greeting becomes context-aware: `eligible` → "Welcome back, [Name] — your 15% registry discount is applied and ready to go."; `expired` within 30 days of `completionWindowEnd` → "Welcome back, [Name] — your completion discount window has closed, but your registry items are still here."; after 30 days or no completion context → standard generic greeting. |
| `SiteFooter.jsx` | v1.0.8.44 | 5-column footer. DS + brand from PatinaContext. Mobile: 2-column grid + mobile padding. |
| **onboarding/** | | |
| `OnboardingModal.jsx` | v0.9.96.2 | Multi-step walkthrough modal |
| `CoachMark.jsx` | v0.8.7.0 | Flyout coach mark overlay |
| `CinematicIntro.jsx` | v1.0.8.62 | First-visit cinematic keynote overlay (12 slides, ~60s, localStorage-gated, lazy-loaded). Count-up target updated to 16,000. Settings count: 73. |
| **icons/** | | |
| `WhiteGloveIcon.jsx` | v0.9.93.0 | Lucide-compatible shell for the White Glove delivery icon. Accepts `size`, `style`, `className`. Imports artwork from `whiteGloveArtwork.jsx` — swap that file to change the icon across the entire app. |
| `whiteGloveArtwork.jsx` | v0.9.93.0 | Hot-swappable SVG inner content (256×256 viewBox, `currentColor` fills/strokes). Two delivery workers carrying a sofa. Sharp corners: `strokeLinecap="square"`, `strokeLinejoin="miter"`. Replace this file to change the icon for any brand. |
| **shared/** | | |
| `ErrorBoundary.jsx` | v1.0.8.58 | NEW. React class component error boundary. Catches render errors in child trees and displays context-appropriate fallback UI with retry. Wraps Flyout, SignInModal, CartBuilder in App.jsx. Props: `children`, `fallback`, `onError`. |
| `ExternalLinkModal.jsx` | v0.9.99.68 | Confirmation modal for external link navigation. Warns users before leaving the app. |
| `LoadingSpinner.jsx` | v0.9.99.7 | Lightweight loading indicator for Suspense fallbacks. Two variants: `overlay` (fixed full-screen, semi-transparent white backdrop) and `inline` (centered in parent container). Uses `.spinner` CSS class from index.css. |

#### Hooks

| File | Last Modified | Notes |
|------|:------------:|-------|
| `useFlyoutState.js` | v0.9.96.1 | Flyout state (28 fields, useReducer) |
| `useFlyoutLogic.js` | v0.9.98.3 | Flyout business logic (trigger, navigate, resolve). Single-item NLA/backorder groups skip summary screen and go directly to item detail. |
| `useCart.js` | v0.9.99.0 | Cart state management. Timestamp-prefixed IDs (`cart-{ts36}-{seq}`) for collision-safe restoration from localStorage. |
| `useFocusTrap.js` | v0.9.99.7 | WCAG focus trap hook. Locks Tab/Shift+Tab inside a container ref. Saves/restores previous focus. Used by all 8 modals + flyout. See [ACCESSIBILITY.md](ACCESSIBILITY.md) for full WCAG compliance details. |

#### Contexts

| File | Last Modified | Notes |
|------|:------------:|-------|
| `PatinaContext.jsx` | v1.0.8.44 | NEW. DS + brand context — `useDS()`, `useBrand()`, `usePatinaContext()` hooks. Eliminates prop drilling through intermediate components. |
| `MobileLayoutContext.jsx` | v0.9.99.67 | Mobile/tablet layout awareness — `useMobileLayout()` hook. Replaced ~19 `isMobilePreview` prop drills. |
| `SiteManagementContext.jsx` | v1.0.8.58 | SM Hypervisor context: override store (Map), content registry, changeset CRUD, role simulation, headline override resolution. Active when `showDebugTools && !demoMode`. Provides `useSiteManagement()` hook. |

#### Data

| File | Last Modified | Notes |
|------|:------------:|-------|
| `associateAccounts.js` | v0.9.98.2 | NEW. Associate (employee) account data, tiered discount rates (40%/20%/20%), detection function (`getAssociateAccount`), per-item rate calculator (`getAssociateDiscountRate`). |
| `b2bAccounts.js` | v0.9.96.8 | NEW. B2B account data for business checkout scenarios. |
| `shippingRates.js` | v0.9.96.6 | WSI shipping rate table constants: `STANDARD_PARCEL_TIERS` (8 order-total tiers + 10% fallback), `WHITE_GLOVE_RATES` (4 zones × 2 tiers), `DOORSTEP_RATES` (4 zones × 3 tiers), `DEFAULT_ZONE`, `FREE_DELIVERY_TYPES`, `PARCEL_DELIVERY_TYPES`. ZIP-to-zone mapping: `ZIP_ZONE_MAP` (3-digit prefix → zone, CA-focused), `getZoneForZip(zip)` returns zone for any US ZIP. |
| `deliveryTypes.js` | v0.9.93.0 | 9 delivery group type visual definitions + display order. accentColor fields are legacy fallbacks (overridden by brandColor at render). All badge colors neutralized to gray. freeSwatch has actionLink. perishable type with `isCYODD: true`, Snowflake icon. White Glove uses custom `WhiteGlove` icon (mapped to `WhiteGloveIcon.jsx` via ICON_MAP in renderers). |
| `deliveryRoutes.js` | v0.9.40.0 | NEW. CYODD route schedules (mwf, tts, mt, ws, daily), zip prefix→route mapping, delivery date calculation. Exports: getRouteForZip(), getAvailableDeliveryDates(), formatDeliveryDate(). |
| `scenarios.js` | v1.0.8.49 | 4 preset carts (NLA, Backorder, Partial, Worst Case) with availability fields. BOPIS moved to Cart Builder presets in roomPresets.js. Random Order Difficulty: `generateRandomDifficulty()` + `ORDER_DIFFICULTY_PROBABILITY`. All `backorderDate` values are ISO strings. `isoFromNow(days)` helper generates ISO dates relative to today (used to keep backorder dates fresh in fixtures). |
| `alternatives.js` | v0.9.4.0 | Replacement items keyed by itemNum |
| `brands.js` | v0.9.99.38 | 9 WSI brands (colors, fonts, logos, features). PB/WS have `ctaColor` for Checkout + Place Order buttons separate from `primaryColor`. `getBrand()` resolves `ctaColor` (falls back to primaryColor). |
| `navigation.js` | v0.9.7.0 | Per-brand categories, sister brands, footer |
| `promoCodes.js` | v0.9.99.1 | NEW. Shared demo promo code dictionary (6 codes). Types: percent, flat, freeShipping. Exported as `PROMO_CODES` — used by App.jsx for validation, previously inline in CheckoutPage.jsx. |
| `charities.jsx` | v0.9.29.0 | Brand-specific charity data for donation widget + getCharityLogoSVG() with CHARITY_LOGOS |
| `protectionPlanData.js` | v0.9.86.0 | NEW. Allstate protection plan coverage data by item category. 5 categories: upholstered, hardSurface, lighting, rug, electric. Exports: `getCoverageDetails(itemTypeId)`, `getPlanCategoryLabel(itemTypeId)`. |
| `productImages.js` | v0.9.73.0 | Image key → URL registry (~16,440 entries; 652 Easter/Spring 2026 images added across PB/PBK/MG/PBT/WS/WE) |
| `measurementGuides.js` | v0.9.99.40 | NEW. Measurement guide data for 10 furniture/rug/chandelier categories. Checklist items, dimension parsing hints, and pro tips per category. Used by MeasureGuideFlyout.jsx. |
| `itemTypes.js` | v0.9.68.1 | 40 item type definitions (31 standard + 5 personalized + 4 special) + behavioral flags + personalizationRequired flag + `cyodd: true` on perishableFood. New office subcategory: desk, deskChair, fileCabinet. |
| `personalizationDesigns.js` | v0.9.34.0 | 8 design templates, thread color palettes, brand-aware ordering + extra colors |
| `chatFaq.js` | v0.9.99.51 | NEW. FAQ knowledge base for Design Specialist chat agent. Two layers: CHECKOUT_FAQ (shipping, returns, payment, protection plans, promo codes, gift options, inventory, Key Rewards, donations, B2B/associate, tax) and PATINA_FAQ (what is Patina, modes, brands, control panel, cart builder, scenarios, keyboard shortcuts, easter eggs, accessibility, device preview, personas, tech stack, design system). 50+ entries with priority-weighted keyword matching. Exports: `matchFaq(input)`, `getFallback()`. |
| `copy system.js` | v1.0.8.23 | Copy + tone API for 38+ patinas (~12,917 lines). Three exports: `copy resolver(DS, key)` for user-facing strings (~200 keys/patina, ~360 call sites), `tone resolver(DS)` for structural tone config (fontFamily, casing, warmth, formality — used by modals for font + heading style), `copy batch resolver(DS, keys)` for multi-key fetch. All return `null` for production modes. |
| `emptyCartData.js` | v0.9.7.0 | Products for empty cart carousels + categories |
| `roomPresets.js` | v1.0.8.51 | 42 presets in 4 sections (Quick Builds, Rooms, Unique Rooms, Events). CYODD "Perishable Order" preset (WS-only, 3 perishable foods + 2 non-perishables for mixed delivery groups). BOPIS preset (isFixedCart: hand-curated per-brand items). Quick Builds: Quick Cart, Gift Registry, Furniture Only, Gift Cards, Sale/Holiday Events, CYODD, BOPIS. `HOLIDAY_PATINA_MAP`: holiday ID → patina ID for auto-switch on holiday event presets. **Registry completion preset**: `registrant` field added (`{ email, firstName, lastName }`) — App.jsx reads this and auto-signs-in when the preset loads. `buildPresetCart()` overwrites placeholder backorder dates with real ISO dates 75 days out so the backorder gate is always satisfied in demos. |
| `onboardingSteps.js` | v0.9.78.4 | Walkthrough steps + coach mark hints |
| `addresses.js` | v0.9.87.0 | Seeded random address generator. 100 LAST_NAMES (expanded from 40). Post-generation shuffle, then default address (addr1) stamped with `SESSION_USER` name so Ship To matches the order email. SESSION_PERSONAS now includes `rewardsTier` field ('gold', 'silver', or null). Exports: `generateRandomAddresses(count)`, `SESSION_USER`. |
| `paymentCards.js` | v0.9.99.38 | Centralized saved credit card data — single source of truth for CheckoutPage, PaymentMethodModal, and ConfirmationPage. Exports: `SAVED_CARDS`, `getCard(id)`, `isKeyRewardsCard(id)`, `getEarnRate(tier, cardId)`, `isCbccFreeShippingEligible(cardId, orderTotal)` (checks if a co-branded credit card qualifies for free shipping at the order total threshold), `isFinancingEligible(cardId, orderTotal)` (checks if a card qualifies for 0% APR financing above a minimum), `calculateMonthlyPayment(total, months)` (divides total into equal monthly installments). |
| `stores.js` | v0.9.99.96 | Real WSI brand store locations for BOPIS. 6 brands with physical stores + 3 online-only (empty arrays). Memphis DC Pickup: associate accounts (e.g., marcus@wsi.com) see Memphis Distribution Center as a BOPIS option when `memphisDcPickup` setting is enabled (default: false). Helpers: sortStoresByDistance, filterByRadius, calculateDistance. |
| `pineappleSvg.js` | v0.9.2.0 | Easter egg: pineapple SVG |
| `partyBlowerAudio.js` | v0.9.2.0 | Easter egg: base64 MP3 |
| **products/** | | |
| `index.js` | v0.9.33.1 | Registry: getCatalog(), getRandomProduct(), getProductByCollection(), extractCollectionKeyword() |
| `pottery-barn.js` | v0.9.99.38 | PB catalog (196+ products + gift cards + swatches + 5 desks, 4 chairs, 3 cabinets); 11 image key fixes |
| `williams-sonoma.js` | v0.9.99.38 | WS catalog (291 products + gift cards + swatches); 7 image key fixes |
| `west-elm.js` | v0.9.72.0 | WE catalog (119+ products + gift cards + swatches + 4 desks, 2 chairs, 1 cabinet); 4 image key fixes |
| `pottery-barn-kids.js` | v0.9.99.38 | PBK catalog (81+ products + gift cards + swatches + personalized items); 7 image key fixes |
| `pottery-barn-teen.js` | v0.9.99.38 | PBT catalog (89+ products + gift cards + swatches + personalized items + 3 desks, 2 chairs, 1 cabinet); 2 rug key swaps |
| `mark-and-graham.js` | v0.9.99.38 | MG catalog (55+ products + gift cards + swatches + personalized items); 5 image key fixes |
| `rejuvenation.js` | v0.9.72.0 | RJ catalog (164+ products + gift cards + swatches + 1 desk, 1 chair); 1 image key fix |
| `green-row.js` | v0.9.99.38 | GR catalog (111 products + gift cards + swatches); removed 6 duplicate dinnerwareSet entries |
| `dormify.js` | v0.9.72.0 | DM catalog (+ gift cards + swatches); removed images from 5 physical gift cards |

#### Utilities

| File | Last Modified | Notes |
|------|:------------:|-------|
| `formatting.js` | v1.0.8.49 | Shared formatting and color utilities. Exports: `formatCurrency()`, `formatPrice()`, `getTextColor()`, `brandTint()`, `formatBackorderDate(isoDate)`. `formatBackorderDate()` parses an ISO date string and returns a "Month Year" display string (e.g. `"2026-07-15"` → `"July 2026"`). Single formatting point used by CartItemRow, ItemDetailScreen, ProductCard, and ConciergePanel. |
| `delivery.js` | v1.0.8.63 | Shared delivery date parsing, window consolidation, and grouping. Exports: `generateDeliveryWindow()` (v1.0.8.61, generates formatted delivery date windows for all delivery types), `groupByDelivery()` (v1.0.8.63, groups normalized items by delivery type with sort order, store map, consolidation, and PUNC support). |
| `normalizeItem.js` | v1.0.8.64 | NEW. Shared item normalization base layer. `normalizeItemBase()` detects builder vs scenario item format and maps common fields (name, SKU, image, price, qty, attributes). Page-specific enrichments (demo data, CYODD, warranty, delivery windows) remain in each consuming component. Used by CartPage, CheckoutPage, ConfirmationPage, FurnitureCheckoutPage. |
| `ds.js` | v1.0.8.23 | Design System tokens: createDS(mode) — 41 modes: 2 production (`currentDesign`, `patina`) + 39 design exploration patinas. ~1,645 lines, ~90 unique tokens across 10 categories. Exposes `DS.mode`, `DS.isCurrentDesign`, `DS.isPatina`, `DS.isDesignMode`, `DS.isDesignMode`, `DS.isDesignMode`, `DS.isDark`, plus `DS.is{Patina}` flags for all design exploration patinas. design exploration modes use design mode components in `src/layouts/`. |
| `configSchema.js` | v1.0.8.62 | Config export/import. `exportConfig()` downloads JSON with meta (now includes `shareUrl`), settings, cart, availability layers. `importConfig()` validates and restores from JSON. |
| `eligibility.js` | v0.9.99.13 | Item eligibility helpers (17 attributes incl. limitedTimeOffer, lowStock). White Glove icon reference updated to `WhiteGlove`. PO Box / AK-HI delivery messages softened. Rush shipping: `getNextDayEligibility(items)` returns `{ eligible, blockers[] }` based on `RUSH_INELIGIBLE_TYPES` set (whiteGlove, doorstep, perishable, digital, freeSwatch, bopis, shipToStore, backorder). |
| `pricing.js` | v0.9.96.6 | Price calculation + donation tracking (donationTotal field) + `calculateShipping()` centralized shipping from WSI rate tables (parcel tiers, WG flat rate, doorstep flat rate, item surcharges) + `toClearancePrice()` for $.97 clearance rounding + `formatPhoneInput()` (xxx) xxx-xxxx formatting + `formatCardNumber()` card number spacing (4-4-4-4 / Amex 4-6-5) + `formatExpiry()` MM/YY formatting + `detectCardType()` Visa/MC/Amex/Discover prefix detection |
| `constants.js` | v0.9.96.1 | Shared constants: SF_TAX_RATE, LINK_COLOR, MONTH_ABBR |
| `darkModeCss.js` | v0.9.99.48 | Dark mode CSS injection utilities for Patina styling. |
| `addressVerification.js` | v0.9.99.68 | Address verification simulation (AVS). Generates close-match suggestions and not-found results for demo addresses. Used by AddressVerificationModal. |
| `digitalData.js` | v0.9.99.68 | Simulated Adobe `digitalData` layer for analytics team demos. Generates page-view, cart, and checkout event payloads. Used by AnalyticsPanel. |
| `productSvg.jsx` | v1.0.8.59 | Product image HTML, category SVG placeholders, credit card SVG (3 networks), gift card SVG (physical/eGift), promo ticket SVG, shipping label SVG. All use `_cardSvgCounter` for unique gradient IDs. Inline styles extracted to module constants. |
| `magicLink.js` | v0.9.99.101 | NEW. Magic link client utilities for real email delivery via Cloudflare Worker. Exports: `sendMagicLink(email, brand)`, `validateMagicToken(token)`, `parseMagicLinkParams()`, `clearMagicLinkParams()`, `isRealMagicLinkEmail(email)`. Only @wsgc.com addresses receive real emails; all others get simulated success. |

#### Magic Link Worker

`magic-link-worker/` contains a Cloudflare Worker that sends real magic link emails via the
Resend API. Deployed at `https://patina-magic-link.shiva-harris.workers.dev`. The client-side
utilities in `src/utils/magicLink.js` call this worker when `isRealMagicLinkEmail()` returns
true (currently @wsgc.com addresses). All other email addresses bypass the worker and receive
a simulated success response, keeping the demo flow unblocked.

#### design mode components (design exploration Modes)

Lazy-loaded alternate components in `src/layouts/{patina}/` for experimental design exploration modes. Same
data and props, completely different visual structure. Components delegate rendering via a
loop-based `LAB_PATINA_MAP` lookup:

```jsx
// Pattern used by CartItemRow, DeliveryGroup, OrderSummary, ProductCarousel, etc.
if (DS?.isSlab) { return <Suspense><SlabCartItemRow {...props} /></Suspense> }
```

**19 patina directories**, ~98 design mode components files total. Each patina implements a subset of
these slot types: CartItemRow, DeliveryGroup, OrderSummary, ProductCarousel,
DeliveryDetailCard, plus design mode-specific slots (CheckoutHeader, CheckoutSections,
ConfirmationHeader, FurnitureOverrides, ModalOverrides).

| Directory | Files | Slot types |
|-----------|:-----:|------------|
| `layouts/design mode/` | 9 | Full set: cart, checkout, confirmation, delivery, furniture, modals |
| `layouts/experimental design mode/` | 4 | CartItemRow, DeliveryGroup, OrderSummary, ProductCarousel |
| `layouts/nice-city/` | 5 | CartItemRow, DeliveryGroup, OrderSummary, ProductCarousel, DeliveryDetailCard |
| `layouts/{design mode,design mode,design mode,design mode,design mode,design mode,design mode,design mode,design mode,design mode,editorial design mode,design mode,design mode,design mode,carbon-steel,cast-iron}/` | 5-6 each | CartItemRow, DeliveryGroup, OrderSummary, ProductCarousel, DeliveryDetailCard |

All design mode components last modified at v0.9.99.73. See `docs/features/design exploration/` for experimental
mode documentation and `docs/engineering/ARCHITECTURE.md` for the design mode components architecture.

#### Configuration & Entry Points

| File | Last Modified | Notes |
|------|:------------:|-------|
| `src/styles/index.css` | v1.0.4.0 | Tailwind + custom CSS (flyout animations, print styles). Content transition classes for cart empty↔filled swap. `@media print` rules for confirmation page output — see [Print Styles](#print-styles). `.shimmer` and `.spinner` classes for loading states. `.brand-fade-out` / `.brand-fade-in` for brand switching crossfade. WCAG: `prefers-reduced-motion` animation killswitch, `.skip-link` accessible skip navigation, `:focus-visible` global focus indicator. |
| `vite.config.js` | v0.9.90.0 | Vite config: base path, plugins |
| `index.html` | v0.9.99.68 | Main entry point: Google Fonts, meta tags, version |

#### Tests & Tools

| File | Last Modified | Notes |
|------|:------------:|-------|
| `tests/playwright.config.js` | v0.9.99.73 | Playwright config: desktop (1440x900) + mobile (375x812) projects, auto-starts dev server |
| `tests/e2e/checkout-flow.spec.js` | v0.9.99.73 | Cart → checkout → confirmation e2e flow |
| `tests/e2e/patina-rendering.spec.js` | v0.9.99.73 | design mode design mode components rendering checks |
| `tests/e2e/regression.spec.js` | v0.9.99.73 | Regression tests for fixed bugs |
| `tests/e2e/accessibility.spec.js` | v0.9.99.73 | WCAG accessibility checks |
| `tests/helpers/patina.js` | v0.9.99.73 | Shared test helpers (navigation, state setup via `window.__PATINA` API) |
| `docs/tools/patina-matrix-tests.cjs` | v0.9.99.73 | Automated patina test harness |
| `docs/tools/patina-matrix-screenshots.cjs` | v0.9.99.73 | Patina screenshot generator for visual review |
| `vitest.config.js` | v1.0.8.57 | NEW. Vitest config: resolves `src/` alias, jsdom environment |
| `tests/unit/pricing.test.js` | v1.0.8.57 | Unit tests for pricing.js (calculateTotals, calculateShipping, toClearancePrice, formatPhoneInput, formatCardNumber, detectCardType) |
| `tests/unit/eligibility.test.js` | v1.0.8.57 | Unit tests for eligibility.js (getEligibilityDetails, getNextDayEligibility) |
| `tests/unit/delivery.test.js` | v1.0.8.63 | Unit tests for delivery.js (generateDeliveryWindow, groupByDelivery) |
| `tests/unit/urlParams.test.js` | v1.0.8.57 | Unit tests for urlParams.js (parseUrlParams, buildShareUrl) |

**Persisted (via URL params):** brandId, customBrandColor, currentPage, settings (71), isSignedIn, signedInUser, builderCartItems, scenarioCartItems, activeScenarioId, activePresetId, savedItems, cartLoaded, selectedAddressId, isShippingToRegistrant, selectedPayment, financingChoice, splitPayment, smsOrderNotif/smsHotDeals/smsRewards, whiteGlovePhone, smsPhone, itemAddressMap, itemStoreMap.

**Never persisted (ephemeral):** `guestPayment` (card data), `show*` modal booleans, animation flags, `orderData`, easter egg states, dev tool toggles, flyout internals.

---

## URL Deep Linking

**Utility:** `src/utils/urlParams.js` — pure module, no React dependencies.

Patina's full presentation state is encodable in the URL. Two layers of parameters:

**First-class params** (short, friendly names):

| Param | Maps to | Values |
|-------|---------|--------|
| `brand` | `brandId` | Any brand ID (`pottery-barn`, `west-elm`, etc.) |
| `brandColor` | `customBrandColor` | Hex color (e.g., `FF6B6B`) |
| `mode` | `settings.stylingMode` | `classic`, `patina`, or any design mode string |
| `page` | `currentPage` | `cart`, `checkout`, `confirmation`, `masterCardList` |
| `scenario` | `handleLoadScenario()` | `nla`, `backorder`, `partial`, `worstCase` |
| `preset` | Quick Start preset | Any preset ID from `PRESET_MAP` |
| `demo` | `settings.demoMode` | `1` / `0` |
| `device` | `settings.devicePreview` | `desktop`, `mobile`, `tablet` |
| `signedIn` | `isSignedIn` | `1` / `0` |
| `user` | Sign-in user type | `b2b`, `associate`, `guest` |

**Generic `s.*` params** — any setting from `DEFAULT_SETTINGS`:
`?s.holidayMode=1&s.saleMode=1&s.deliveryGroupStyle=spacing,border`

**URL sync:** A `useEffect` in App.jsx calls `buildUrlParams()` + `history.replaceState()` on every state change. Only non-default values appear; default state shows a clean `/patina/` path. This `replaceState` call updates the URL without creating history entries — it keeps the address bar current as settings change.

**Browser back/forward:** `navigateToPage()` calls `history.pushState({ page }, '', url)` on each user-initiated page transition (cart to checkout, checkout to confirmation, etc.). A `popstate` listener in a separate `useEffect` handles the browser Back/Forward buttons by reading `e.state.page` and routing through `navigateToPage()`. An `isPopstateRef` flag prevents the popstate-triggered `navigateToPage` call from pushing a duplicate history entry. Only the `page` value is stored in history state; all other app state (cart, brand, settings) lives in React state and is unaffected by back/forward. Resets and auto-redirects use `setCurrentPage()` directly (no `pushState`), so they do not pollute the history stack.

**Mount behavior:** `parseUrlParams()` runs once on mount, overriding localStorage. Application order: brand → brandColor → settings → sign-in → preset → scenario → page.

**Dev API:** `window.__PATINA.getShareUrl()` returns the full URL; `copyShareUrl()` copies it to clipboard.

**Config import/export connection:** Exported JSON configs include `meta.shareUrl` with the deep link URL. The "Import Config" button in Debug Tools accepts a JSON file and restores brand, settings, and cart state. `importConfig()` in `configSchema.js` validates structure and merges with defaults.

---

## Print Styles

The `@media print` block in `src/styles/index.css` produces clean, ink-optimized output when
printing confirmation pages. Two mechanisms work together:

### CSS `@media print` rules (index.css)
- **Kill all animations & transitions** — static output for paper
- **Remove design mode** — ink savings
- **Strip large background colors** (`bg-gray-50/100/200` → transparent)
- **Constrain product images** — max 200px to prevent page domination
- **Smart page breaks** — headings avoid `break-after`, item cards avoid `break-inside`
- **Hide overlays** — modals, flyouts, device preview frame, ScreenID debug badges
- **Standard margins** — 0.75in, letter size, exact color reproduction for brand accents

### `no-print` utility class
Add `className="no-print"` to any element that should disappear when printing. Currently applied to:

| Component | Hidden elements |
|-----------|----------------|
| `SiteChrome.jsx` | UtilityBar, Masthead, PrimaryNav, CategoryNav, SiteFooter |
| `ConfirmationPage.jsx` | Progress indicator, Print/Preview Email buttons, Create Account section, Continue Shopping button, "You May Also Like" sidebar |
| `FurnitureConfirmationPage.jsx` | Print/Preview Email buttons, Start Over section + sandbox disclaimer |

### Adding print support to new pages
1. Wrap interactive-only elements in `className="no-print"`
2. SiteChrome already hides all navigation — just focus on page-specific interactive elements
3. Test via browser Print Preview (Cmd+P)

---

## Loading & Skeleton States

Three areas have loading polish as of v0.9.99.5:

### Product Image Shimmer

Product images fade in over a shimmer placeholder. The approach is CSS-only — no React state:
- `getProductImageHtml()` in `src/utils/productSvg.js` renders `<img>` tags with `opacity:0; transition:opacity 0.3s` and inline `onload="this.style.opacity='1'"` / `onerror="this.style.display='none'"` handlers
- Container divs in CartItemRow, ProductCarousel, ProductCard (flyout), and CategoryGrid use the `.shimmer` CSS class as a background
- When the image loads, it fades in over the shimmer. No component migration was needed

### Suspense Fallback Spinners

`LoadingSpinner` component (`src/components/shared/LoadingSpinner.jsx`) with two variants:
- `overlay` — fixed full-screen with semi-transparent white backdrop (CartBuilder, Flyout)
- `inline` — centered within parent container (ConfirmationPage, MasterCardList)

All 15 modal Suspense boundaries keep `fallback={null}` since they load fast.

### Brand Switching Crossfade

When `brandId` changes via Control Panel or dev API, a brief crossfade smooths the swap:
- `switchBrand()` wrapper in App.jsx sets `brandTransition='out'`, waits 150ms, then applies the new brand
- On brandId change, transition flips to `'in'` (250ms fade-in), then `null`
- CSS classes `.brand-fade-out` / `.brand-fade-in` in index.css drive the opacity transitions
- URL-based and config-import brand changes use `setBrandId()` directly (no crossfade on mount)

---

## Design System (DS)

> Full token reference: [DESIGN-SYSTEM.md](../ux/DESIGN-SYSTEM.md). Build plan: [DESIGN-SYSTEM-PLAN.md](../why-patina/DESIGN-SYSTEM-PLAN.md).

### createDS(mode)

`src/utils/ds.js` -- ~1,645 lines, ~90 unique tokens across 10 categories, 41 modes. Returns an object of Tailwind class strings.

**Today** (default): Flat, no rounded corners, no design mode.

![Annotated Today mode layout with labeled UI regions](../screenshots/annotated/annotated-ds-classic-labels.png)
*Today mode: flat styling, sharp edges, no design mode or rounded corners.*

**Patina**: Flat and sharp like Today, but warm — lighter heading weights (`font-medium`), softer dividers (`border-gray-100`), warm summary backgrounds (`bg-gray-50/80`), generous spacing (`space-y-8`, `gap-10`, `p-7`). No rounded corners, no design mode.

![Annotated Patina mode layout with labeled UI regions](../screenshots/annotated/annotated-ds-patina-labels.png)
*Patina mode: warm and polished with generous spacing, lighter heading weights, and soft dividers.*

![Animated walkthrough showing Today and Patina modes side by side](../screenshots/animated/flow-ds-modes.gif)
*Animated walkthrough: Today and Patina mode transitions.*

Accepts `'currentDesign'`, `'patina'`, or any design mode string (e.g., `'design mode'`, `'experimental design mode'`).

### Token Categories

```javascript
// ── Buttons (functions) ──
DS.button.primary() // Primary CTA (Place Order, Continue)
DS.button.flyout() // Flyout footer buttons
DS.button.secondary() // Cancel/back buttons
DS.button.dark() // Dark-themed modal buttons
DS.button.outlined() // Outlined action buttons

// ── Cards ──
DS.card.base // Standard card container
DS.card.summary // Sticky summary sidebar
DS.card.summaryInner // Summary card without sticky
DS.card.section // Checkout section wrapper

// ── Modals ──
DS.modal.overlay // Modal backdrop
DS.modal.container // Modal box

// ── Typography (core) ──
DS.text.heading // Section headings
DS.text.body // Body text

// ── Typography (cart & product — new) ──
DS.text.itemName // Cart item product name
DS.text.itemPrice // Cart item price (bold in CD, light in Patina)
DS.text.salePrice // Sale price color (red in CD, red in Patina)
DS.text.groupHeading // Delivery group heading
DS.text.summaryLabel // Order summary line labels
DS.text.summaryTotal // Order summary total

// ── Typography (semantic — new) ──
DS.text.warning // Warning messages
DS.text.error // Error messages
DS.text.legal // Legal disclaimer copy
DS.text.actionLink // Underlined action links

// ── Spacing (new tokens) ──
DS.spacing.section // Section spacing (space-y-6 in CD → Patina)
DS.spacing.rowPadding // Cart item row padding (py-6 in CD → Patina)
DS.spacing.cardPadding // Card interior padding (p-6 in CD → Patina)
DS.spacing.sectionGap // Gap between sections (mt-8 in CD → Patina)
DS.spacing.itemGap // Space between items in a list

// ── Borders (new) ──
DS.border.section // Section border
DS.border.subtle // Subtle divider (gray-200 in CD → Patina)
DS.border.input // Input field border

// ── Backgrounds (new) ──
DS.bg.page // Page background color
DS.bg.surface // Card surface background
DS.bg.error // Error state background + border
DS.bg.warning // Warning state background + border

// ── Patina-specific ──
DS.patina.divider // Softer border color (border-gray-100 in Patina)
DS.patina.cardHeading // Lighter card heading (font-light in Patina)
DS.patina.headerPadding // Checkout header vertical padding
DS.patina.columnGap // Two-column gap (gap-10 in Patina)
DS.patina.summaryBg // Summary background tint
```

Full token reference with exact values per mode: [DESIGN-SYSTEM.md](../ux/DESIGN-SYSTEM.md).

### When to Use DS Tokens

Components that receive the `DS` prop (checkout, confirmation, flyout, modals) -- use
tokens. Layout components (SiteChrome, cart page) -- use raw Tailwind; they don't
participate in mode switching.

### Brand fontScale

MG sets `fontScale: 1.22` in `brands.js`. Applied via `useEffect` on
`document.documentElement.style.fontSize` in App.jsx. All rem-based classes scale
automatically.

**Do not** manually bump font sizes for fontScale brands -- that causes double-scaling.
Fixed `px` sizes are banned for this reason. See ENGINEERING.md for the full discipline.

### Dark Mode Brand Colors

Near-black brands (PB `#000000`, WE `#212121`) vanish on dark canvas.
`getDarkBrandColor(brandId)` returns adapted colors: `ui` for decorative elements,
`cta` for button backgrounds needing white-text contrast.

Full dark mode implementation guide: [DARK-MODE-AND-LIGHT-MODE.md](DARK-MODE-AND-LIGHT-MODE.md)

### Brand Color System

```javascript
// Each brand defines primaryColor — the single color used for all brand UI.
// getBrand() automatically copies primaryColor → uiColor for convenience.
// If a brand ever needs a separate UI chrome color, it can set uiColor explicitly.

brand.primaryColor // Main brand color (headers, buttons, accents)
brand.uiColor // Auto-resolved: brand.uiColor || brand.primaryColor

// Brand colors for all 9 WSI brands:
// PB: #111827 (near-black, Tailwind gray-900)
// WS: #E81818 (bright red)
// PBK: #7B9EB8 (soft slate blue)
// PBT: #2d4a2d (dark forest green)
// WE: #212121 (dark gray)
// MG: #2C1654 (deep purple)
// RJ: #5C6B73 (slate gray)
// GR: #454545 (medium gray)
// DM: #FF6B6B (bright coral)
```

![Annotated Pottery Barn brand identity showing logo, colors, and typography](../screenshots/annotated/annotated-brand-pb-identity.png)
*Pottery Barn: near-black primary color, serif logo, warm residential tone.*

![Annotated Williams Sonoma brand identity showing logo, colors, and typography](../screenshots/annotated/annotated-brand-ws-identity.png)
*Williams Sonoma: bright red primary color, classic serif logo, culinary focus.*

![Annotated West Elm brand identity showing logo, colors, and typography](../screenshots/annotated/annotated-brand-we-identity.png)
*West Elm: dark gray primary color, modern sans-serif logo, contemporary aesthetic.*

![Patina styling mode showing warm, polished checkout design](../screenshots/ds-patina-checkout.png)

### Dark Mode (v0.9.99.37)

Dark mode is available in Patina and design mode (opt-in toggle) and is always active in experimental design mode and boutique design mode. When enabled, `DS.isDark` is `true` and the entire UI shifts to a dark palette (warm charcoal for Patina, cool near-black for design mode, terminal green for experimental design mode, vaporwave for boutique design mode).

#### Runtime CSS Injection

Dark mode styles are injected as a `<style>` tag inside a `.patina-dark` wrapper div when `DS.isDark` is true. This bypasses Tailwind v4's `@layer` specificity — the `!important` declarations guarantee wins over both Tailwind utilities and inline styles.

#### Two Wrapper Divs

Page content gets `.patina-dark` on the `transitionClass` div. Modals and overlays render as siblings at the App.jsx level (outside `pageContent`), so a **second** `.patina-dark` wrapper was added around all modal/overlay rendering. Both wrappers are necessary for dark mode to cascade into every visible surface.

#### `* { color: inherit }` Wildcard

The dark mode CSS includes this rule to cascade text color. Important implication: **DO NOT** remove Tailwind color classes (like `text-red-600`) from elements in dark mode and rely on parent inheritance — the wildcard fights with that. Instead, keep color classes on elements and let `.patina-dark .text-red-600 { color: #fca5a5 !important }` handle adaptation.

#### DS Tokens

Dark mode tokens on the DS object:

| Token | Purpose |
|-------|---------|
| `DS.isDark` | Boolean — `true` when dark mode is active (Patina dark, design mode dark, experimental design mode, boutique design mode) |
| `DS.dark` | Object — raw dark palette hex values for inline styles (`pageBg`, `surfaceBg`, `elevatedBg`, `border`, `textPrimary`, etc.). `null` when light mode. |
| `DS.darkColors` | Object — flattened dark palette including adapted brand colors (`brandUi`, `brandCta`, `brandCtaText`). `null` when light mode. |

All card, modal, input, text, border, bg, and spacing tokens are dark-aware — they automatically switch to dark surface colors when `DS.isDark` is true. Full reference: [DESIGN-SYSTEM.md](../ux/DESIGN-SYSTEM.md).

#### `getDarkBrandColor(brandId)`

Returns warm complementary brand colors for dark surfaces. Near-black brand colors (PB `#111827`, WE `#212121`) are invisible on a dark canvas, so this function maps them to warm alternatives that maintain brand identity while providing sufficient contrast.

#### `adaptedBrandColor` Pattern

In components, use this pattern for all inline `brandColor` usages:
```javascript
const adaptedBrandColor = isDark ? getDarkBrandColor(brandId) : brandColor;
```

#### `effectiveLinkColor` Pattern

For link colors needing dark contrast:
```javascript
const effectiveLinkColor = isDark ? '#7db8d4' : LINK_COLOR;
```

#### `accent-color` CSS

Native radio and checkbox inputs get `accent-color: #b8a99a` (warm taupe) in dark mode for consistent form control tinting.

#### Dark Palette Reference

| Surface | Hex |
|---------|-----|
| Canvas | `#1a1714` |
| Cards | `#242120` |
| Elevated | `#2e2a27` |
| Borders | `#3a3533` |
| Text (primary) | `#f5f0eb` |
| Text (muted) | `#b8a99a` |

---

## Adding Content

### Adding a New Brand

1. Add brand object to `BRANDS` array in `src/data/brands.js`:
 ```javascript
 { id: 'new-brand', name: 'New Brand', abbr: 'NB',
 primaryColor: '#...', font: "'FontName', sans-serif", ... }
 ```
2. Add a Google Font `<link>` to `index.html` if needed
3. Create product catalog at `src/data/products/new-brand.js`
4. Register the catalog in `src/data/products/index.js`
5. Add category list to `BRAND_CATEGORIES` in `src/data/navigation.js`
6. Add brand logo SVG to `public/images/logos/`

### Adding a New Scenario

Add an entry to `SCENARIOS` in `src/data/scenarios.js`:
```javascript
newScenario: {
 id: 'newScenario',
 label: 'Scenario Name',
 emoji: '🔥',
 description: 'What this scenario demonstrates',
 cart: [
 { name: 'Item Name', itemNum: 'PB-1234567', image: 'sofa',
 price: 999, qty: 1, delivery: 'Mar. 5 - Mar. 10',
 deliveryType: 'Ship to Home', availability: 'nla' },
 // ... more items
 ]
}
```

Availability values: `'available'`, `'nla'`, `'backorder'`, `'partial'`.

**Dynamic carts:** A scenario can use `getCart(brandId)` instead of a static `cart` array to generate brand-specific items at load time (e.g., BOPIS Order builds pickup items from the active brand's catalog).

**Target page:** By default, scenarios navigate to the checkout page. Set `targetPage: 'cart'` to navigate to the cart page instead (used by BOPIS Order).

**Brand gating:** Set `supportedBrands: ['pb', 'ws', ...]` to restrict a scenario to specific brands. The scenario button is hidden when the active brand is not in the list.

### Adding Product Images

1. Place image files in `public/images/products/{brand-id}/`
2. Register in `src/data/productImages.js`:
 ```javascript
 'imageKey': `${BASE}/images/products/pottery-barn/filename.jpg`
 ```
3. Reference by key in scenario items (`image: 'imageKey'`) or alternatives

### Adding a New Setting

1. Add default value to `DEFAULT_SETTINGS` in `src/App.jsx`
2. Add UI control in `src/components/controls/ControlPanel.jsx` (ToggleRow or SwitchRow)
3. Thread the setting value via props to the component(s) that need it
4. Add to `CONFIG_META` array in ControlPanel.jsx for export support

---

## Version Management

Version must match in 4 locations:

| File | Format | Location |
|------|--------|----------|
| `src/App.jsx` | `// Version: vX.X.X.X` | Line 1 comment |
| `index.html` | `<meta name="patina-version" content="vX.X.X.X" />` | Head meta tag |
| `package.json` | `"version": "X.X.X.X"` | Version field |
| `src/components/controls/ControlPanel.jsx` | Hardcoded string | Display in sidebar header |

**Scheme:** `v0.MAJOR.MINOR.PATCH`
- MAJOR = phase milestone
- MINOR = feature within phase
- PATCH = bug fix

After every version bump, append an entry to `CHANGELOG.md` describing what changed and why.

---

## Testing

### Playwright Test Suite

End-to-end tests live in `tests/` with config at `tests/playwright.config.js`.

```bash
npx playwright test # Run all tests (desktop + mobile)
npx playwright test --project=desktop # Desktop viewport only (1440x900)
npx playwright test --project=mobile # Mobile viewport only (375x812)
npx playwright test tests/e2e/checkout-flow.spec.js # Single spec
```

The config auto-starts the dev server (`npm run dev`) if not already running.

| Spec | Coverage |
|------|----------|
| `tests/e2e/checkout-flow.spec.js` | Cart to checkout to confirmation flow |
| `tests/e2e/patina-rendering.spec.js` | design mode design mode components rendering across modes |
| `tests/e2e/regression.spec.js` | Regression tests for fixed bugs |
| `tests/e2e/accessibility.spec.js` | WCAG accessibility checks |
| `tests/helpers/patina.js` | Shared test helpers (navigation, state setup) |

### Vitest Unit Tests

Unit tests for pure utility functions live in `tests/unit/` with config at `vitest.config.js`.

```bash
npm run test:unit # Run all 95 unit tests
```

| Spec | Coverage |
|------|----------|
| `tests/unit/pricing.test.js` | calculateTotals, calculateShipping, toClearancePrice, formatPhoneInput, formatCardNumber, detectCardType |
| `tests/unit/eligibility.test.js` | getEligibilityDetails, getNextDayEligibility |
| `tests/unit/delivery.test.js` | generateDeliveryWindow, groupByDelivery |
| `tests/unit/urlParams.test.js` | parseUrlParams, buildShareUrl |

95 tests across 4 files. Covers all exported functions in `src/utils/` that have deterministic
input/output behavior. Added in v1.0.8.57 as part of the Code Quality Plan.

### Patina Matrix Test Harness

Two Playwright-based scripts in `docs/tools/` for systematic patina validation:

| Script | Purpose |
|--------|---------|
| `docs/tools/patina-matrix-tests.cjs` | Automated test harness: runs each design mode through rendering checks |
| `docs/tools/patina-matrix-screenshots.cjs` | Screenshot generator: captures each patina at key states for visual review |

---

## Deployment & Operations

### GitHub Actions Pipeline

Pushing to `main` triggers `.github/workflows/deploy.yml`:

1. Checkout code
2. Setup Node 20 with npm cache
3. `npm ci` (clean install)
4. `npm run build` → `./dist/`
5. Upload `dist/` as artifact
6. Deploy artifact to GitHub Pages

**Live URL:** https://shiva-harris.github.io/patina/

### Base Path

The Vite base path is `/patina/` (matching the GitHub Pages repo name). All asset references use `import.meta.env.BASE_URL` to resolve correctly in both local dev and production.

### Verifying a Deployment

1. Push to `main`
2. Check Actions tab on GitHub for build status (~2 minutes)
3. Visit the live URL and verify the version number in the control panel header

### Local Production Preview

```bash
npm run build && npm run preview
```

Opens a local server serving the production build — useful for catching base-path issues before deploying.

---

## Coding Conventions

> For engineering practices, quality standards, and discipline expectations beyond coding style, see [ENGINEERING.md](ENGINEERING.md).

### Apostrophe Rule
Always use double quotes for JSX strings containing apostrophes:
```jsx
// Wrong
<p>{"It\'s available"}</p>

// Correct
<p>{"It's available"}</p>
```

### Comments
Write comments that explain *why*, not *what*. The code shows what; comments should add context.

### DS Tokens vs Raw Tailwind
- Components receiving the `DS` prop → use DS tokens (`DS.button.primary()`, `DS.card.base`)
- Layout components (SiteChrome, CartPage) → use raw Tailwind classes

### Brand Colors
Always use `getBrand(id)` to resolve colors — it handles the `uiColor` fallback automatically. Never hardcode brand hex values in components.

### File Integrity
After every edit, verify:
- JSX files have matching brace/paren counts
- No unclosed template literals
- HTML files start with `<!doctype` and end with `</html>`
