# UI Component Inventory

> Quick-reference catalog of every UI component in Patina — what it does, which
> capabilities it has, and how it behaves. **75 components** across 14 directories.
>
> Created: 2026-03-10 | Last updated: 2026-04-05 | v1.0.8.66

---

## 1. Master Directory

Every component at a glance. **Brand** = adapts to brand colors/fonts. **DS** = uses Design
System tokens. **Mobile** = supports `useMobileLayout()` context or responsive breakpoints.

#### Cart Builder — `src/components/cart-builder/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **CartBuilder** | Full-screen modal: preset + custom cart building (dev tool) | ● | — | — |
| **CartPreview** | Right sidebar: accumulated items + running totals + "Load Cart" button | — | — | — |
| **AttributePanel** | Toggleable attribute form (pricing, delivery, personalization, eligibility) | — | — | — |
| **ItemTypePicker** | 3-column grid of item type tiles filtered by brand categories | ● | — | — |

![Cart Builder overlay with Quick Start and Custom Cart options](../screenshots/cart-builder-choice.png)

#### Cart Page — `src/components/cart-page/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **CartPage** | Main shopping cart: delivery-grouped items + sticky sidebar (or empty cart with carousels) | ● | ● | ● |
| **CartItemRow** | Individual cart item row — 20+ visual variants (the most complex component) | ● | ● | ● |
| **RegistryCompletionBanner** | Patina-only registry completion banner: eligible/expired states, per-item NLA/backorder/excluded rows, occasion-aware label, window end date | ● | ● | — |
| **CartOrderSummary** | Sticky sidebar: totals, Key Rewards promo, donation widget, checkout buttons | ● | ● | — |
| **CategoryGrid** | "Shop by Category" tile grid for empty cart (2-col mobile, 4-col desktop) | ● | — | ● |
| **DeliveryGroup** | Header wrapper grouping items by delivery type (accent bar + icon + label) | ● | ● | — |
| **StorePickerFlyout** | Right-sliding BOPIS store selector with ZIP search + distance filter | ● | — | ● |
| **PuncPickerFlyout** | PBT-exclusive 3-step campus pickup flyout (college search → store → date) | ● | ● | — |
| **ShareCartModal** | Two-tab modal (Copy Link / Email) for sharing cart via URL or simulated email | ● | ● | — |
| **AllstateModal** | Two-panel Allstate Protection Plan modal: category-aware hero + coverage details | ● | ● | — |
| **ProtectionPlanModal** | Allstate "What's Covered" popup: category-specific coverage, stock photos, brand CTAs | ● | ● | — |
| **MeasureGuideFlyout** | Product-specific measurement guide flyout with interactive checklist (Patina only) | ● | — | ● |

![Shopping cart page showing delivery-grouped items and order summary sidebar](../screenshots/cart-filled-pottery-barn.png)

#### Flyout System — `src/components/flyout/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **Flyout** | Orchestrator: picks which screen to show based on flyout state | ● | — | ● |
| **FlyoutContainer** | Shell: backdrop + sliding panel + branded header + scrollable body + sticky footer | ● | ● | ● |
| **FlyoutFooter** | Action buttons: changes per state (NLA/Partial/Backorder, grouped/ungrouped) | ● | ● | — |
| **GroupSummaryScreen** | Intro text + vertical list of compact ProductCards for a group (NLA or BO) | — | — | — |
| **ItemDetailScreen** | Per-item view: status badge + context subtitle + alternatives panel below | ● | — | — |
| **AlternativesPanel** | Replacement items in 3 layouts: carousel (272px cards), stacked, or grid | ● | — | — |
| **ProductCard** | Item card with image, status badge, name, price, qty (status-colored, not brand-colored) | — | — | — |
| **ConfirmationToasts** | Green success toasts with checkmark + dismiss button | — | — | — |

![NLA flyout showing group summary of unavailable items with resolution options](../screenshots/flyout-nla-group.png)

#### Checkout — `src/components/checkout/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **CheckoutPage** | Main checkout: address, payment, promo, delivery groups, Place Order sidebar | ● | ● | ● |
| **AddressBookModal** | 100-address modal with search, A-Z nav, rows/tiles layout, registrant pinning | — | ● | — |
| **PaymentMethodModal** | Card selection modal: 3 saved cards with SVG art + PayPal/Apple Pay/Affirm | ● | ● | — |
| **GiftOptionsModal** | Per-item gift toggles, wrap pricing, message textarea, email notification | ● | ● | — |
| **LegalModal** | Terms & Conditions or Privacy Policy: scrollable legal text with brand accent | ● | ● | — |
| **ConfirmationPopover** | Small white bubble with CSS arrow: "Stay in Checkout?" / "Go to Home Page" | — | — | — |
| **SMSSettingsPanel** | Right-sliding flyout: 3 SMS notification toggles (Order/Deals/Rewards) | ● | ● | ● |
| **MultiShipPanel** | Right-sliding flyout: per-item address dropdown + shipping summary | ● | ● | ● |
| **PersonalizationModal** | 3-step wizard: design grid → text + color editor → summary preview | ● | — | — |
| **GiftCardModal** | Gift card detail editor: physical (2 message lines) or eGift (email + calendar) | ● | — | — |
| **ConfirmationPage** | Order confirmation: progress bar, order details, create account (guest), recommendations | ● | — | ● |
| **EmailPreviewModal** | Confirmation email mockup: email client chrome + brand-styled order summary | ● | — | — |
| **InlineAddressForm** | Guest checkout address entry with inline/autocomplete modes, Bing Maps simulation, select-all on focus, "Use a different address" clear link | ● | — | — |
| **InlinePaymentForm** | Guest checkout payment entry with card type auto-detection, tappable billing address toggle, "Change Payment" link (Apple Pay / PayPal / Affirm), select-all on focus, "Use a different card" clear link | ● | — | — |
| **DeliveryDatePicker** | Inline CYODD calendar picker for perishable items, route-aware date availability | ● | — | — |
| **CheckoutSignInGate** | Auth gate for checkout: email entry, password, guest checkout, forgot password (7 screens) | ● | — | — |
| **ChatWidget** | Simulated Design Specialist chat: FAB + slide-up panel, 50+ topic FAQ via chatFaq.js | ● | — | — |
| **KeyRewardsEnrollment** | Key Rewards phone enrollment strip in payment section: opt-in, enrolled, or hidden for CBCC | ● | ● | — |
| **AddressVerificationModal** | AVS modal: original vs suggested address comparison with radio selection | ● | ● | — |

![Checkout page with shipping address, payment method, and order review](../screenshots/checkout-full-pottery-barn.png)

#### Furniture Checkout — `src/furniture/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **FurnitureCheckoutPage** | Confidence-first checkout: WG delivery cards, inline protection plans, order review (inline, auto-routed from App.jsx) | ● | — | — |
| **FurnitureConfirmationPage** | Order confirmation for furniture checkout with print support | ● | — | — |
| **DeliveryDetailCard** | Rich White Glove delivery card: visual window bar, checklist, scheduling, radio selector | ● | — | — |
| **ProtectionPlanCard** | Inline Allstate protection plan toggle card with coverage summary | ● | — | — |
| **OrderReviewSection** | "Review Your Order" summary with per-item delivery + protection status | ● | — | — |
| **SupportBanner** | Support contact bar with phone number and Design Specialist chat link | — | — | — |

![Cart page with furniture items ready for checkout](../screenshots/furniture-cart.png)

![Furniture checkout page showing delivery detail cards and protection plans](../screenshots/furniture-checkout-top.png)

#### Layout — `src/components/layout/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **SiteChrome** | Top-level wrapper: assembles UtilityBar → Masthead → navs → content → footer | ● | — | ● |
| **Masthead** | Header bar: search + brand logo + account/cart icons (hamburger menu on mobile) | ● | — | ● |
| **UtilityBar** | Dark top bar: sister brand links + promo text (hidden on mobile) | ● | — | — |
| **PrimaryNav** | Lifestyle navigation row: Inspiration, Sale, New Arrivals (hidden on mobile) | — | — | — |
| **CategoryNav** | Brand-specific product category bar, horizontal scrollable (hidden on mobile) | ● | — | — |
| **ProductCarousel** | Horizontal card strip with scroll arrows: bestseller badges, sale prices, favorites | — | — | ● |
| **SignInBanner** | Tan banner: sign-in prompt or signed-in greeting. Two new props (`registryCompletion`, `completionWindowEnd`) make the signed-in greeting context-aware for completion shoppers | — | — | — |
| **SiteFooter** | 5-column footer: links, email signup, social icons, legal bar (responsive grid) | ● | — | ● |
| **SignInModal** | Multi-screen sign-in flow: email, password, forgot, magic link, create account (8 screens) | ● | — | — |

#### Controls — `src/components/controls/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **ControlPanel** | Floating sidebar (432px card or bottom sheet): brand selector, settings, scenario loader | ● | — | ● |

#### Dev Tools — `src/components/dev/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **MasterCardList** | Dev page: every CartItemRow variation (40+ combos per brand, up to 300 cards) | ● | ● | ● |
| **ScreenID** | Amber debug badge (monospace, 10px) showing screen ID string | — | — | — |
| **AnalyticsPanel** | Slide-out dev panel showing simulated digitalData analytics object (Ctrl+Shift+A) | — | — | — |
| **SplitScreenContainer** | Side-by-side A/B comparison via dual iframes for split-screen testing | — | — | — |

#### Easter Eggs — `src/components/easter-eggs/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **PineappleExplosion** | Ctrl+Shift+P: pineapple shrinks → shakes → explodes into 108 rainbow particles | — | — | ● |
| **ReticulatingSplines** | Ctrl+Shift+L: retro CRT terminal with SimCity→WsiCity animation + speech | — | — | ● |
| **SkinEasterEgg** | Patina-specific easter egg animations | — | — | — |

#### Gamification — `src/components/gamification/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **CollectiblesEngine** | Orchestrator: scatters themed collectibles across checkout pages using anchor zones, tracks progress in sessionStorage, renders counter badge and celebration overlay | — | ● | ● |
| **CollectibleItem** | Individual hidden collectible with themed SVG (4 decoration patterns), grass tufts overlay, random wiggle hint, wobble-crack + confetti burst on click | — | ● | ● |
| **CounterBadge** | Fixed bottom-left pill badge showing progress (e.g., "3/8 Found"), pulses on count change, adapts to dark/light mode | — | ● | ● |
| **CelebrationOverlay** | Full-screen overlay with confetti rain + center congratulations card when all items found | — | ● | ● |

#### Icons — `src/components/icons/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **WhiteGloveIcon** | Lucide-compatible SVG shell (size/style/className) | — | — | — |
| **whiteGloveArtwork** | Hot-swappable SVG paths for White Glove icon | — | — | — |

#### Onboarding — `src/components/onboarding/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **OnboardingModal** | Multi-step walkthrough: classic (white card) or sticky (yellow post-it) style | ● | — | ● |
| **CoachMark** | Contextual hint overlay inside flyout (blue accent bar + dismiss) | — | — | ● |
| **CinematicIntro** | First-visit cinematic keynote overlay (12 slides, localStorage-gated, lazy-loaded) | — | — | — |

#### Shared — `src/components/shared/`

| Component | What It Is | Brand | DS | Mobile |
|-----------|-----------|:-----:|:--:|:------:|
| **ErrorBoundary** | React error boundary: catches render errors in child trees, displays fallback UI with retry action | — | — | — |
| **LoadingSpinner** | Lightweight loading indicator for Suspense fallbacks (overlay or inline variants) | — | — | — |
| **ExternalLinkModal** | Confirmation modal for outbound links (e.g., Key Rewards Visa application) with cancel/continue | — | — | — |

---

## 2. Capability Cross-Reference

### Brand-Aware Components

How each component adapts to the active brand. **Color** = uses `brand.uiColor` for UI elements.
**Font** = applies brand font stack. **Logo** = displays brand logo/wordmark. **Filtering** = shows
brand-specific content.

| Component | Color | Font | Logo | Filtering | How |
|-----------|:-----:|:----:|:----:|:---------:|-----|
| CartBuilder | ● | — | Badge | Presets | All buttons/borders/tiles use `uiColor`; presets filtered by `brands` array |
| ItemTypePicker | — | — | — | Categories | Only shows categories the brand carries; checks product availability |
| CartPage | ● | ● | — | Categories | Brand color on buttons/accents; brand-specific categories in empty cart |
| CartItemRow | ● | ● | — | — | Accent bars, action links (PB lilac override), protection plan copy, charity logos |
| CartOrderSummary | ● | — | — | — | CTA button, credit card SVG, Key Rewards promo, donation icon |
| CategoryGrid | — | — | — | Categories | Pulls from `BRAND_CATEGORIES[brand.id]` |
| DeliveryGroup | ● | — | — | — | Left border accent + icon color |
| StorePickerFlyout | ● | — | — | Stores | Brand-specific stores via `getStoresForBrand()` |
| Flyout | ● | — | — | — | Passes `brandColor` to all children |
| FlyoutContainer | ● | — | — | — | Header bg = brandColor; text auto-calculated from luminance |
| FlyoutFooter | ● | — | — | — | Primary button bg = brandColor |
| ItemDetailScreen | ● | — | — | — | Passes brandColor to AlternativesPanel |
| AlternativesPanel | ● | — | — | — | "Choose this" button uses brandColor |
| CheckoutPage | ● | ● | ● | — | Place Order button, brand-tinted banners, header logo |
| PaymentMethodModal | ● | — | — | — | Visa card art colored with brand primary |
| GiftOptionsModal | ● | — | — | — | Checkbox color = `brand.uiColor` |
| LegalModal | ● | — | — | — | Top accent bar + close button |
| SMSSettingsPanel | ● | — | — | — | Header bg, toggle on-color, save button |
| MultiShipPanel | ● | — | — | — | Header bg, apply button |
| PersonalizationModal | ● | ● | — | — | Step indicator, buttons, design previews in brand font |
| GiftCardModal | ● | — | — | — | Card art SVG, calendar selected-date bg |
| ConfirmationPage | ● | ● | — | — | Progress circles, password validation, brand font on page |
| SiteChrome | ● | — | — | — | Passes brand to all children |
| Masthead | ● | — | ● | — | Brand logo SVG + logoFont; account dropdown uses uiColor |
| UtilityBar | ● | — | — | — | Background color = `brand.uiColor` |
| CategoryNav | — | — | — | Categories | Per-brand category list |
| SiteFooter | ● | — | — | Columns | "Sign Up" button; footer columns from `getFooterColumns()` |
| ControlPanel | ● | — | — | — | All UI: accordion headers, toggles, FAB, borders |
| MasterCardList | — | — | — | Catalog | Products from `getCatalog(brandId)` |
| OnboardingModal | ● | — | — | — | Progress bar, step dot, next button |
| FurnitureCheckoutPage | ● | ● | — | — | Progress bar, CTA buttons, delivery group accents, dark mode |
| DeliveryDetailCard | ● | — | — | — | Window bar accent, checklist checkmarks, radio tint |
| ProtectionPlanCard | ● | — | — | — | Selected state tint, toggle button color |
| OrderReviewSection | ● | — | — | — | Status indicators, delivery icons |

### DS Token Adopters

Components that use Design System tokens from `createDS(mode)`. The `DS?.isTrendy` check
controls mode-specific rendering. Production modes (Today, Patina) use flat, sharp-edge styling.

| Component | Tokens Used |
|-----------|-------------|
| CartPage | `DS.card.base`, `DS.text.heading`, `DS?.isCurrentDesign`, `DS?.patina?.divider` |
| CartItemRow | `DS.card.base`, `DS?.isCurrentDesign`, `DS?.button?.primary?.()`, `DS?.patina?.divider` |
| CartOrderSummary | `DS?.card?.summaryInner`, `DS?.patina?.summarySpacing`, `DS?.isCurrentDesign`, `DS?.patina?.divider` |
| DeliveryGroup | `DS?.isCurrentDesign`, `DS?.text?.heading`, `DS?.patina?.divider` |
| FlyoutContainer | `DS.modal.flyoutHeader`, `DS.modal.flyoutContainer` |
| FlyoutFooter | `DS.button.flyout()`, `DS.button.secondary()` |
| CheckoutPage | `DS.modal.overlay`, `DS.card.base`, `DS.button.primary()`, `DS.button.dark()`, `DS.text.*`, `DS.input.base` |
| AddressBookModal | `DS.modal.*`, `DS.text.*`, `DS.button.outlined()`, `DS.button.dark()`, `DS.input.base` |
| PaymentMethodModal | `DS.modal.*`, `DS.text.*`, `DS.button.outlined()`, `DS.button.dark()` |
| GiftOptionsModal | `DS.modal.*`, `DS.text.*`, `DS.input.base`, `DS.input.small`, `DS.button.secondary()`, `DS.button.dark()` |
| LegalModal | `DS.modal.*`, `DS.patina.divider` |
| SMSSettingsPanel | `DS.modal.flyoutContainer`, `DS.patina.divider`, `DS.button.primary()` |
| MultiShipPanel | `DS.modal.flyoutContainer`, `DS.patina.divider`, `DS.button.primary()` |
| StorePickerFlyout | `DS?.modal?.flyoutContainer`, `DS?.button?.primary?.()` |
| PersonalizationModal | `DS.modal.*` (overlay, container, header only) |
| GiftCardModal | `DS.modal.*` (overlay, container, header only) |
| OnboardingModal | `DS?.modal?.container` (rounded check), `DS?.button?.primary` (rounded check) |
| MasterCardList | Passed through to CartItemRow |

### Mobile-Ready Components

Components with `isMobilePreview` support and/or responsive CSS breakpoints.

| Component | isMobilePreview | Breakpoint | Mobile Behavior |
|-----------|:---------------:|:----------:|-----------------|
| CartPage | ● | 375px | Single-column, compact fonts, hidden desktop chrome |
| CartItemRow | ● | 375px | Compact image (120px), single-line price, collapsed details |
| CategoryGrid | ● | md (768px) | 2-column grid (vs 4 on desktop) |
| StorePickerFlyout | ● | md (768px) | Full-width 100vw (vs 420px panel on desktop) |
| Flyout | ● | md (768px) | Bottom-sheet (vs side-panel on desktop) |
| FlyoutContainer | ● | md (768px) | Bottom-sheet 100vw × 95vh (vs side panel at desktopWidth vw) |
| CheckoutPage | ● | md (768px) | Single-column, stacked sections |
| SMSSettingsPanel | ● | md (768px) | Full-width bottom-sheet (vs 28vw side panel) |
| MultiShipPanel | ● | md (768px) | Full-width bottom-sheet (vs 28vw side panel) |
| ConfirmationPage | ● | md (768px) | Stacked single-column; success header stacks vertically |
| SiteChrome | ● | — | Delegates to children |
| Masthead | ● | md (768px) | Hamburger menu + search icon (vs full search bar + icons) |
| ProductCarousel | — | md (768px) | No scroll arrows, touch scroll, smaller cards |
| SiteFooter | — | md / lg | 5-col → 3-col → 2-col → 1-col |
| ControlPanel | — | md (768px) | Full-width bottom sheet with swipe-to-dismiss (vs 432px card) |
| MasterCardList | ● | md (768px) | Responsive grid |
| PineappleExplosion | — | — | Viewport-centered (works at any size) |
| ReticulatingSplines | — | — | 686px max, 92vw on mobile |
| OnboardingModal | — | — | max-w-xl with mx-4 margin |
| CoachMark | — | — | max-w-sm with mx-4 margin |

### Component Types

| Type | Components |
|------|-----------|
| **Pages** | CartPage, CheckoutPage, ConfirmationPage, MasterCardList, FurnitureCheckoutPage, FurnitureConfirmationPage |
| **Full-screen modals** | CartBuilder, AddressBookModal, PaymentMethodModal, GiftOptionsModal, LegalModal, PersonalizationModal, GiftCardModal, OnboardingModal, ShareCartModal, AllstateModal, EmailPreviewModal, SignInModal, CheckoutSignInGate, AddressVerificationModal, ExternalLinkModal |
| **Side-panel flyouts** | Flyout + FlyoutContainer (NLA/XBO), StorePickerFlyout, PuncPickerFlyout, SMSSettingsPanel, MultiShipPanel, MeasureGuideFlyout |
| **Inline panels/rows** | CartItemRow, CartOrderSummary, DeliveryGroup, CartPreview, AttributePanel, AlternativesPanel, DeliveryDetailCard, ProtectionPlanCard, OrderReviewSection, SupportBanner |
| **Navigation** | SiteChrome, Masthead, UtilityBar, PrimaryNav, CategoryNav, SiteFooter, SignInBanner |
| **Cards/widgets** | ProductCard, CategoryGrid, ProductCarousel, ItemTypePicker, ConfirmationToasts, ChatWidget |
| **Overlays** | ControlPanel, ConfirmationPopover, CoachMark, PineappleExplosion, ReticulatingSplines |
| **Utility** | Flyout (orchestrator), FlyoutFooter, GroupSummaryScreen, ItemDetailScreen, ScreenID, AnalyticsPanel, SplitScreenContainer |

### Dark Mode — Cross-Cutting Concern

Dark mode is a Patina-only feature toggled via the "Dark Mode" switch in the Control Panel
(only visible when Styling Mode = Patina). When active, components swap to a warm dark palette
(stone-900/stone-800 backgrounds, warm white text, adapted brand colors for contrast). Dark
mode does not apply in Today modes.

| Component | Dark Mode Scope |
|-----------|----------------|
| CartPage | Dark page canvas (stone-900 bg) |
| CartItemRow | Dark card backgrounds, warm borders, adapted text/link colors |
| CartOrderSummary | Dark card surface, savings line red/salmon adaptation |
| DeliveryGroup | Dark group containers, adapted accent borders |
| CheckoutPage | Dark sections, split payment dark-aware, savings/discounts salmon |
| ConfirmationPage | Dark hero, progress stepper, Create Account form, brandColor → adaptedBrandColor |
| AddressBookModal | Dark container, scroll-fade gradient adapted, effectiveLinkColor |
| FlyoutFooter | Disabled button dark contrast colors |
| SiteChrome | Full dark site chrome (UtilityBar, Masthead, PrimaryNav, CategoryNav, SignInBanner) |
| ControlPanel | "Dark Mode" toggle (Patina only), control surfaces remain light |
| FurnitureCheckoutPage | Dark mode wrapper + checkout canvas, adapted delivery cards and order review |
| DeliveryDetailCard | Dark card surface, warm delivery window bar, adapted checklist |
| ProtectionPlanCard | Dark card surface, adapted toggle and coverage text |
| OrderReviewSection | Dark review cards, adapted item details and status indicators |
| SupportBanner | Dark banner with adapted text and link colors |

![Furniture checkout in dark mode showing warm palette](../screenshots/furniture-checkout-dark.png)

![Dark mode delivery detail card with adapted colors](../screenshots/furniture-delivery-dark.png)

![Dark mode order review section](../screenshots/furniture-order-review-dark.png)

---

## 3. Per-Component Quick Cards

Compact reference for each component. See source code for full prop lists.

#### Cart Builder

**CartBuilder.jsx** — `src/components/cart-builder/CartBuilder.jsx`
- Full-screen modal (z-400) with 3 modes: choice screen → room mode or custom mode
- Choice screen (max-w-lg) has two hover-animated option buttons
- Room mode: preset grid (4 sections, multi-select) + CartPreview sidebar
- Custom mode: optional preset seed → ItemTypePicker → AttributePanel + CartPreview
- Brand: all interactive elements use `brand.uiColor`; presets filtered by brand
- Holiday presets: dynamic label + emoji via `getNextHoliday()`
- Desktop-only dev tool — no mobile optimization

**CartPreview.jsx** — `src/components/cart-builder/CartPreview.jsx`
- Right panel (w-96, bg-gray-50): item cards + running totals + "Load Shopping Cart" button
- Empty state: Package icon + "No items yet"
- Item cards: thumbnail, name, price (sale = red + strikethrough), qty, attribute badges
- Trash icon appears on hover (red)

**AttributePanel.jsx** — `src/components/cart-builder/AttributePanel.jsx`
- Vertically stacked form: checkbox-style toggle buttons with icons, grouped into sections
- Active (blue-50), inactive (white), disabled (gray-50 + "Conflicts with active selection")
- Clearance auto-enables Final Sale; exclusivity groups disable conflicting attributes
- Optional value editors: select dropdowns or text inputs (uppercase for monograms)

**ItemTypePicker.jsx** — `src/components/cart-builder/ItemTypePicker.jsx`
- 3-column grid of item type tiles, grouped by category
- Selected (bg-gray-900, ring-2), available (white, hover darkens border), unavailable (gray-50, "No products")
- Categories filtered by brand; product availability checked per brand

#### Cart Page

**CartPage.jsx** — `src/components/cart-page/CartPage.jsx` (~6,950 lines)

![Annotated CartPage zones diagram](../screenshots/annotated/annotated-cartpage-zones.png)
*Annotated anatomy diagram showing delivery group zones and order summary sidebar regions.*

- Two-column desktop (items + sticky sidebar), single-column mobile
- Empty cart: hero message + 3 carousels (Recently Viewed, Shop by Category, Recommendations)
- Filled cart: items grouped by delivery type + promotional banners (Sale/Holiday Mode)
- Holiday Countdown Banner: live countdown timer with holiday-aware colors (11 palettes), CTA button, urgency pulse. Toggleable between Countdown (new) and Classic (original static) styles
- Animated empty↔filled transitions: 4-phase state machine (emptying → empty-entering / filling → filled-entering) with content-fade-out/in CSS classes
- Normalizes two item shapes (scenario vs builder) via `normalizeItem()`
- Dark mode: full dark canvas (stone-900 bg) when Patina dark mode is active

**CartItemRow.jsx** — `src/components/cart-page/CartItemRow.jsx` (~1,510 lines)

![Annotated CartItemRow anatomy diagram](../screenshots/annotated/annotated-cartitemrow-anatomy.png)
*Annotated anatomy diagram showing numbered callouts for image, name, quantity, price, and action zones within a cart item row.*

- Most complex component — 20+ visual axes depending on item type, delivery, brand, settings
- 3-column flex: image (250px) | details (flex-1) | price (80px min)
- **5-zone layout** (Atelier patinas): product info → actions → gift → delivery → utility
  - Zone 5 (utility) consolidates Measure Guide + Protection Plan below the delivery bar
  - Measure Guide first ("check if it fits"), Protection Plan second ("then consider protection")
  - Gift checkbox has generous breathing room (1.25rem top margin + 1rem top padding + border separator)
- Price column: line total in `text-xl font-bold` (dominant), unit price in `text-sm` with "each" suffix when qty > 1
- Item types: regular, eGift card, physical gift card, swatch, donation, personalized, BOPIS, Ship-to-Store, perishable (CYODD)
- Key features: qty stepper, Allstate protection plan (Today: single-line / Patina: two-line branded), gift checkbox, inline ZIP editor, social proof, confirm delete
- Sale state: strikethrough + red "Limited-Time Offer" badge
- Today vs Patina split rendering in delivery bars and protection plan
- PB lilac override for action links via `linkColor` prop
- Shows inline promo awareness on eligible items when Promo Viz is enabled: displays the best available promo code before application, confirms savings after. Excludes clearance, final sale, personalized, gift cards, donations, and swatches.
- Dark mode: dark card backgrounds, warm borders, adapted text and link colors
- **NLA delivery bar state**: red ✕ icon + "Not available — this item won't be included in your order." Appears when `availability === 'nla'`.
- **Backorder delivery bar state**: amber ◷ icon + "Ships around [Month Year] when restocked." + conditional "Your 15% discount applies when it ships." for registry completion items. **60-day gate**: only shown when the `backorderDate` is 60+ days from today — items restocking sooner render as in stock.

**CartOrderSummary.jsx** — `src/components/cart-page/CartOrderSummary.jsx` (~940 lines)
- Sticky sidebar: subtotal/shipping/savings/tax, Key Rewards promo tile, donation widget, checkout CTA + Apple Pay + PayPal, Affirm financing
- All font sizes use rem-based Tailwind classes (no fixed pixel sizes) for fontScale compatibility
- Affirm dark mode: adapted colors for dark Patina surfaces
- Tier-aware: Gold member thank-you vs earn-5% vs acquisition promo (3 variants)
- Zone-aware shipping via `calculateShipping()` + `getZoneForZip()`
- Today mode hides shipping line, credit card promo, and the "Have a promo code?" section (production PB doesn't have it on the cart page)
- "Exclusions apply / Learn more" link opens an inline popover showing promo-excluded product categories, contextual to the active promo code.
- Dark mode: dark card surface, savings line keeps red/salmon adaptation

**CategoryGrid.jsx** — `src/components/cart-page/CategoryGrid.jsx` (~91 lines)
- 4-column desktop, 2-column mobile tile grid with product photos + dark gradient + category labels
- Brand-specific categories from `BRAND_CATEGORIES[brand.id]`
- Hover: image scales up 105%

**DeliveryGroup.jsx** — `src/components/cart-page/DeliveryGroup.jsx` (~46 lines)
- Header wrapper: brand-colored left border Patina + Lucide icon + label + optional sublabel
- Today mode: flat, no border, no icons
- `divide-y` between child CartItemRows
- Dark mode: dark group containers with adapted accent borders

**StorePickerFlyout.jsx** — `src/components/cart-page/StorePickerFlyout.jsx` (~217 lines)
- Right-sliding panel: 420px desktop, 100vw mobile
- ZIP search + miles filter (10/25/50/100) + brand-specific store results
- Empty state: "No stores found within X miles" with suggestion to increase radius

**ShareCartModal.jsx** — `src/components/cart-page/ShareCartModal.jsx` (~437 lines)
- Two-tab modal (Copy Link / Email) for sharing the cart
- Copy Link: generates realistic URLs (SKU list or unique cart ID for complex carts), clipboard copy
- Email: recipient + optional sender + message fields, simulated send with success state
- Supports standalone popup and flyoutBody render modes (respects Modal Display setting)
- Brand: uiColor on buttons, tabs, success icon

**RegistryCompletionBanner.jsx** — `src/components/cart-page/RegistryCompletionBanner.jsx`
- Patina-only. Rendered above cart items when `registryCompletion` is active (registry completion preset loaded).
- **Eligible state**: occasion-aware header ("YOUR WEDDING REGISTRY", etc.), "15% registry discount applied" callout, completion window end date.
- **Expired state**: "Your completion discount window has closed." message with encouragement copy.
- **Per-item NLA rows**: product thumbnail + "No longer available — this item won't ship with your order."
- **Per-item backorder rows**: product thumbnail + "Ships around [Month Year] when restocked. Your 15% discount applies when it ships."
- **Excluded items section**: "N item(s) in your registry are excluded from the completion discount." Per-item "Ships at full price." rows + ⓘ popover explaining which categories are excluded and why.
- Occasion labels: wedding, birthday, graduation, anniversary, baby, housewarming, retirement.
- Props: `registryCompletion`, `registryItems`, `unavailableItems`, `brand`, `DS`, `isDark`

**AllstateModal.jsx** — `src/components/cart-page/AllstateModal.jsx` (~480 lines)
- Two-panel slide transition: Overview → Details
- Category-aware: hero image, headline, feature bullets change by item category (upholstered, hardSurface, lighting, rug, electric)
- Panel 1: hero image with gradient overlay, feature highlights, plan price + monthly breakdown, "See full plan details" link
- Panel 2: covered/not-covered lists, "Good to Know" tips, claim process steps, legal terms link
- Brand: uiColor on accent strip, checkmarks, buttons, step indicators

**MeasureGuideFlyout.jsx** — `src/components/cart-page/MeasureGuideFlyout.jsx` (~290 lines)
- Product-specific measurement guide flyout (Patina mode only)
- 10 item categories: sofa, diningTable, bedFrame, dresser, accentChair, bookcase, desk, deskChair, rug, chandelier
- Interactive checklist with CheckSquare/Square toggles and "all checked" celebration
- Parses dimensions from product names (regex-based width/depth extraction)
- Pro tip section with Lightbulb icon and amber styling
- Category-specific icons: Ruler (default), Move (rug), ArrowUpDown (chandelier)
- Dark mode fully adapted; supports both flyout and popup modalDisplay modes
- Data source: `src/data/measurementGuides.js` (GUIDES object + MEASURE_GUIDE_TYPES Set)
- Gated behind `measureGuide` Control Panel setting + `DS.isPatina`

**ProtectionPlanModal.jsx** — `src/components/cart-page/ProtectionPlanModal.jsx` (~286 lines)
- "What's Covered" detail popup (popup mode) or flyout body (exports `ProtectionPlanBody`)
- Real stock photography per plan category (6 Unsplash images in `public/images/products/protection-plans/`)
- Brand-aware image selection: PBK/PBT/Dormify always get kid-specific imagery
- "For every '___' moment" headline pattern per category
- Brand-specific CTA verbs via `PROTECTION_CTA` map (e.g., "Kid-Proof It", "Keep It Flawless")
- Stacked footer: primary CTA with pricing + "Not Now" secondary
- Section headers: uppercase tracking ("WHAT'S COVERED" / "WHAT'S NOT COVERED")
- Coverage data from `protectionPlanData.js`: covered[], notCovered[], claimProcess[], terms

#### Flyout System

**Flyout.jsx** — `src/components/flyout/Flyout.jsx`
- Orchestrator: determines screen (group summary, item detail, alternatives) from `flyoutState`
- Also routes modal variants (Address Book, Payment, Gift Options, Protection Plan) into the flyout shell
- Passes ~20 settings props down to children

**FlyoutContainer.jsx** — `src/components/flyout/FlyoutContainer.jsx`

![Annotated Flyout anatomy diagram](../screenshots/annotated/annotated-flyout-anatomy.png)
*Annotated anatomy diagram showing header, close button, scrollable body, and sticky footer zones.*

- Shell: backdrop (black/50) + sliding panel + branded header + scroll body + sticky footer
- Desktop: side panel at `desktopWidth` vw (expands to 50vw for carousels)
- Mobile: bottom-sheet at 100vw × 95vh
- Popup mode: centered dialog (max 720px / 900px for carousel)
- Header: title + subtitle (dynamic per group + tone) + progress badge + optional back button

**FlyoutFooter.jsx** — `src/components/flyout/FlyoutFooter.jsx`
- Grouped NLA: "See In-Stock Alternatives" + "Remove all items"
- Grouped Backorder: "Keep all/this item" + "See Similar Ready To Ship Items"
- Per-item NLA: "Remove item" text link only
- Per-item Partial: "Update Qty to X for $Y" + "See In-Stock Alternatives" + "Remove item"
- Per-item Backorder: "Keep this item" + secondary CTA or "Remove item"
- Checkmark mode: "Update My Order" appears when alt is selected
- `ctaPriority='reversed'` swaps button prominence
- Dark mode: disabled button dark contrast colors

**GroupSummaryScreen.jsx** — `src/components/flyout/GroupSummaryScreen.jsx`
- Intro text + vertical stack of compact ProductCards
- NLA: "Here's the item we weren't able to include" (singular/plural)
- Backorder standard: "takes longer than usual to ship"; positive: "updated delivery estimate"
- Positive tone overrides badge to "REVISED ESTIMATE"

**ItemDetailScreen.jsx** — `src/components/flyout/ItemDetailScreen.jsx`
- Per-item view: context subtitle + current item ProductCard + delivery/reserve callout + alternatives panel
- 3 × 3 subtitle variants (NLA/Partial/Backorder × functional/casual/warm tone — tone derived from Styling Mode)
- Section headings: "Out of Stock Item" / "Partial Availability" / "Backordered Item" / "Revised Delivery Estimate"

**AlternativesPanel.jsx** — `src/components/flyout/AlternativesPanel.jsx`
- 3 layouts: carousel (272px cards, horizontal scroll), stacked (120px image + text), grid (auto-fill 260px)
- Carousel scroll buttons: always / smart (overflow-only) / wrap (overrides to grid)
- Replace mode: "Choose this" fires immediate swap
- Checkmark mode: "Choose this" ↔ "✓ Selected" toggle, footer confirms
- Partial context banner: "You requested X, only Y available for $Z"

**ProductCard.jsx** — `src/components/flyout/ProductCard.jsx`
- Item card: image (96px or 64px compact) + status badge + name + item # + price + qty
- Status-colored (not brand-colored): red (NLA), slate (Partial), yellow (Backorder)
- 4 card styles: border, background, minimal, original
- Optional: partial warning (amber box), backorder date, total line

**ConfirmationToasts.jsx** — `src/components/flyout/ConfirmationToasts.jsx`
- Green success toasts: bg-green-50, CheckCircle icon, dismiss X
- Returns null when empty

#### Checkout

**CheckoutPage.jsx** — `src/components/checkout/CheckoutPage.jsx`

![Annotated CheckoutPage zones diagram](../screenshots/annotated/annotated-checkoutpage-zones.png)
*Annotated anatomy diagram showing shipping, payment, and order summary sidebar zones.*

- Two-column (1440px max): shipping address, payment, promo code, delivery-grouped items, SMS settings | sticky sidebar with Place Order
- Price display hierarchy: line total is `text-lg font-bold` (dominant), unit price is `text-sm font-medium` (secondary), "each" suffix for qty > 1
- Shipping Speed section conditionally hidden when items are rush-ineligible
- Split tender CBCC recognition: either card being a CBCC = Gold shipping benefits for the entire order
- All font sizes use rem-based Tailwind classes (no fixed pixel sizes) for fontScale compatibility
- Dark mode alert banners: shipping restriction and address verification banners use adapted contrast colors
- Confirmation popovers for "Leave Checkout" and "Back to Cart"
- Brand color for Place Order button (luminance-based text color)
- Empty cart guard: shows "Your cart is empty" with Return to Cart button (auto-redirects to cart page after 300ms)
- Gift card label includes a cross-brand tooltip explaining WSI-wide acceptance and US/Canada redemption limits.
- Feedback link shows an inline confirmation message rather than navigating away.
- "Secure Checkout" popup uses mode-aware messaging: green lock with marketing framing in Today, sky blue with plain honest copy in Patina.
- Trust badges (Secure / Protected / Privacy) use `text-xs` (rem-based) instead of fixed pixel sizes
- Dark mode: dark sections, split payment dark-aware, savings/discounts salmon adaptation
- A/B Address Book variant (Today, signed-in only, `abAddressBook` setting): replaces the inline address carousel with a single default-address card + "Change >" and "Select Existing Address >" links that open AddressBookModal. Includes an "Other Shipping Options" section with multi-ship access.

**AddressBookModal.jsx** — `src/components/checkout/AddressBookModal.jsx`
- 700px modal, up to 900px height: 100 addresses with search + A-Z quick-nav
- Two layouts: rows (flex list) or tiles (2-column grid)
- Registrant address pinned at top (blue highlight)
- Footer: "Use Selected Address" + "Ship to Multiple Addresses" link
- "ADD NEW ADDRESS" button opens InlineAddressForm inside the modal with full autocomplete support, Save/Cancel buttons
- Dark mode: dark container, scroll-fade gradient adapted, effectiveLinkColor

**PaymentMethodModal.jsx** — `src/components/checkout/PaymentMethodModal.jsx`
- 600px modal: 3 saved cards (mini SVG art with -2deg rotation) + PayPal/Apple Pay/Affirm
- Gold tier chip on Key Rewards Visa (gradient gold)
- Visa card art colored with brand primary

**GiftOptionsModal.jsx** — `src/components/checkout/GiftOptionsModal.jsx`
- 640px modal: per-item gift checkboxes, gift wrap toggle, message textarea (250 chars), email notification
- Ineligible items note (furniture, swatch, donation)
- Summary footer: gift count + wrap total

**LegalModal.jsx** — `src/components/checkout/LegalModal.jsx`
- 640px modal: Terms & Conditions or Privacy Policy (realistic WSI legal text)
- Brand accent bar at top (3px), scrollable body, close button in brand color

**ConfirmationPopover.jsx** — `src/components/checkout/ConfirmationPopover.jsx`
- 370px white bubble with CSS triangle arrow
- "Stay in Checkout" (outline) + "Go to Home Page" (dark)
- Arrow position: center or right

**SMSSettingsPanel.jsx** — `src/components/checkout/SMSSettingsPanel.jsx`
- 28vw side panel (desktop), 100vw bottom-sheet (mobile)
- 3 toggles: Order Notifications, Hot Deals, Rewards — brand-colored when on
- Legal disclaimer + "Save Preferences" button

**MultiShipPanel.jsx** — `src/components/checkout/MultiShipPanel.jsx`
- 28vw side panel (desktop), 100vw bottom-sheet (mobile)
- Per-item rows: 80×80 thumbnail + address dropdown (first 10 addresses)
- Shipping summary appears when 2+ unique addresses selected

**PersonalizationModal.jsx** — `src/components/checkout/PersonalizationModal.jsx`
- 560px, 3-step wizard: design grid (3×3 with live web font preview) → text + 8-color picker → summary
- Brand font in previews; step indicator + buttons in brand color
- Monogram mode: uppercase forced, char limit 3–9

**GiftCardModal.jsx** — `src/components/checkout/GiftCardModal.jsx`
- 480px modal: brand-colored card art preview + To/From fields
- Physical: 2 optional message lines (50 chars each)
- eGift: required email + message textarea (250 chars) + inline calendar date picker
- Calendar: today–12mo range, past dates disabled, selected date in brand color
- Displays cross-brand acceptance info: gift cards from any WSI brand accepted, cross-market (US/Canada) redemption not available.

**ConfirmationPage.jsx** — `src/components/checkout/ConfirmationPage.jsx`
- Full page in SiteChrome: progress bar (Cart → Checkout → Confirmed) + success header
- Gold animated package icon + order # + receipt email + print button
- Guest users: "Create Account" form with 5-rule password validation
- Delivery-grouped items + payment summary + "You May Also Like" sidebar
- Dark mode: dark hero, progress stepper, Create Account form, all brandColor → adaptedBrandColor

**EmailPreviewModal.jsx** — `src/components/checkout/EmailPreviewModal.jsx`
- Confirmation email mockup rendered in an "inbox" frame (gray header bar with From/To/Subject)
- Brand-colored header with logo font, "Thank you for your order!" hero
- Delivery-grouped item cards, shipping address, payment summary, branded footer
- Purely presentational — no real email is sent
- Accessible from both main confirmation and furniture confirmation pages

**CheckoutSignInGate.jsx** — `src/components/checkout/CheckoutSignInGate.jsx`
- 7-screen auth gate shown when unauthenticated users click CHECKOUT
- Screens: email entry, password, guest checkout, forgot password, verification code, magic link, new password
- Guest checkout path captures email for receipt without creating an account
- Business rule: does NOT restore saved-for-later items (prevents surprise cart changes at purchase)

#### Furniture Checkout

**FurnitureCheckoutPage.jsx** — `src/furniture/FurnitureCheckoutPage.jsx`
- Auto-routed from App.jsx when cart contains White Glove items and Patina mode is active
- Dark mode: runtime CSS injection, brand color adaptation via `getDarkBrandColor()`

![Furniture checkout top section with address and payment](../screenshots/furniture-checkout-top.png)
*Furniture checkout header with 4-step progress bar, shipping address, and payment sections.*

![Furniture checkout items with delivery groups](../screenshots/furniture-checkout-items.png)
*Items section showing White Glove and Ship to Home delivery groups with inline cards.*

- Confidence-first checkout: delivery details and protection plans are inline, not behind modals
- 4-step progress bar (Cart, Checkout, Review, Confirmation)
- White Glove items render first with `DeliveryDetailCard` (rich delivery card)
- Standard Ship to Home items use simpler item cards
- `ProtectionPlanCard` inline below each eligible item
- `OrderReviewSection` shown before Place Order button
- `SupportBanner` at bottom with phone + Design Specialist chat
- Uses `ctaColor` for Place Order buttons (separate from `primaryColor`)
- Dark mode: full dark canvas adaptation

![Rush shipping with White Glove blocker callouts](../screenshots/furniture-rush-shipping.png)
*Rush shipping section showing WG blocker callouts for ineligible items.*

![Animated walkthrough of furniture checkout flow](../screenshots/animated/flow-furniture-checkout.gif)
*Animated walkthrough: cart page through furniture checkout to order review.*

**DeliveryDetailCard.jsx** — `src/furniture/DeliveryDetailCard.jsx`

![Delivery detail card with window bar and checklist](../screenshots/furniture-delivery-card.png)
*Rich delivery card showing visual delivery window, included services checklist, and scheduling copy.*

- Rich White Glove delivery card with visual delivery window bar
- "What's Included" checklist (e.g., delivery to room of choice, assembly, packaging removal)
- Scheduling copy (delivery appointment window, contact info)
- Optional WG/doorstep radio card selector for items eligible for both
- Sharp corners throughout (no rounded-sm/rounded-full per design rules)
- WhiteGloveIcon at 26px (header) / 24px (radio)
- Dark mode: warm palette with adapted borders, text, and window bar colors

**ProtectionPlanCard.jsx** — `src/furniture/ProtectionPlanCard.jsx`

![Inline protection plan card](../screenshots/furniture-protection-plan.png)
*Allstate protection plan card with coverage summary, pricing, and toggle button.*

- Inline Allstate protection plan cards for furniture items
- Coverage details summary (accidental damage, structural defects, etc.)
- Brand-tinted selected state with toggle button
- Plans priced at ~11% of effective unit price (sale price if on sale, regular otherwise)
- Inline coverage expansion mode (`coverageDisplay='inline'`): clicking "What's covered" toggles an expanded section showing covered/not-covered lists, claim process steps, and terms — all sourced from protectionPlanData.js. Uses `aria-expanded` for accessibility.
- Modal coverage mode (`coverageDisplay='modal'`): clicking "What's covered" calls `onShowCoverage` to open AllstateModal (respects popup/flyout setting)
- Dark mode: adapted card surface, toggle, and text colors

**OrderReviewSection.jsx** — `src/furniture/OrderReviewSection.jsx`

![Order review section with item summary](../screenshots/furniture-order-review.png)
*"Review Your Order" summary showing each item with delivery method, window, and protection status.*

- "Review Your Order" summary shown before the Place Order button
- Each item displayed with delivery method/window and protection plan status
- WhiteGloveIcon at 18px for White Glove items
- Subtotal, shipping, tax, and order total breakdown
- Dark mode: adapted review cards and status indicators

**SupportBanner.jsx** — `src/furniture/SupportBanner.jsx`
- "Questions about your order?" contact bar
- Phone number link + "Chat with a Design Specialist" link
- Positioned at the bottom of the checkout page
- Dark mode: adapted background, text, and link colors

**ChatWidget.jsx** — `src/components/checkout/ChatWidget.jsx`
- Simulated Design Specialist chat: bottom-right FAB + slide-up panel
- FAQ knowledge base with 50+ entries via `chatFaq.js` (replaced inline RESPONSES + KEYWORD_MAP)
- Two knowledge layers: CHECKOUT_FAQ (shipping, returns, payments, protection plans, promo codes, gift options, inventory, Key Rewards, donations, B2B/associate, tax) and PATINA_FAQ (what is Patina, modes, brands, control panel, cart builder, scenarios, keyboard shortcuts, easter eggs, accessibility, device preview, personas, tech stack, design system)
- Priority-weighted keyword matching — higher priority entries checked first, no LLM needed
- Brand-aware: header and accent colors adapt to active brand
- Dark mode: adapted panel background, bubble colors, and input styling
- Typing indicator with animated dots before bot replies

**FurnitureConfirmationPage.jsx** — `src/furniture/FurnitureConfirmationPage.jsx`
- Order confirmation page for the furniture checkout sandbox
- Success header with order number and email receipt info
- Print Order Details button + Preview Email button
- Start Over section with sandbox disclaimer
- Print: `no-print` hides buttons, Start Over, and disclaimer

![Animated dark mode toggle on furniture checkout](../screenshots/animated/flow-furniture-dark-mode.gif)
*Animated walkthrough: toggling dark mode on the furniture checkout page.*

#### Layout & Site Chrome

**SiteChrome.jsx** — `src/components/layout/SiteChrome.jsx`

![Annotated SiteChrome anatomy diagram](../screenshots/annotated/annotated-sitechrome-anatomy.png)
*Annotated anatomy diagram showing utility bar, masthead, primary nav, and category nav zones.*

- Top-level wrapper: UtilityBar → Masthead → PrimaryNav → CategoryNav → content → carousels → SiteFooter
- Desktop max-width 1440px
- Dark mode: full dark site chrome — UtilityBar, Masthead, PrimaryNav, CategoryNav, and SignInBanner all adapt

**Masthead.jsx** — `src/components/layout/Masthead.jsx`
- Desktop: search input + centered brand logo + utility icons
- Mobile: hamburger → full-screen overlay menu (z-250) with vertical category list
- Account: sign-in trigger or dropdown with "Sign Out" in brand color

**UtilityBar.jsx** — `src/components/layout/UtilityBar.jsx`
- Dark bar: sister brand links (left) + promo text (right)
- Background = `brand.uiColor`; hidden on mobile

**PrimaryNav.jsx** — `src/components/layout/PrimaryNav.jsx`
- Horizontal lifestyle links (Inspiration, Sale, New Arrivals); hidden on mobile

**CategoryNav.jsx** — `src/components/layout/CategoryNav.jsx`
- Brand-specific product categories, horizontal scrollable; "Sale" in red; hidden on mobile

**ProductCarousel.jsx** — `src/components/layout/ProductCarousel.jsx`
- Horizontal card strip with scroll arrows (desktop only)
- Cards: product image, bestseller badge, heart favorite, name, price/sale
- Hover: scale-up "live-photo" animation

**SignInBanner.jsx** — `src/components/layout/SignInBanner.jsx`
- Tan banner: "Sign in or create an account" prompt when signed out; signed-in greeting when authenticated.
- Props: `isSignedIn`, `signedInUser`, `onSignIn`, `onSignOut`, `registryCompletion`, `completionWindowEnd`
- **Completion-aware greeting logic** (when `registryCompletion` is set):
  - `status: 'eligible'` → "Welcome back, [Name] — your 15% registry discount is applied and ready to go."
  - `status: 'expired'` within 30 days of `completionWindowEnd` → "Welcome back, [Name] — your completion discount window has closed, but your registry items are still here."
  - After 30 days or no completion context → generic "Hello, and welcome back [Name] — we're glad to see you again."
- `completionWindowEnd` is an ISO date string passed from the first matching registry item in the cart (via CartPage)

**SiteFooter.jsx** — `src/components/layout/SiteFooter.jsx`
- 5-column grid (→ 3 → 2 → 1 on smaller screens)
- Link lists, email signup, social icons, legal bar (copyright, Terms, Privacy)

**SignInModal.jsx** — `src/components/layout/SignInModal.jsx`
- 8-screen sign-in flow: email entry, password, account not found, create account, forgot password, verification code, magic link, new password
- Supports popup and flyout render modes (respects Modal Display setting)
- Social sign-in: Google and Apple buttons
- Cart banner sign-in restores 2-3 saved items as a demo
- Brand: uiColor on progress indicators, buttons, success checkmarks

![Pottery Barn masthead with brand logo, search bar, and navigation](../screenshots/chrome-masthead-pottery-barn.png)

#### Controls, Dev Tools, Easter Eggs, Gamification, Onboarding

**ControlPanel.jsx** — `src/components/controls/ControlPanel.jsx`

![Annotated ControlPanel zones diagram](../screenshots/annotated/annotated-controlpanel-zones.png)
*Annotated anatomy diagram showing the brand picker zone and settings layout.*

- 432px floating card (desktop) or full-width bottom sheet (mobile, swipe-to-dismiss)
- Brand selector grid (9 brands + custom color picker)
- Demo mode: simplified scenario cards + 4 settings
- Dev mode: full accordion with brand selector, cart builder, settings sections
- All UI elements use `brand.uiColor`; FAB draggable
- Dark mode: "Dark Mode" toggle visible only when Styling Mode = Patina

![Control Panel sidebar with dev mode settings, brand picker, and toggles](../screenshots/control-panel-dev.png)

**MasterCardList.jsx** — `src/components/dev/MasterCardList.jsx`
- Dev reference: every CartItemRow variation — 40+ synthetic attribute combos per brand
- Pulls from `getCatalog(brandId)`, renders up to 300 cards in collapsible sections

**ScreenID.jsx** — `src/components/dev/ScreenID.jsx`
- Amber debug badge (monospace, 10px): shows screen ID string
- Hidden in demo mode; selectable text for copying
- `getScreenId()` helper computes ID from flyout state

![Screen ID debug badges overlaid on the cart page](../screenshots/dev-screen-ids.png)

**PineappleExplosion.jsx** — `src/components/easter-eggs/PineappleExplosion.jsx`
- Ctrl+Shift+P: pineapple shrinks (1100ms) → shakes (315ms) → explodes into 108 rainbow particles with gravity (2800ms)
- Party blower sound on shake-to-explode

**ReticulatingSplines.jsx** — `src/components/easter-eggs/ReticulatingSplines.jsx`
- Ctrl+Shift+L: retro CRT terminal (black bg, green text, scanlines)
- "SimCity" → "WsiCity" letter transformation, typewriter text, progress bar, speech synthesis
- Auto-dismisses 5s after settling

**CollectiblesEngine.jsx** — `src/components/gamification/CollectiblesEngine.jsx`
- Orchestrator: scatters themed collectibles across checkout pages using anchor zones
- Tracks found/total progress in sessionStorage (persists across page navigation)
- Renders CounterBadge (fixed bottom-left) and CelebrationOverlay (on completion)
- Themed collectible sets with seasonal SVG artwork

**CollectibleItem.jsx** — `src/components/gamification/CollectibleItem.jsx`
- Individual hidden collectible with themed SVG (4 egg decoration patterns)
- Grass tufts overlay for camouflaged placement in page content
- Random wiggle hint animation to draw attention without breaking immersion
- Wobble-crack + confetti burst on click; marks item as found in engine state

**CounterBadge.jsx** — `src/components/gamification/CounterBadge.jsx`
- Fixed bottom-left pill badge showing collection progress (e.g., "3/8 Found")
- Pulses on count change to acknowledge discovery
- Adapts to dark/light mode via DS tokens

**CelebrationOverlay.jsx** — `src/components/gamification/CelebrationOverlay.jsx`
- Full-screen overlay triggered when all collectibles are found
- Confetti rain animation + center congratulations card
- Dismiss via click or auto-fade after delay

**OnboardingModal.jsx** — `src/components/onboarding/OnboardingModal.jsx`
- Multi-step walkthrough: classic (white card, brand accents) or sticky (yellow post-it with tilt)
- Progress bar + step dots (clickable) + poke finger emoji animation
- Last step: "Got it — Let's Go!"

![Onboarding walkthrough modal introducing Patina](../screenshots/onboarding-modal.png)

**CoachMark.jsx** — `src/components/onboarding/CoachMark.jsx`
- Contextual hint overlay (z-600) inside flyout: white card + blue accent bar + dismiss
- Shows when `onboardingPlus=true`; dismisses via X, button, or backdrop


---

## Gift Giver & Concierge Components

**ConciergePanel.jsx** — `src/components/flyout/ConciergePanel.jsx`
- Patina-mode replacement for the standard Flyout shell
- Warm, personal-shopper language throughout ("This one got away" vs "No longer available")
- Slide-in panel from right, generous spacing, soft color treatments
- Uses same `useFlyoutState` + `useFlyoutLogic` hooks — presentation-layer only
- NLA items get "sold out" treatment with muted status text
- Alternatives framed as "We found these for you" (solution-first)
- Warm confirmation toast on resolution actions

**GiftCardQuickAdd.jsx** — `src/components/cart-page/GiftCardQuickAdd.jsx`
- Inline gift card quick-add widget in Order Summary sidebar
- Premium SVG gift card artwork with patina-aware chrome
- Denomination selector (preset amounts + custom entry)
- Patina mode: warm border treatments, refined typography
- Available in all 37 Atelier OrderSummary variants

**OccasionBanner.jsx** — (inline in CartPage.jsx)
- Occasion-specific registry banner above grouped registry items
- Seven occasion types with distinct copy flavors (wedding, baby, housewarming, etc.)
- Registrant name + progress bar (items in cart / total registry items)
- Patina-mode exclusive — Today shows standard registry badges
- Multi-registry support: each registrant group gets its own banner
