# CLAUDE.md — Patina Checkout Decision Environment (Vite + React)

> Created: 2026-02-27 | Last updated: 2026-04-06 | v1.0.8.73

## Current version: v1.0.8.76 | Last updated: Apr 7, 2026

> This file tells Claude Code everything it needs to work on this project.
> Read CHANGELOG.md for version history.

---

## Quick Start

```bash
npm install
npm run dev # → http://localhost:5173
npm run build # Production build → ./dist
npm run preview # Preview production build
npm run test:unit # Run 95 Vitest unit tests
```

**Deploy:** `git push` to `main` → GitHub Actions auto-builds and deploys to GitHub Pages.
**Live URL:** https://shiva-harris.github.io/patina/

---

## What This Is

A pixel-polished, fully interactive checkout simulator for Williams-Sonoma Inc. (WSI). Nine
real brands (8 active, Dormify defined but not yet active), ~16,506 product images, a 41-mode design system (2 production + 39 design exploration patinas),
and every screen from cart through order confirmation — all running client-side with no
backend. Built as a presentation and design-validation tool that proves checkout can be
beautiful, accessible (WCAG 2.1 AA), and brand-authentic at the same time.

Key capabilities: cart builder with 42 room/event presets, BOPIS store pickup, gift cards,
personalization/monogramming, multi-ship, white-glove delivery scheduling, NLA/XBO inventory
resolution flyouts, Allstate protection plans, mobile device preview, and an 92-setting
control panel for live brand/layout/behavior switching.

---

## Tech Stack

- **React 18** + **Vite 6** (with HMR)
- **Tailwind CSS v4** (via @tailwindcss/vite plugin)
- **Lucide React** for icons
- **Vitest** for unit tests (`npm run test:unit` — 95 tests across src/utils/)
- **No router** — single-page app, all state in App.jsx
- **No state library** — useReducer + useState + React Context (PatinaContext for DS/brand, MobileLayoutContext for viewport)
- **Google Fonts** loaded via `<link>` in index.html (7 font families for 9 brands)

---

## Project Structure

```
patina/
├── CLAUDE.md ← You are here
├── CHANGELOG.md ← Every version with what/why/root-cause
├── README.md ← Project overview and quick start
├── SETUP.md ← How to run Patina on your computer
├── USER-GUIDE.md ← End-user guide: features, settings, workflows
├── CONTROL-PANEL.md ← Settings reference: every control panel setting documented
├── TEST-DATA.md ← Test credentials and input reference for checkout flows
├── CART-BUILDER.md ← Cart Builder guide: Quick Start presets, Custom mode, tips
├── .claude/private/
│ ├── TODO.md ← Active items and pending work
│ ├── IMAGE-TRACKER.md ← Brand×category image collection tracker
│ ├── IMAGE-GAPS.md ← Image collection gap analysis
│ └── TRAILER-COPY.md ← Trailer copy reference
├── docs/
│ ├── why-patina/ ← Strategic vision and business case
│ │ ├── VALUE-PROP.md ← Stakeholder value proposition: what Patina has surfaced
│ │ ├── PATINA-BUSINESS-CASE.md ← Design philosophy and strategic case
│ │ ├── TECHNICAL-STRATEGY.md ← Technology strategy, lessons learned (CTO)
│ │ ├── PRODUCT-PRINCIPLES.md ← Product design principles
│ │ └── DESIGN-SYSTEM-PLAN.md ← Tactical plan for building the DS from scratch
│ ├── ux/ ← UX design and content
│ │ ├── COPY-INVENTORY.md ← User-facing copy catalog for voice audit
│ │ ├── DESIGN-GUIDELINES.md ← Visual design rules, UX principles, brand constraints
│ │ ├── PERSONAS.md ← 16 named user personas with backstories, test emails, headshots
│ │ └── DESIGN-SYSTEM.md ← Design System reference: mode-aware token layer
│ ├── engineering/ ← Developer and architecture docs
│ │ ├── DEV-GUIDE.md ← Developer reference: architecture, hooks, data, conventions
│ │ ├── ARCHITECTURE.md ← Technical architecture deep-dive for reviewers
│ │ ├── ENGINEERING.md ← Engineering practices, quality, discipline (VP of Eng)
│ │ ├── DARK-MODE-AND-LIGHT-MODE.md ← Dark/light mode implementation guide
│ │ └── ACCESSIBILITY.md ← WCAG 2.1 AA compliance: what's implemented, gaps, criterion map
│ ├── reference/ ← Business rules, glossary, and component reference
│ │ ├── BUSINESS-RULES.md ← 37 sections, 180+ real WSI business rules (🏢/🎭 annotated)
│ │ ├── GLOSSARY.md ← Checkout terms, acronyms, abbreviations (~120 terms)
│ │ ├── UI-COMPONENT-INVENTORY.md ← 75 components: capabilities, behavior, quick cards
│ │ ├── SCREEN-IDS.md ← Screen ID audit: every debug badge, by page
│ │ ├── USER-FLOWS.md ← 144 user flows: guest, signed-in, B2B, associate (UAT-style)
│ │ ├── DETAILED-REQUIREMENTS.md ← Comprehensive WSI checkout requirements spec
│ │ └── USABILITY.md ← Usability analysis and heuristics
│ ├── archive/ ← Archived TODO files
│ ├── features/
│ │ ├── nla-xbo-inventory/
│ │ │ ├── UAT.md ← UAT test cases for NLA/XBO inventory resolution
│ │ │ ├── UAT.pdf ← PDF export of the UAT document
│ │ │ └── REQUIREMENTS.md ← Feature requirements document
│ │ ├── furniture-checkout/ ← Furniture checkout feature docs
│ │ ├── magic-link/ ← Magic link sign-in feature docs
│ │ ├── site-management/ ← SM Hypervisor: REQUIREMENTS, PLAN, 36 tickets
│ │ └── patina-checkout/ ← Patina checkout feature specs (PATINA-001..159)
│ ├── screenshots/ ← Auto-generated screenshots for doc embedding (~90 PNGs)
│ │ ├── annotated/ ← Annotated anatomy diagrams with callouts, zones, legends
│ │ ├── animated/ ← Animated GIF walkthroughs with step indicator bars
│ │ └── production-reference/ ← Real PB production checkout screenshots (parity reference)
│ └── tools/
│ ├── generate-pdf.py ← Script to regenerate UAT.pdf from markdown content
│ └── take-screenshots.cjs ← Playwright script: screenshots + annotation engine + GIF engine
├── index.html ← Entry point: Google Fonts, meta tags, version
├── package.json ← Dependencies + version field
├── vite.config.js ← Vite config (base: /patina/)
├── vitest.config.js ← Vitest unit test config
├── tests/
│ ├── unit/ ← Vitest unit tests (95 tests)
│ │ ├── pricing.test.js ← Pricing calculations, shipping, card formatting
│ │ ├── eligibility.test.js ← Item eligibility, rush shipping blockers
│ │ ├── delivery.test.js ← Delivery windows, groupByDelivery
│ │ └── urlParams.test.js ← URL param parsing, share URL building
│ ├── e2e/ ← Playwright E2E specs
│ └── helpers/ ← Shared test helpers
├── .github/workflows/deploy.yml
├── src/
│ ├── main.jsx ← React entry (renders <App />)
│ ├── App.jsx ← Root component: ALL state, settings, modal wiring, 3-page nav
│ ├── components/
│ │ ├── cart-builder/ ← Custom cart builder overlay
│ │ │ ├── CartBuilder.jsx ← Choice screen + preset/custom modes
│ │ │ ├── CartPreview.jsx ← Right panel: items + totals
│ │ │ ├── AttributePanel.jsx ← Attribute toggles per item
│ │ │ └── ItemTypePicker.jsx ← Category grid (40 item types)
│ │ ├── cart-page/ ← Shopping cart view (default landing)
│ │ │ ├── CartPage.jsx ← Cart layout (empty + filled states)
│ │ │ ├── AllstateModal.jsx ← Two-panel Allstate Protection Plan detail modal
│ │ │ ├── CartItemRow.jsx ← Individual cart item row
│ │ │ ├── CartOrderSummary.jsx ← Sticky sidebar: totals + checkout buttons
│ │ │ ├── CategoryGrid.jsx ← Brand-aware category tile grid
│ │ │ ├── DeliveryGroup.jsx ← Groups items by delivery type (6 types)
│ │ │ ├── ProtectionPlanModal.jsx ← Allstate "What's Covered" coverage popup
│ │ │ ├── MeasureGuideFlyout.jsx ← Product-specific measurement guide flyout (Patina only)
│ │ │ ├── ShareCartModal.jsx ← Share cart via link or email (two-tab modal)
│ │ │ └── StorePickerFlyout.jsx ← BOPIS store selector flyout (lazy-loaded)
│ │ ├── checkout/ ← Checkout page + modals
│ │ │ ├── ChatWidget.jsx ← Design Specialist chat FAB + panel
│ │ │ ├── CheckoutPage.jsx ← Main checkout layout
│ │ │ ├── AddressBookModal.jsx ← 100-address modal
│ │ │ ├── CheckoutSignInGate.jsx ← Sign-in gate modal (social, email, guest checkout)
│ │ │ ├── ConfirmationPage.jsx ← Order confirmation page (lazy)
│ │ │ ├── ConfirmationPopover.jsx ← "Leave checkout?" bubble
│ │ │ ├── DeliveryDatePicker.jsx ← Inline CYODD calendar for perishables
│ │ │ ├── EmailPreviewModal.jsx ← Branded confirmation email preview
│ │ │ ├── GiftCardModal.jsx ← Gift card detail editor (lazy)
│ │ │ ├── GiftOptionsModal.jsx ← Gift message + wrap
│ │ │ ├── InlineAddressForm.jsx ← Guest checkout address entry form
│ │ │ ├── InlinePaymentForm.jsx ← Guest checkout payment entry form
│ │ │ ├── LegalModal.jsx ← Terms & Privacy popup
│ │ │ ├── MultiShipPanel.jsx ← Per-item address assignment
│ │ │ ├── PaymentMethodModal.jsx ← Card selection modal
│ │ │ ├── KeyRewardsEnrollment.jsx ← Key Rewards phone enrollment widget
│ │ │ ├── AddressVerificationModal.jsx ← AVS simulation: close match / not found modals
│ │ │ ├── PersonalizationModal.jsx ← 3-step personalization editor (lazy)
│ │ │ └── SMSSettingsPanel.jsx ← SMS notification toggles
│ │ ├── controls/
│ │ │ └── ControlPanel.jsx ← Sidebar: dev mode + demo mode panels
│ │ ├── dev/ ← Developer tools
│ │ │ ├── AnalyticsPanel.jsx ← Simulated digitalData object + event log panel
│ │ │ ├── MasterCardList.jsx ← Visual catalog of all CartItemRow variations (lazy)
│ │ │ ├── ScreenID.jsx ← Debug screen ID badges
│ │ │ ├── SplitScreenContainer.jsx ← Side-by-side brand comparison view
│ │ │ ├── SMPanel.jsx ← Site Management Hypervisor main panel (lazy)
│ │ │ ├── SMContentBrowser.jsx ← Scrollable content list with search + filters
│ │ │ ├── SMFilterBar.jsx ← Filter controls (content type, page, status)
│ │ │ ├── SMStringEditor.jsx ← Inline string editor with original/override diff
│ │ │ ├── SMDiffView.jsx ← Diff visualization component
│ │ │ ├── SMHeadlineCurator.jsx ← Headline array editor with live preview
│ │ │ ├── SMChangesetPanel.jsx ← Changeset list with status badges
│ │ │ └── SMChangesetDetail.jsx ← Single changeset view with diff + actions
│ │ ├── easter-eggs/ ← Fun hidden features
│ │ │ ├── PineappleExplosion.jsx ← Ctrl+Shift+P
│ │ │ └── ReticulatingSplines.jsx ← Ctrl+Shift+L
│ │ ├── layout/ ← Site chrome (nav, footer, masthead)
│ │ │ ├── SiteChrome.jsx ← Full page wrapper
│ │ │ ├── Masthead.jsx ← Search, logo, account/cart icons
│ │ │ ├── UtilityBar.jsx ← Dark top bar: sister brand links
│ │ │ ├── PrimaryNav.jsx ← Lifestyle links
│ │ │ ├── CategoryNav.jsx ← Brand-specific categories
│ │ │ ├── ProductCarousel.jsx ← Horizontal product card strip
│ │ │ ├── SignInBanner.jsx ← "Sign in or create an account"
│ │ │ ├── SignInModal.jsx ← Multi-screen sign-in / create account flow (lazy)
│ │ │ └── SiteFooter.jsx ← 5-column footer
│ │ ├── icons/ ← Custom SVG icon components
│ │ │ ├── WhiteGloveIcon.jsx ← Lucide-compatible shell (size/style/className)
│ │ │ └── whiteGloveArtwork.jsx ← Hot-swappable SVG paths (replace to re-patina)
│ │ ├── onboarding/ ← Onboarding walkthrough system
│ │ │ ├── OnboardingModal.jsx ← Multi-step walkthrough modal
│ │ │ ├── CoachMark.jsx ← Flyout coach mark overlay
│ │ │ └── CinematicIntro.jsx ← First-visit cinematic keynote overlay (lazy)
│ │ ├── shared/ ← Shared utility components
│ │ │ ├── ErrorBoundary.jsx ← React error boundary with fallback UI
│ │ │ ├── ExternalLinkModal.jsx ← Confirmation modal for external link navigation
│ │ │ └── LoadingSpinner.jsx ← Animated loading spinner
│ │ └── flyout/ ← NLA/XBO flyout system
│ │ ├── Flyout.jsx ← Orchestrator: picks body + footer
│ │ ├── FlyoutContainer.jsx ← Shell: header, scroll body, footer
│ │ ├── FlyoutFooter.jsx ← Action buttons (remove/swap/keep)
│ │ ├── GroupSummaryScreen.jsx ← All NLA or BO items as a group
│ │ ├── ItemDetailScreen.jsx ← Single item with alternatives
│ │ ├── AlternativesPanel.jsx ← Carousel/stacked/grid replacements
│ │ ├── ProductCard.jsx ← Product card (image, price, badge)
│ │ └── ConfirmationToasts.jsx ← Toast notifications after resolve
│ ├── data/
│ │ ├── scenarios.js ← Pre-built carts (NLA, Backorder, Partial, Worst Case)
│ │ ├── alternatives.js ← Replacement items keyed by itemNum
│ │ ├── associateAccounts.js ← WSI associate (employee) accounts with tiered discounts
│ │ ├── b2bAccounts.js ← B2B business accounts for checkout demos
│ │ ├── brands.js ← 9 WSI brands, 8 active (colors, fonts, logos)
│ │ ├── charities.jsx ← Brand-specific charity data for donation widget
│ │ ├── chatFaq.js ← FAQ knowledge base for Design Specialist chat (50+ topics)
│ │ ├── deliveryRoutes.js ← Simulated perishable delivery route schedules (CYODD)
│ │ ├── deliveryTypes.js ← 6 delivery group type visual definitions + display order
│ │ ├── emptyCartData.js ← Products for empty cart carousels + category images
│ │ ├── addresses.js ← generateRandomAddresses(100)
│ │ ├── itemTypes.js ← 40 item type definitions for cart builder
│ │ ├── measurementGuides.js ← Measurement guide data for furniture/rug/chandelier categories
│ │ ├── navigation.js ← Per-brand categories, sister brands, footer columns
│ │ ├── onboardingSteps.js ← Onboarding steps + coach mark hints per scenario
│ │ ├── partyBlowerAudio.js ← Easter egg: base64 MP3
│ │ ├── paymentCards.js ← Saved payment cards + Key Rewards logic
│ │ ├── personalizationDesigns.js ← Design templates, colors, brand ordering for personalization modal
│ │ ├── pineappleSvg.js ← Easter egg: pineapple SVG + rainbow generator
│ │ ├── productImages.js ← Image key → URL registry (~16,440 real product photos)
│ │ ├── promoCodes.js ← Promo code dictionary (percent, dollar, free shipping)
│ │ ├── protectionPlanData.js ← Allstate Protection Plan coverage details by category
│ │ ├── rewardsAccounts.js ← Key Rewards test accounts for tier testing
│ │ ├── roomPresets.js ← 42 preset scenarios in 4 sections for Quick Start mode
│ │ ├── screenIds.js ← Screen ID navigation registry (goToScreenId)
│ │ ├── shippingRates.js ← Real WSI shipping rate tables by delivery type and zone
│ │ ├── copy system.js ← Patina-specific copy + tone API for 38+ design exploration patinas (~12,917 lines)
│ │ ├── stores.js ← WSI brand store locations for BOPIS (SF Bay Area)
│ │ └── products/ ← Brand-specific product catalogs (all 9 brands)
│ │ ├── index.js ← Registry: getCatalog(), getRandomProduct()
│ │ ├── pottery-barn.js
│ │ ├── williams-sonoma.js
│ │ ├── west-elm.js
│ │ ├── pottery-barn-kids.js
│ │ ├── pottery-barn-teen.js
│ │ ├── mark-and-graham.js
│ │ ├── rejuvenation.js
│ │ ├── green-row.js
│ │ └── dormify.js
│ ├── furniture/ ← Patina Furniture Checkout (inline, auto-routed)
│ │ ├── FurnitureCheckoutPage.jsx ← Confidence-first checkout for furniture
│ │ ├── FurnitureConfirmationPage.jsx ← Order confirmation for furniture checkout
│ │ ├── DeliveryDetailCard.jsx ← Rich WG delivery card (window bar, checklist, radio)
│ │ ├── ProtectionPlanCard.jsx ← Inline protection plan cards
│ │ ├── OrderReviewSection.jsx ← "Review Your Order" summary
│ │ └── SupportBanner.jsx ← Support contact bar
│ ├── layouts/ ← design mode components components for 38 design exploration modes (~195 files)
│ │ ├── _template/ ← design exploration template (scaffolding for new patinas)
│ │ ├── design mode/ ← 9 design mode design mode components (cart, checkout, confirmation)
│ │ ├── experimental design mode/ ← experimental design mode design mode components
│ │ ├── nice-city/ ← boutique design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── editorial design mode/ ← editorial design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── carbon-steel/ ← design mode design mode components
│ │ ├── cast-iron/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── le-creuset/ ← design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── expedition33/ ← adventure design mode design mode components
│ │ ├── design mode/ ← design mode design mode components
│ │ ├── tr808/ ← experimental design mode design mode components (custom drum machine UI)
│ │ ├── design mode/ ← design mode design mode components (SVG illustration system)
│ │ ├── egg-hunt/ ← seasonal design mode design mode components
│ │ ├── brand design mode/ ← PB brand expression design mode components
│ │ ├── brand design mode/ ← WS brand expression design mode components
│ │ ├── brand design mode/ ← WE brand expression design mode components
│ │ ├── brand design mode/ ← PBK brand expression design mode components
│ │ ├── brand design mode/ ← PBT brand expression design mode components
│ │ ├── brand design mode/ ← MG brand expression design mode components
│ │ ├── brand design mode/ ← RJ brand expression design mode components
│ │ └── brand design mode/ ← GR brand expression design mode components
│ ├── contexts/
│ │ ├── PatinaContext.jsx ← DS + brand context: useDS(), useBrand(), usePatinaContext()
│ │ ├── MobileLayoutContext.jsx ← Mobile/tablet layout: useMobileLayout()
│ │ └── SiteManagementContext.jsx ← Dev-only content override system
│ ├── hooks/
│ │ ├── useCart.js ← Cart state management
│ │ ├── useFlyoutState.js ← Flyout state (28 fields, useReducer)
│ │ ├── useFlyoutLogic.js ← Flyout business logic (trigger, navigate, resolve)
│ │ └── useFocusTrap.js ← Tab/Shift+Tab focus cycling for modals (WCAG 2.1)
│ ├── utils/
│ │ ├── configSchema.js ← CONFIG_META array for settings export
│ │ ├── constants.js ← Shared magic values (tax rate, months, thresholds)
│ │ ├── delivery.js ← Delivery date parsing, window generation, and item grouping
│ │ ├── ds.js ← Design System tokens: createDS(mode) → Tailwind classes
│ │ ├── eligibility.js ← Item eligibility helpers
│ │ ├── formatting.js ← Shared formatting and color utilities
│ │ ├── pricing.js ← Price calculation
│ │ ├── darkModeCss.js ← Dark mode CSS injection utilities (Patina only)
│ │ ├── addressVerification.js ← Address verification simulation (AVS close match / not found)
│ │ ├── digitalData.js ← Simulated Adobe digitalData layer for analytics demos
│ │ ├── normalizeItem.js ← Shared item normalization base (builder vs scenario)
│ │ ├── productSvg.jsx ← SVG generators: products, categories, credit card
│ │ └── urlParams.js ← URL deep linking: parse and build shareable URL parameters
│ └── styles/
│ └── index.css ← Tailwind + custom CSS (flyout animations)
└── public/
 ├── intro/ ← Cinematic intro video assets (webm)
 │ └── index.html ← Intro page entry point
 └── images/
 ├── logos/ ← Brand wordmark SVGs (9 files)
 ├── favicons/ ← Brand favicon PNGs (9 files)
 ├── *.svg ← Payment logos (Apple Pay, PayPal, Affirm)
 └── products/ ← Real product images (~16,000 on disk)
 ├── scenario/ ← Legacy scenario images (kept for reference)
 ├── category/ ← 6 generic category photos
 ├── williams-sonoma/ ← 3,608 WS images (kitchen, furniture, vases, frames, planters, candles, glassware, barware, tabletop, bedding, bath, lighting)
 ├── pottery-barn/ ← 4,663 PB images (sofas, bookcases, frames, grills, planters, bedding, pillows, decor, tabletop, glassware, barware)
 ├── west-elm/ ← 4,345 WE images (sofas, beds, tables, chairs, candles, frames, lighting, rugs, pillows, bedding, bath, storage)
 ├── pottery-barn-teen/ ← 541 PBT images (sofas, rugs, dorm + teen decor + personalization + LoveShackFancy)
 ├── mark-and-graham/ ← 306 MG images (gifts, pillows, throws, candles, bath, tabletop, barware, travel)
 ├── rejuvenation/ ← 383 RJ images (sofas, dining, beds, dressers, candles, furniture, hardware, lighting, bedding)
 ├── pottery-barn-kids/ ← 632 PBK images (dressers, pillows, chairs, beds, towels, cribs, rugs, personalization)
 ├── office-study/ ← 504 cross-brand office/study images (desks, chairs, bookcases, cabinets, lamps)
 ├── protection-plans/ ← Allstate protection plan stock photography
 ├── swatches/ ← Fabric/material swatch images
 └── green-row/ ← 108 GR images (furniture, tabletop, pillows, bedding)
```

---

## Version Bumping — MANDATORY on Every Change

Versions appear in **4 places** and all must match:

| Location | Format | Example |
|----------|--------|---------|
| `src/App.jsx` line 1 | `// Version: vX.X.X.X` | `// Version: v0.9.30.2` |
| `index.html` meta tag | `<meta name="patina-version" content="vX.X.X.X" />` | |
| `package.json` | `"version": "X.X.X.X"` | `"version": "0.9.30.0"` |
| `src/components/controls/ControlPanel.jsx` | Hardcoded display string | `v0.9.30.2` |

**Versioning scheme:** `v0.MAJOR.MINOR.PATCH`
- MAJOR = phase milestone (7 = styling parity, 8 = DS + polish)
- MINOR = feature within phase
- PATCH = bug fix or tweak

**After every version bump, also:**
1. Append entry to `CHANGELOG.md` (what changed, why, root cause for bugs)
2. Update `USER-GUIDE.md` if any user-facing feature, setting, or behavior changed
3. Update `docs/engineering/DEV-GUIDE.md` if architecture, components, data files, hooks, or conventions changed
4. Update the **Component Registry** table in `docs/engineering/DEV-GUIDE.md` — set the "Last Modified"
 version for every file you touched

---

## Coding Rules

### We Are a Premium Brand
This is the #1 rule. We are a premium brand and that should be represented in our designs
and experiences. Every pixel, every interaction, every piece of copy should feel considered,
polished, and worthy of the brands we represent. If something looks cheap, rushed, or
generic — it's wrong. Premium means: thoughtful spacing, design mode typography, real product
photography, smooth transitions, and an attention to detail that makes people trust what
they're buying. Never ship anything you wouldn't be proud to show a VP of Design.

### The Patina Tone — MANDATORY Documentation Standards
All documentation **must** meet Patina standards for tone and clarity. This is not
a suggestion — it's a hard rule, same as "No Green on the Site" or "No Rounded
Corners in Patina." Every doc should read like it was written by someone who
genuinely cares about checkout, knows the domain deeply, and respects the reader's
time and intelligence. Specifically:

- **Confident and direct.** Not arrogant. Say what needs to be said without padding.
- **Warm but not soft.** Empathetic but never sycophantic or corporate.
- **Smart without showing off.** No "leverage synergies" or "paradigm shifts."
- **Every sentence earns its place.** If it doesn't teach or clarify, cut it.
- **Honest about trade-offs.** "This is a simulation shortcut" beats pretending
 it's production-ready.
- **Scannable.** Someone should find what they need in 10 seconds. Tables over
 prose for reference data. If a heading tells you everything, the intro below
 it is redundant — cut it.
- **Written for smart, busy, slightly cynical engineers** who will roll their
 eyes at marketing language in technical docs, obvious statements dressed up
 as insights, or excessive ceremony around simple concepts.
- **No corporate boilerplate.** "This document outlines..." is banned. "The
 purpose of this guide is..." is banned. Lead with what matters.

### Build Tools, Not Dependencies — MANDATORY
Every script, test, and automation must run without Claude. The test harness,
the screenshot generator, the Playwright specs, the copy lint test — all
standalone, all repeatable, all `node whatever.cjs` and walk away. No AI
tokens consumed after the tool is built.

This extends to code architecture:
- `createDS(mode)` is a pure function — same input, same output, no side effects
- `copy resolver(DS, key)` is a pure lookup — deterministic, no state
- `tone resolver(DS)` is a pure lookup — same DS, same tone, every time
- design mode components delegation is a static map — no runtime decisions beyond the flag check

**Idempotent by default.** Running a script twice produces the same result.
Running a test twice catches the same bugs. Running a build twice produces
the same chunks. If something behaves differently on the second run, it's
a bug, not a feature.

When building new tools, scripts, or automation: ask "does this need Claude
to run?" If yes, redesign it so it doesn't. Claude builds the tools. The
tools run without Claude.

### Documentation Is Part of Every Change
Every PR must include documentation updates for every doc that the change touches. This is
not optional — code changes without corresponding doc updates are incomplete. Before pushing,
scan this list and update every file that applies:

| Doc | Update when… |
|-----|-------------|
| `CHANGELOG.md` | Every version bump (always) |
| `docs/engineering/DEV-GUIDE.md` | Architecture, components, hooks, data, or conventions changed |
| `docs/engineering/DEV-GUIDE.md` Component Registry | "Last Modified" version for every file touched |
| `USER-GUIDE.md` | Any user-facing feature, setting, or UI changed |
| `docs/reference/UI-COMPONENT-INVENTORY.md` | Component capabilities, props, or behavior changed |
| `docs/ux/COPY-INVENTORY.md` | User-facing copy added, changed, or removed |
| `docs/reference/BUSINESS-RULES.md` | Business logic, pricing, eligibility, or policy changed |
| `docs/reference/GLOSSARY.md` | New terms, acronyms, or concepts introduced |
| `docs/engineering/ACCESSIBILITY.md` | Accessibility features added, ARIA changes, focus management |
| `docs/reference/SCREEN-IDS.md` | Screen ID badges added or renamed |
| `src/data/chatFaq.js` | Any user-facing feature, setting, or flow added or changed |
| `tests/helpers/patina.js` | New patina added, persona added, or test helper API changed |
| `CLAUDE.md` | Project structure, rules, or architecture changed |

### Documentation Impact Analysis — MANDATORY
The checklist above covers which *files* to update. This rule covers *how to think*
about documentation when a change is conceptual, not just mechanical.

When a change introduces or modifies an **architectural pattern**, **API**, **rule**,
**convention**, or **capability**, stop and ask: "Where else does this concept appear
in the documentation?" Then verify every location.

**Trigger:** Any change that involves:
- A new API or function export (e.g., `tone resolver()`)
- A new architectural pattern (e.g., design mode components, `LAB_PATINA_MAP` loop)
- A new CLAUDE.md rule (e.g., "Every Surface Must Match the Patina")
- A new data file or data structure (e.g., `copy system.js`, `PATINA_TONES`)
- A renamed concept (e.g., design exploration → design mode)
- A changed default, threshold, or behavior

**Protocol:**
1. **List every doc that mentions the concept** — not just the file you changed,
 but every doc that references the pattern, API, or rule. Use `Grep` to search
 all `.md` files for the term.
2. **Update each one** — or verify it's still accurate. A new API that's documented
 in ARCHITECTURE.md but missing from DEV-GUIDE.md and GLOSSARY.md is incomplete.
3. **Check cross-references** — if ARCHITECTURE.md says "see DEV-GUIDE.md for the
 component registry," verify DEV-GUIDE.md actually has the entry.
4. **Update design exploration.md** if the change affects the patina framework.
5. **Update ENGINEERING.md** if the change affects quality practices or metrics.

This rule exists because `tone resolver()` was built, exported, documented in
GLOSSARY.md and CLAUDE.md, but never wired into any component — and nobody
caught it until the user asked. A concept that exists in code but not in practice
is dead code. A concept documented in one place but missing from three others
is a landmine for the next engineer.

### design exploration Documentation — Separate from Production
Experimental styling modes (design mode, terminal design mode, boutique design mode, and any future design exploration patinas) have
their own documentation space. **Do NOT add design exploration content to production docs.** The rules:

1. **design exploration docs live in `docs/features/design exploration/`** — one subdirectory per patina
 (e.g., `docs/features/design exploration/design mode/`, `docs/features/design exploration/experimental design mode/`,
 `docs/features/design exploration/nice-city/`). Each patina gets its own REQUIREMENTS.md.

2. **Do NOT add design exploration copy to COPY-INVENTORY.md.** Experimental copy (terminal design mode terminal
 headlines, boutique design mode boutique copy) is not production copy. It lives in the layout
 component files themselves and in `docs/features/design exploration/`.

3. **Do NOT add design exploration settings to the main CONTROL-PANEL.md tables.** design exploration section
 is documented separately in its own section at the bottom of CONTROL-PANEL.md.

4. **DESIGN-SYSTEM.md gets a brief mention** — one paragraph per design mode noting it
 exists and pointing to its feature doc. Not full token tables.

5. **ARCHITECTURE.md documents the design mode components architecture** — the framework that
 makes design exploration modes possible. Individual patinas are referenced but not detailed.

6. **CHANGELOG.md includes design exploration work** — version history is universal.

7. **PATINA-IDEAS.md** (`.claude/private/`) tracks future patina concepts.

The goal: someone reading USER-GUIDE or COPY-INVENTORY sees a clean, focused,
production-ready reference. design exploration experiments live in their own world.

### Claude's Agreement Is Not Validation
Claude is susceptible to rhetorical framing. "Don't you think X would be better?" produces
agreement because the structure of the question calls for it — not because the idea was
evaluated. Leading phrasing, hedged suggestions, and consensus-seeking questions all get
the same result: an agreeable response that looks like judgment but isn't.

**Treat Claude's agreement as a prior to examine, not a conclusion.** Ask "What's wrong
with this?" instead of "Does this look right?" Ask "What does this cost?" instead of "Is
this a good idea?" Flat declaratives ("Change X to Y") invite evaluation; rhetorical
questions invite sycophancy.

This is a known property of how language models work. The responsibility is ours to prompt
for disagreement — not to assume that approval is analysis.

### Ask Before Assuming
When a request is ambiguous or could be solved multiple ways, **ask a clarifying question**
before implementing. Don't guess at intent or over-engineer a solution — a quick question
saves time and avoids rework.

### Simple Is Usually Best. Usually.
Prefer the simplest solution that solves the problem. Don't add props, state, or abstractions
unless the straightforward approach genuinely falls short.

### Elegance
Simple is elegant; elegant is simple. Make everything elegant where you can.

### Naming Convention
Only camelCase for identifiers, keys, props, and string IDs (e.g., `diningTable`, `accentChair`,
`bedFrame`). Never use kebab-case for JavaScript identifiers or data keys. The only exception
is UPPER_SNAKE_CASE, which is reserved for enums, statics, and other constants
(e.g., `WARRANTY_ELIGIBLE_TYPES`, `DELIVERY_GROUP_TYPES`, `WHITE_GLOVE_INCLUDES`).

### Apostrophe Rule
Never use apostrophes inside single-quoted JSX strings. Use double quotes for any string
containing an apostrophe:
```jsx
// WRONG
<p>{'It\'s available'}</p>
<p>{'Don\'t remove this'}</p>

// CORRECT
<p>{"It's available"}</p>
<p>{"Don't remove this"}</p>
```

### No Orphan Words
Never let a line of UI text wrap so that only 1–2 words sit alone on the next line.
If text wraps awkwardly, widen the container, adjust `max-w-*`, or rewrite the copy
so every line has at least 3–4 words. This applies to headings, labels, descriptions,
toasts, and any other user-visible text.

### Stack on Small Viewports
On small viewports (375px), it is OK to stack elements vertically when side-by-side
does not work. Don't force horizontal layouts that cause overflow, word-wrapping into
tall blocks, or cramped spacing. Prefer a clean vertical stack over a broken row.

### No Boxes Inside Boxes
Never nest bordered containers inside bordered containers. A card (`border`) containing
another card (`border`) creates visual clutter and looks cheap — the opposite of premium.
On mobile this is especially bad: every nested border eats into the already-tight 375px
width, leaving content in a cramped double-framed box. If a section needs visual grouping
inside a card, use spacing, dividers (`border-t`), subtle background tints, or typographic
hierarchy — not another box. The rule extends to triple-nesting: a bordered card inside a
bordered section inside a bordered page container is never acceptable.

### Shared Nachos Rule
If two components share a data source, one component cannot take all the items with the
rich attributes (images, badges, pricing, descriptions) and leave the other component
with just the plain ones. Distribute the good stuff evenly. This is a hard rule.

### Code Quality
- Write thoughtful comments explaining *why*, not just *what*
- Keep code well-structured and logically organized — readability over cleverness
- Reuse patterns when possible (e.g., DS tokens, normalizeItem, getBrand with uiColor fallback)
- Use DS tokens (`DS.card.base`, `DS.button.primary()`, etc.) instead of hardcoded Tailwind
 strings in components that receive the DS prop

### Product Image Uploads
When the user uploads a ZIP or folder of product images:
1. **Deduplicate** — Many product photo sets include thumbnail variants (e.g., `imgXXj`
 vs `imgXXc`) and alternate angles of the same product (e.g., `product-1-c-c.jpg` and
 `product-c-c.jpg`). Keep only the best/largest shot per unique product.
2. **Copy** deduplicated images to the appropriate brand folder under `public/images/products/`
3. **Register** each image in `src/data/productImages.js` with a descriptive key
4. **Wire up** the relevant `itemTypeId` mapping if this is a new category
5. **Report** what was added, what was deduplicated, and the new total image count

### Visual Verification
When preview tools are available, use them to verify changes. Navigate directly to the
page/state you need using the `window.__PATINA` dev API (exposed on `window` in dev mode)
instead of clicking through the UI:

```js
// Navigate to any page directly
window.__PATINA.goTo('cart') // 'cart' | 'checkout' | 'confirmation' | 'masterCardList'
window.__PATINA.goToConfirmation() // Confirmation page with mock order data (no cart needed)
window.__PATINA.loadScenario('nla') // 'nla' | 'backorder' | 'partial' | 'worstCase'
window.__PATINA.setBrand('west-elm') // Any brand id from brands.js
window.__PATINA.setSetting('stylingMode', 'patina') // Any setting key/value
```

Always go to the most direct page/state — don't traverse the UI step by step.
Take screenshots to confirm visual changes, check console for errors.

### No `?scenario=` URLs
Never navigate to or construct URLs with `?scenario=` query parameters unless the user
explicitly asks you to. Use the `window.__PATINA` dev API (`loadScenario`, `goTo`, etc.)
for navigation and state setup instead. This rule exists because Claude kept constructing
scenario URLs instead of using the dev API. The URL deep-linking system is a bonus for
end users who discover it — but its primary purpose is to stop Claude from fumbling
with navigation.

### Use Presets to Test, Not Scenarios
When testing features that require specific cart contents (e.g., White Glove items for
furniture checkout, personalization items, gift cards), **always use Cart Builder presets**
via `window.__PATINA.openCartBuilder()` and the Quick Start presets. Never use
`loadScenario()` for testing — scenarios are NLA/XBO inventory resolution flows, not
general-purpose test carts. The Quick Start presets in `src/data/roomPresets.js` have
42 pre-built carts covering every item type, delivery method, and edge case. Use them.

This rule exists because Claude kept loading NLA scenarios to test furniture checkout,
which doesn't work — NLA scenarios don't have White Glove items. Presets like "Living Room"
or "Primary Bedroom" always include furniture with WG delivery.

### Never Use the Cart Builder UI
Claude must **never** open or navigate the Cart Builder overlay. The Cart Builder is a
user-facing tool — clicking through its UI step by step is slow, fragile, and unnecessary.
Use the `window.__PATINA` dev API to load presets, set modes, and navigate to pages. If
a `loadPreset()` method doesn't exist yet, use `goToScreenId()` or set up the state
programmatically. Never call `openCartBuilder()`.

### File Integrity
After every edit, verify:
- HTML files start with `<!doctype` and end with `</html>`
- JSX files have matching brace/paren counts
- No unclosed template literals or string fragments

### advanced design exploration Secrecy Rule
The **advanced design exploration** section of the Control Panel contains experimental patinas that must
**never** appear in the Doc Portal (`public/docs/`). These 9 patinas are confidential:
experimental design mode (terminal design mode), boutique design mode, design mode, design mode, design mode, design mode, adventure design mode, design mode, experimental design mode.

All other design exploration patinas (the ones in the main design exploration dropdown) are public and can be
freely documented in the portal. The rule applies to:
- `public/docs/browse.html` sidebar entries
- `public/docs/md/` portal markdown copies
- Any doc that auto-syncs to the portal

**15 portal docs have hand-maintained copies** (sanitized to remove advanced design exploration references).
These are excluded from auto-sync via `PORTAL_SAFE_EXCLUSIONS` in `sync-docs-portal.sh`.
When updating any of these source docs, you must also update the portal copy to keep it
in sync — but **never add advanced design exploration patina names to the portal copy.**

Source docs in the repo (`docs/`, `CLAUDE.md`, `CHANGELOG.md`, etc.) retain all advanced design exploration references for development use. Only the portal-facing copies are sanitized.

### Never Say "Backordered" in Customer-Facing Copy
The word "backordered" is never used in any customer-facing UI — not in cart, not in checkout,
not in flyouts, not in banners, not in confirmation. It's warehouse language. Customers don't
care about purchase orders; they care about when their item arrives.

Use instead:
- **Inline cart / banner:** "Ships around [Month Year] when restocked."
- **Flyout heading:** "Revised Delivery Estimate" (not "Backordered Item")
- **Flyout badge:** "REVISED ESTIMATE" (not "BACKORDERED")
- **Flyout body:** "Good news — this one's still available, just with a longer lead time."
- **Flyout title bar:** "These Need a Little More Time" / "This One's Coming — Just Not as Fast"

The `backorderTone: 'positive'` setting is the default and the rule. The `'standard'` tone
(which uses "backordered") exists only as a toggle for demos to show the contrast — it is
not a production option. When writing new copy that touches backorder states, always use
the positive framing. Never add raw "backordered" / "Backordered" / "BACKORDERED" strings
to customer-facing surfaces.

Internal identifiers (`availability: 'backorder'`, `isBackorder`, `formatBackorderDate`,
`backorderTone`) use the technical term freely — this rule applies to copy only.

### No Green on the Site
Green (`green-*`, `emerald-*`, `lime-*`, `teal-*`) must **never** appear in any site-facing
UI. Green is not part of any WSI brand palette — it reads as off-brand. Use sky/blue for
informational elements, amber for promotional, and warm neutrals for success states. The
only exception is the "Build a Cart" button in the Control Panel (developer tool, not site UI).
See docs/reference/BUSINESS-RULES.md §34 for the full rule and alternatives.

### No Rounded Corners in Patina or Today
Rounded corners (`rounded-*`, `borderRadius`) are not used in production modes. Patina and
Today must always render with sharp, squared-off edges — no exceptions. This is a hard
design rule: Patina is warm and polished but never soft; Today is flat and crisp. Only
The Trendy design mode gets `rounded-lg`, `rounded-md`, or any non-zero `borderRadius`.
When adding border-radius conditionally, always avoid rounded corners in production modes.

### No Fixed Pixel Font Sizes
Never use `text-[Xpx]` or `fontSize: 'Xpx'` for font sizes. Fixed pixel sizes bypass
`fontScale` (which sets `<html>` root font-size for brands like MG). All font sizes must
use rem-based Tailwind classes (`text-xs`, `text-sm`, `text-base`, `text-lg`, etc.) or
rem-based arbitrary values (`text-[0.6875rem]`, `text-[0.8125rem]`). This ensures every
piece of text scales proportionally when a brand's `fontScale` is active.

Conversion reference: `10px = 0.625rem`, `11px = 0.6875rem`, `13px = 0.8125rem`,
`15px = 0.9375rem`. Icon `size` props (Lucide) are still in pixels — that's fine since
they're SVGs, not text.

### Patina WCAG Compliance — MANDATORY
Every styling mode (patina) — including experimental design exploration modes — **must** pass WCAG 2.1
AA before shipping. "Just barely passing" is not acceptable. These are hard rules:

1. **Minimum font size: `text-sm` (14px/0.875rem)** for anything a user needs to read.
 `text-xs` (12px) is only acceptable for decorative labels, timestamps, and SKU numbers
 that aren't critical to comprehension. If someone needs to READ it, it's `text-sm` minimum.

2. **Contrast ratio: 5:1 minimum** for body text (stricter than AA's 4.5:1). We target 5:1
 because light font weights and small sizes need extra contrast headroom. Use 7:1 for
 muted/secondary text that's already visually recessive.

3. **Verify every color pairing** against the actual background — not just "white" or "black"
 but the specific hex value the text sits on. Translucent backgrounds, gradient overlays,
 and tinted surfaces all affect the real contrast ratio.

4. **Light font weights need stronger contrast.** `font-extralight` (200) and `font-light`
 (300) are thinner strokes that are harder to read. If using light weights, bump the
 contrast ratio to 7:1 minimum.

5. **Test with PB, WE, and WS** — the three brands with the darkest primary colors. Their
 accent colors stress different contrast paths than lighter brands.

6. **No decorative text below 10px (0.625rem).** Even decorative elements have a floor.

This applies to ALL patinas: design mode, terminal design mode, boutique design mode, and any future design mode. A patina
that fails WCAG is not ready to show anyone — not even as an experiment.

### Price Scanline in Product Grids
In any horizontal product carousel or grid (Trending Now, Recommendations, You May Also
Like), prices must align on a **consistent horizontal scanline** across all visible cards.
Product names wrap to different line counts, and some cards have sale labels ("Sale",
"Limited Time Offer") while others don't — both cause vertical misalignment if not handled.
The fix: (1) cards use `flex flex-col` with `flex-grow` on the name so prices anchor to
the bottom, (2) the sale label line always reserves its height (`min-h-[16px]`) even when
empty, so dollar amounts land on the same baseline. This applies to `ProductCarousel.jsx`
and any future product grid component.

### Every Surface Must Match the Patina — MANDATORY
Every UI surface — modals, popups, flyouts, banners, tooltips, error messages, empty
states, confirmation dialogs, and any overlay that appears on screen — **must** match
the active patina's visual identity and tone. This is a hard rule with zero exceptions.

Specifically:
1. **Background colors** must be dark for always-dark patinas (experimental design mode, boutique design mode, design mode,
 design mode, design mode, design mode, design mode). A white modal on a dark page is broken.
2. **Typography** must inherit the patina's font family. A system-font modal in editorial design mode
 (Cinzel serif) or design mode (IBM Plex Mono) is broken.
3. **Copy** must match the patina's copy tone. "Ready to check out?" is wrong in design mode
 (should be "IDENTIFY_YOURSELF"). "Save for Later" is wrong in design mode (should be
 "Set Aside"). Every label, heading, button, error message, and description that a user
 reads must go through `copy resolver()` or be hardcoded in a patina-specific layout component.
4. **Colors and accents** must use `adaptedUiColor`/`adaptedCtaColor` and the `isDark`
 conditional palette. Hardcoded `text-gray-900` on a dark patina is invisible.
5. **Borders and inputs** must adapt — `border-gray-300` becomes `border-gray-600` in dark
 mode, input backgrounds go dark.

This rule exists because modals were built for 2 production modes and never updated when
19 design exploration patinas were added. A modal that ignores the patina breaks the illusion that design exploration
is a real design system — it reveals it as a surface-level theme. Every surface must
participate, or the framework's credibility is undermined.

When adding or modifying any modal, flyout, or overlay: check `DS?.isDark`, use the
`t900`/`t700` text color variables, apply `copy resolver()` for user-facing strings, and
verify rendering in at least 3 patinas (one always-dark, one light, one production).

### Every Screen Gets a Screen ID
Every page, modal, flyout, overlay, and distinct UI state must be registered in
`src/data/screenIds.js` with a unique ID and the setup required to reach it.
The Screen ID must also be rendered via the `<ScreenID>` component so it's visible
in dev mode. When adding a new modal or page, add the Screen ID in the same PR.
Use `window.__PATINA.goToScreenId('SCREEN-ID')` for navigation, or the URL parameter
`?screenId=SCREEN-ID` for deep linking. See `docs/reference/SCREEN-IDS.md` for the
full registry.

### Every Feature Gets a Toggle
Every discrete feature must have an on/off toggle in the Control Panel (default on or off
as appropriate). Features that are always-on with no way to disable them are not demable.
When adding a new feature, add its toggle to `DEFAULT_SETTINGS`, `CONFIG_META`, and
`ControlPanel.jsx` in the same PR as the feature code. When retrofitting existing features
that lack toggles, add them in a dedicated PR.

### When In Doubt, Build All Options with a Toggle
If there are 2–3 valid approaches to a design or UX decision, don't pick one — build
them all and add a Control Panel toggle to switch between them. This is the Patina way:
the tool is for EXPLORING possibilities, not committing to one. Examples: error display
style (progressive amber vs simultaneous red), address book layout (card carousel vs
single-card A/B), coverage details (inline expansion vs modal). Every option is a
conversation starter with stakeholders. Let the demo audience decide which feels right.

### New Patina Pipeline — MANDATORY
When creating a new patina or making significant modifications to an existing one,
**run the pipeline validator before the PR**:

```bash
node docs/tools/design system validator <patinaId> # Single patina
node docs/tools/design system validator --summary # All patinas
node docs/tools/design system validator --strict <id> # Exit 1 on failures (CI)
```

The validator checks 12 categories across ~30 individual checks. A patina is not
PR-ready until it has **zero failures**. Warnings are acceptable (docs, chatFaq).

**Every new patina must have:**

| Artifact | Location | Check |
|----------|----------|-------|
| COPY_TONES entry | `copy system.js` | voice, fontFamily, casing, punctuation, warmth, formality |
| COPY_REGISTRY block | `copy system.js` | 80%+ key coverage against 353 canonical keys |
| design mode ID resolver mapping | `copy system.js` | DS flag → patina ID for copy lookup |
| 100 rotating headlines | `CartPage.jsx` | Dedicated `*_HEADLINES` array + `getHeadlinesForBrand` delegation |
| 5 design mode components components | `src/layouts/<patina>/` | CartItemRow, OrderSummary, DeliveryGroup, ProductCarousel, DeliveryDetailCard |
| DS boolean flag | `ds.js` | `const is{Patina} = mode === '{id}'` in createDS() |
| darkModeCss selectors | `darkModeCss.js` | Required for always-dark design mode patinas only |
| DESIGN_MODE_NAMES | `ControlPanel.jsx` | light + dark display names for FAB label |
| DESIGN_MODE_IDS | `ControlPanel.jsx` | Listed in design exploration registry + radio button wired |
| design exploration docs | `docs/features/design exploration/<patina>/` | REQUIREMENTS.md at minimum |

**When modifying an existing patina** (new copy keys, layout changes, dark mode updates),
re-run the validator to confirm the score didn't regress. The validator is the source of
truth for completeness — not memory, not a mental checklist.

### New Feature Protocol
When the user introduces a new feature — anything beyond a bug fix, style tweak, or
minor enhancement — **always ask**:

> "Is this a new feature I should be creating requirements, JIRA tickets, and a UAT
> document once the feature is completed?"

This applies to every new capability, toggle, flow, or user-facing behavior. Don't
assume — ask every time. The answer determines the deliverables:

- **Yes → requirements + UAT:** Write a requirements doc in `docs/features/<feature>/
 REQUIREMENTS.md` before implementation. After the feature ships, write a UAT test
 plan in `docs/features/<feature>/UAT.md` with numbered test cases covering happy
 path, edge cases, and error states. Flag JIRA ticket creation as a follow-up for the
 user. Before creating a new UAT doc, check if there's an existing one the feature
 could be added to (e.g., a cart feature might belong in an existing cart UAT rather
 than a standalone doc). Suggest the option to the user — they decide.
- **UAT docs must include screenshots and/or GIFs.** Every test case that verifies a
 visual state should embed a screenshot showing the expected result. For multi-step
 interactions (toggle on → select option → verify update), use animated GIFs. Testers
 need to SEE what "renders correctly" looks like — a text description alone is not
 sufficient. Use the preview tools to capture screenshots at each critical state:
 light mode, dark mode, each styling mode where the UI differs. Store screenshots in
 the feature's `docs/features/<feature>/screenshots/` directory.
- **No → just build it:** Proceed with normal implementation, version bump, changelog,
 and doc updates per the standard checklist.

This is a hard protocol — never skip the question. Even if the feature seems small, the
user decides what warrants formal documentation, not you.

### Enterprise Export Protocol — MANDATORY
When any feature needs to be ported to the Enterprise Patina repo (JIRA tickets,
requirements, or any artifact shared with the Enterprise team), **always use the
pipeline**. Never manually copy-paste from REQUIREMENTS.md into a JIRA ticket. Never
hand-write ticket descriptions from memory. The pipeline exists specifically to
prevent design exploration and advanced design exploration content from leaking into enterprise-facing work.

**The rule:** before creating or sharing any enterprise artifact for a feature, run:

```bash
node docs/tools/feature-pipeline.cjs --feature <slug>
```

This is non-negotiable. A REQUIREMENTS.md written by hand and pasted into a JIRA ticket
bypasses the sanitization layer entirely — design mode names, advanced design exploration mode
names, `copy resolver`, `design mode components`, `copy system.js` — all of it goes straight to
the Enterprise team unfiltered. That is a confidentiality and clarity failure.

**What the pipeline does:**
1. Parses REQUIREMENTS.md for all ticket ID sections (REQ-XXX-NNN, FUR-NNN, JIRA-NNN, any format)
2. Generates `JIRA-REGISTER.md` — ticket tracking register for the lab
3. Generates `PORTING-GUIDE.md` — engineering blueprint for human engineers and Enterprise Claude:
 what to build, key business rules, data model, per-ticket user stories + acceptance criteria,
 out of scope. Same document, two audiences. Hand it to an engineer on Monday or paste it
 into Enterprise Claude's context — either works.
4. Generates `tickets/*.md` — individual enterprise-clean ticket files
5. Generates `JIRA-IMPORT.csv` — upload this directly to Enterprise JIRA
6. Updates `SYNC-STATE.json` — tracks what was exported so the next run shows the delta

**What gets sanitized (always, automatically):**
- All 9 advanced design exploration patina names → generic "design mode" language
- All design exploration main-dropdown patina names → generic equivalents
- `copy resolver` → `copy resolver`, `design exploration` → `design exploration`
- `design mode components` → `design mode components`, `copy system.js` → `copy system`
- `design system validator` → `design system validator`
- `always-dark design mode` → `always-dark design mode`

**What is never touched:** `REQUIREMENTS.md` — the lab's source of truth. Full design exploration
context, advanced design exploration references, patina copy keys — all preserved exactly as written.

**Lab copies:** add `--lab` to also write un-sanitized ticket copies to `tickets/_lab/`
for internal reference. Never upload `_lab/` files to Enterprise JIRA.

**When to run the pipeline:**
- User asks to create JIRA tickets for a feature → run pipeline first
- User asks to port a feature to Enterprise → run pipeline first
- User asks to share requirements with the Enterprise team → run pipeline first
- A new REQUIREMENTS.md is written and the feature has shipped → run pipeline to
 generate the first-pass JIRA artifacts, then commit them alongside the doc

**Validation mode** (before a first run, or to audit existing output):
```bash
node docs/tools/feature-pipeline.cjs --feature <slug> --dry-run
```
Check the dry-run output for any patina-specific ticket titles that survived
sanitization, then run live.

### EVERY-FLOWCHART.md — The Canonical Map
`docs/reference/EVERY-FLOWCHART.md` contains a Mermaid diagram for every single path
through the checkout flow. This is the canonical map of how Patina works — every branch,
every decision, every outcome. **Mandatory rules:**

1. **Keep it current.** Every new feature, flow, or branch MUST be added to
 EVERY-FLOWCHART.md in the same PR as the code change. A feature without a
 flowchart is undocumented.
2. **Memorize it.** Before navigating through Patina or answering questions about
 "what happens when...?", consult EVERY-FLOWCHART.md. Don't guess from memory —
 the flowchart is the source of truth for how paths connect.
3. **Use the `window.__PATINA` API to navigate.** Don't click through the UI
 step by step. Use `goTo()`, `loadScenario()`, `setBrand()`, `setSetting()` to
 jump directly to any state. The API reference lives in `docs/reference/PATINA-API.md`.
4. **Update PATINA-API.md** when new API methods are added to `window.__PATINA`.
 Every navigation shortcut, every state setter, every dev tool must be documented.

### Docsweep Protocol
When updating documentation or claiming docs are "up to date":

1. **Walk the checklist, don't rely on memory.** Before every PR, physically scan the
 documentation table in "Documentation Is Part of Every Change" above. Open each doc
 that applies and verify it reflects the change. The checklist exists because memory
 is unreliable — use it every time, even for "small" changes.

2. **Verify against the running app, not your mental model.** Settings tables, default
 values, option lists, feature descriptions — open the app and confirm what's actually
 there. If a setting table says 3 options, count the actual radio buttons. If a default
 is listed as `false`, check `DEFAULT_SETTINGS` in the code. Docs that describe intent
 instead of reality are worse than no docs.

3. **Never reference assets that don't exist.** Before adding a screenshot path like
 `![Furniture Checkout](docs/screenshots/furniture-checkout.png)`, verify the file is
 on disk. Broken image references make docs look abandoned. If screenshots haven't been
 generated yet, don't reference them — add a TODO item instead.

4. **Remove before adding.** Before writing new content, check if the doc already covers
 the topic. Search for keywords. Duplicate sections across USER-GUIDE, DEV-GUIDE, and
 CLAUDE.md cause confusion when one gets updated and the others don't. If information
 lives in two places, pick one canonical location and cross-reference from the other.

5. **Update the CLAUDE.md version header.** The version in the header (`Current version:
 vX.X.X.X | Last updated: ...`) must match the current version. This is the first thing
 anyone reads. If it's 10 versions behind, every other claim in the file is suspect.

6. **Clean completed items from TODO.md.** Every docsweep must scan `.claude/private/TODO.md` and remove
 items that are done. Stale TODOs with completed work are misleading — they suggest the
 work hasn't shipped and may cause someone to redo it.

7. **Update Component Registry versions.** Every file touched in a PR must have its
 "Last Modified" version updated in the `docs/engineering/DEV-GUIDE.md` Component Registry table. Don't
 batch these — update them in the same commit as the code change, not in a later
 "doc cleanup" pass where files get missed.

8. **Write for someone reading cold.** Assume the reader has never seen the codebase.
 Every section needs: what it is, why it exists, and how to use it. Dense technical
 descriptions without context ("uses brandTint with 0.04 opacity") are useless to
 someone who doesn't know what brandTint is. Lead with the "why", follow with the "how".

9. **Verify cross-references resolve.** When a doc says "see docs/reference/BUSINESS-RULES.md §34" or
 "documented in USER-GUIDE.md under Furniture Checkout", open the target and confirm
 the section exists and is current. Sections get renamed, moved, and deleted — stale
 cross-references send readers on dead-end searches.

10. **Update docs/reference/USER-FLOWS.md for new features.** Every new feature introduces new user
 flows — new paths through the UI, new decision points, new edge cases. When a feature
 ships, add its flows to `docs/reference/USER-FLOWS.md` with the same numbered format. A feature
 without documented flows is invisible to QA and stakeholders. This is part of the
 docsweep, not a separate task.

### Bugsweep Protocol
When performing a bugsweep or claiming code is "bug-free":

1. **Run the actual flows, don't just read code.** Navigate through the UI using preview
 tools. Click every button, follow every link, test every modal. Bugs that only manifest
 at runtime (state loss on redirect, missing event handlers, broken focus traps) are
 invisible in code review.

2. **Check consumers, not just the file you changed.** When you modify a prop, function
 signature, or component interface, trace every file that imports or uses it. Use `Grep`
 to find all references. The `DS?.isPatina` bug survived because only the definition site
 was checked, never the 12 call sites that read a property that didn't exist.

3. **Test all render paths, not just the happy path.** For every change, verify:
 - Light mode AND dark mode
 - At least 3 brands: PB (near-black), WE (dark), WS (red) — they stress different
 color paths
 - Signed-in AND guest checkout
 - Desktop AND mobile viewport (375px)
 - Empty state AND populated state
 - fontScale brands (MG at 1.22×) — text overflow, button sizing, layout breaks

4. **Verify every clickable element does something.** Buttons, links, and interactive
 elements with no `onClick` or no-op handlers (`() => {}`) are bugs, not TODOs. If a
 button can't do anything yet, either hide it, disable it with a visual indicator, or
 don't render it. Never ship a clickable element that silently does nothing.

5. **Re-read CLAUDE.md rules before writing new code.** Don't rely on memory. The rules
 about `rounded-sm` in Patina, pixel font sizes, green colors, apostrophe quoting — these
 get violated in new code because the rules aren't fresh in context. Before writing a new
 component or making significant edits, re-read the Coding Rules section.

6. **Check for no-op conditionals.** Search your own changes for patterns like
 `isDark ? 'text-gray-500' : 'text-gray-500'` where both branches are identical. These
 indicate a copy-paste where you forgot to change one side.

7. **Stubs are not fixes.** `onShowCoverage={() => {}}` is a placeholder, not a completed
 feature. If you wire a prop to a no-op, mark it explicitly in the code with a `// TODO:`
 comment AND add it to `.claude/private/TODO.md`. Never report a stub as "done" or "fixed."

8. **Verify the full prop chain end-to-end.** A prop defined in App.jsx passes through 2–3
 intermediary components before reaching the leaf that uses it. Check every link in the
 chain — any intermediary that doesn't destructure and forward the prop silently drops it.

### WCAG Audit Protocol
When performing a WCAG 2.1 AA audit or claiming any compliance percentage:

1. **Screenshot every page in dark mode** for at least PB, WE, and WS — the three brands
 with near-black primary colors that become invisible on dark backgrounds.
2. **Compute actual contrast ratios** for every text/background color pairing. Don't eyeball
 Tailwind class names — `text-gray-400` on `#1a1714` is 3.8:1 (fails 4.5:1). Use the
 formula or a reference table.
3. **Check every interactive element category**: body text, headings, links, buttons (CTA
 and outlined), badges, input fields, placeholder text, disabled states, sale/strikethrough
 prices, icon-only controls, and focus indicators.
4. **Audit shared components too** — UtilityBar, Masthead, SiteFooter, modals, and any
 component that renders on the page being audited, not just the page-specific files.
5. **Test brand colors as backgrounds** — `ctaColor` and `uiColor` are used for button
 backgrounds. Near-black brand colors (PB `#111827`, WE `#212121`) fail contrast on dark
 canvas. Use `getDarkBrandColor()` for dark mode CTA backgrounds.
6. **Never claim a compliance percentage without evidence.** List every color pairing checked
 and its ratio. If you haven't computed ratios, say "not yet audited" instead of guessing.

Dark mode color reference (WCAG AA on `#1a1714` canvas):
- Primary text: `#f5f0eb` (13.2:1) ✓
- Secondary text: `#d4ccc4` (8.5:1) ✓
- Muted text: `#b8a99a` (5.5:1) ✓ (minimum for body)
- Subtle text: `#a09890` (4.5:1) ✓ (minimum, use sparingly)
- Decorative/disabled: `#8a827b` (3.5:1) — fails body text, okay for large text or UI components
- Links: `#7db8d4` (warm sky, 6.2:1) ✓
- Discount red: `#ff6b6b` (5.1:1) ✓ — never use `text-red-600` (#dc2626, 3.2:1) in dark mode

### Copysweep Protocol
When performing a copysweep or claiming all copy is "tone-matched":

1. **Check every page in at least 3 design exploration patinas** — one always-dark (experimental design mode or design mode),
 one warm (design mode or boutique design mode), one minimal (design mode or design mode). If copy looks
 generic in any of them, it's not wired to `copy resolver()`.

2. **Grep for the banned generic strings.** The copy lint test
 (`tests/e2e/patina-rendering.spec.js`) maintains a blocklist of default copy that
 should never appear in an design mode. Run `npx playwright test --grep "Copy Lint"`
 or manually search for: "Proceed to Checkout", "Save for Later", "Order Summary",
 "What's Covered", "Add Protection Plan", "Estimated Total".

3. **Check modals and flyouts** — every modal must use `tone resolver()` for font
 family and text casing, and `copy resolver()` for any user-facing text. Open each
 modal in an design mode and verify it doesn't look like a white box with system fonts.

4. **Check site chrome** — Masthead, UtilityBar, SiteFooter. These are visible on
 every page. "Search", "Account", "Cart", "Sign Up Now" must all adapt.

5. **Verify the copy tone is consistent** — if design mode says "DISCARD" on the cart
 page but "Remove" in a modal, the illusion is broken. Each patina's voice must be
 uniform across every surface.

6. **Update PATINA-COPY-INVENTORY.md** after every copysweep with any new or changed
 strings. The inventory is the source of truth for what each patina says.

### Patinasweep Protocol
When performing a patinasweep or claiming all patinas "work correctly":

1. **Load every patina and navigate the full flow** — cart → checkout → confirmation.
 Use `window.__PATINA.setSetting('stylingMode', patinaId)` for speed. Verify:
 - design mode components components render (not default CD/Patina rendering)
 - Background colors match the patina's palette
 - Typography uses the patina's font family
 - Dark mode toggle works (Ctrl+Shift+M)
 - Patina intro popup appears on first selection

2. **Check all 5 design mode components components per patina** — CartItemRow, OrderSummary,
 DeliveryGroup, ProductCarousel, DeliveryDetailCard. Each should look visually
 distinct from the default rendering.

3. **Open at least 3 modals per patina** — AddressBook, Payment, and one other.
 Verify `tone resolver()` is applied (font, casing, dark background).

4. **Test with at least 3 brands** — PB (dark primary), WS (red), WE (dark).
 Brand colors interact differently with each patina's palette.

5. **Check mobile viewport** — set Device Preview to mobile (375px). Verify no
 horizontal overflow, no text truncation, no broken layouts.

6. **Run the automated test matrix** — `node docs/tools/patina-matrix-tests.cjs --fast`
 for a smoke test, or the full 288-run matrix for comprehensive coverage.

### Prodsweep Protocol
When performing a prodsweep or claiming production modes haven't regressed:

1. **Test all 2 production modes** — Today, Patina. These are
 what the CTO sees first. design exploration work must never break them.

2. **Verify production modes don't show design exploration artifacts** — no patina-specific copy
 leaking through (copy resolver returns null for production modes), no design mode components components rendering, no design exploration CSS classes applied.

3. **Test the furniture checkout routing** — CD must always use
 standard checkout, never furniture checkout, regardless of cart contents.

4. **Check all 8 brands in each production mode** — switching brands should
 update colors, logos, fonts, and navigation. No brand should look broken
 in any production mode.

5. **Verify dark mode in Patina** — the most likely regression target. Toggle
 on, verify all text is readable, check 3 brands minimum.

6. **Run the copy lint test** — `npx playwright test --grep "Copy Lint"`. This
 only checks design exploration patinas, but verify production modes manually show default
 copy (not patina-specific overrides).

### Design System (DS)
`src/utils/ds.js` (~1,645 lines) exports `createDS(mode)` → object of Tailwind class strings.
41 modes: 2 production + 39 design exploration patinas.
- `mode='currentDesign'` (Today): flat, no rounded corners, no design mode
- `mode='trendy'`: design mode — rounded corners, design mode, hover effects (3rd-class, not production)
- `mode='patina'` Patina: flat but warm, polished, spacious — no rounded corners
- 38 design exploration modes: design mode, terminal design mode, boutique design mode, design mode, design mode, design mode, design mode, design mode,
 design mode, design mode, design mode, design mode, editorial design mode, design mode, design mode, design mode,
 design mode, design mode, design mode, design mode, design mode, design mode, design mode, adventure design mode,
 design mode, experimental design mode, design mode, seasonal design mode, plus 8 brand-expression patinas (PB, WS, WE, PBK,
 PBT, MG, RJ, GR). Each has design mode components in `src/layouts/` and patina-specific copy in
 `copy system.js`. See `docs/features/design exploration/` for details.
- Production modes (Today / Patina) toggle in Control Panel → Patina View Modes
- All 38 experimental modes toggle in Control Panel → design exploration section
- Use mode check to check if rounded corners / design mode are allowed
- Use `DS.isDesignMode`, `DS.isDesignMode`, `DS.isDesignMode`, `DS.is{Patina}` for mode-specific layout delegation
- All 38 design exploration patinas use **design mode components** — lazy-loaded alternate components in
 `src/layouts/` that replace standard rendering. See `docs/engineering/ARCHITECTURE.md`.

### Brand System
9 brands in `src/data/brands.js`. Each has: id, name, primaryColor, font (Google Fonts
stack), logoFont, logoSvg (SVG wordmark path).
- `getBrand(id)` auto-copies `primaryColor` to `uiColor` for all brands (unless a brand
 explicitly sets `uiColor` as an override). Components use `brand.uiColor` for headers,
 buttons, and flyout bars.
- Brand colors: PB = `#111827` (near-black), WS = `#E81818` (red), WE = `#212121`, etc.
- Brand SVG logos live in `public/images/logos/`. Favicons in `public/images/favicons/`.
- Navigation data (categories, sister brands, footer) in `src/data/navigation.js`.

---

## Key Architecture

### State Flow (all lives in App.jsx)
```
App.jsx (root)
 ├── settings {} ──────→ ControlPanel (reads/writes via onSettingChange)
 ├── flyout state ─────→ useFlyoutState (reducer, 28 fields)
 ├── flyout logic ─────→ useFlyoutLogic (trigger, navigate, resolve)
 ├── cart ──────────────→ useCart (cart builder items)
 ├── DS ────────────────→ createDS(mode) memoized, via PatinaContext
 ├── brand ─────────────→ getBrand(brandId), via PatinaContext
 ├── fontScale ────────→ useEffect on <html> root (brand.fontScale → rem scaling)
 ├── currentPage ──────→ 'cart' | 'checkout' | 'confirmation' | 'furnitureCheckout' | 'furnitureConfirmation' | 'masterCardList'
 ├── orderData ────────→ snapshot of order for confirmation page
 ├── payment ──────────→ selectedPayment, financingChoice, splitPayment state
 ├── shippingSpeed ────→ 'standard' | 'nextDay' (order-level)
 └── modals ───────────→ address/payment/gift/sign-in modal state
```

### Brand fontScale
Some brands (currently MG) set `fontScale` in `brands.js` to scale all text. Applied via
`useEffect` on `document.documentElement.style.fontSize` in App.jsx. All rem-based Tailwind
classes scale automatically. See "No Fixed Pixel Font Sizes" rule in Coding Rules.

### Dark Mode
Dark mode is available in Patina and design mode (opt-in via Ctrl+Shift+M toggle) and always
active in 9 always-dark design mode patinas (experimental design mode, boutique design mode, design mode, design mode, design mode, design mode,
design mode, design mode, experimental design mode). Uses runtime CSS injection via `<style>` tag inside wrapper classes
(`.patina-dark`, `.design mode-dark`, `.experimental design mode`, `.nice-city`, etc.). Patina dark palette:
page canvas `#1a1714`, card surfaces `#242120`, elevated `#2e2a27`, primary text `#f5f0eb`,
muted `#b8a99a`. `getDarkBrandColor(brandId)` in `ds.js` returns warm complementary colors
for dark surfaces (near-black brand colors like PB/WE become invisible on dark canvas).
Each brand has separate `ui` (borders, decorative) and `cta` (buttons, white text contrast)
dark colors.

### always-dark design mode Patina Checklist — MANDATORY
When creating or modifying an always-dark design mode patina (one that defaults to dark mode), **all
of the following must be true**. These are the exact issues that broke boutique design mode repeatedly
across multiple sessions:

1. **Layout component dark palettes use LIGHT text.** The dark palette `text`, `textMuted`,
 `price` must be light colors (#f5f0eb range) — never dark colors (#2d1b3e). Dark text on
 a dark surface is invisible. This is the #1 mistake. Verify: can you read the text against
 the dark card/glass/surface background?

2. **`darkModeCss.js` has selectors for the patina.** Every always-dark design mode patina needs its own
 selector block (e.g., `.nice-city-dark .text-gray-900 { color: ... }`) to override Tailwind
 utility classes in standard checkout components. Without this, `text-gray-900` stays black
 on dark backgrounds. Check: Patina has `.patina-dark`, design mode has `.design mode-dark` —
 your patina needs one too.

3. **The background transparency chain is unbroken** (gradient patinas only). Three layers set
 backgrounds that can block a CSS `::after` gradient:
 - `darkColors.pageBg` in ds.js → used by `SiteChrome.jsx` inline style
 - `bg-gray-50` on the outer wrapper in `App.jsx` → Tailwind class on a parent element
 - `DS.page.bgColor` → used by `CheckoutPage.jsx` and `FurnitureCheckoutPage.jsx`
 ALL THREE must be `'transparent'` for gradient-based patinas. A solid color at any layer
 covers the gradient completely. This broke boutique design mode 4+ times across sessions because a
 different layer was opaque each time.

4. **`SiteChrome.jsx` light mode background is transparent** (gradient patinas only). The light
 mode hardcodes `backgroundColor: '#ffffff'` — gradient patinas need this overridden to
 `'transparent'` so the light gradient (`.nice-city::after`) is visible.

### Split Tender
Users can split across 2 cards via "+ Split across 2 cards" link. State: `splitPayment
{ enabled, secondCardId, secondCardAmount, secondCardGuest }`. Business rule: if either
card is a Key Rewards CBCC, the entire order earns at 5% Gold rate, qualifies for CBCC
free shipping (WS), and shows Gold promo banner. Auth ordering: CBCC/PLCC always authorized
last.

### Furniture Checkout Routing
In **any mode except Today** (i.e., Patina or any design mode), carts containing
any White Glove delivery items (`attributes.whiteGlove` or `attributes.delivery === 'whiteGlove'`)
automatically route to the **Furniture Checkout** (`FurnitureCheckoutPage.jsx`) instead
of the standard checkout. Today always uses the standard checkout regardless of cart
contents. This is inline — same SPA, same state — not a separate app. No toggle required.

The furniture checkout is a confidence-first funnel: wider spacing, rich delivery detail
cards, inline protection plans, dedicated order review section, and warm copy tone. It
shares all modals (address, payment, gift, SMS, legal) with the main app.

### Furniture Checkout Item Awareness
The Patina Furniture Checkout should be the most item-aware checkout funnel. Unlike
standard checkout which treats items generically, furniture checkout should leverage every
available item attribute to build buyer confidence. When adding new item attributes
(weight, dimensions, assembly time, room recommendations, care instructions, material),
always consider how Furniture Checkout could use that data — richer delivery cards,
smarter protection plan recommendations, fit/measurement guidance, care tips in order
review. This is a long-term architectural principle.

### How the Flyout Works
1. User loads a scenario (NLA, Backorder, Partial, or Worst Case)
2. Scenario populates `flyoutState.cartItems` with items that have `availability` fields
3. User clicks "Trigger Flyout" (disabled until cart is loaded)
4. `triggerFlyout()` snapshots unavailable items, groups by type, sets `showFlyout=true`
5. Flyout renders: GroupSummaryScreen → ItemDetailScreen → alternatives
6. User resolves each item (remove, swap, keep, reserve partial)
7. Flyout closes when all items resolved

### demoMode (Dev vs Demo)
Runtime toggle in the sidebar. When `demoMode=true`, the control panel shows a simplified
interface for demo presentations: scenario cards with descriptions, trigger/reset, and
4 key settings only.

### Business Rules

**Allstate Protection Plans** are available for eligible item categories regardless of
delivery type (both White Glove and Ship to Home):
- Furniture (sofa, dining table, bed frame, dresser, accent chair, bookcase)
- Lighting (lamp, chandelier)
- Rugs
- Electrics (WS-only: stand mixer, blender, espresso machine, food processor)

Protection plan pricing is ~11% of the item's effective unit price (sale price if on sale,
regular price otherwise — promos don't affect it), rounded to the nearest dollar.

Each brand has its own protection plan headline copy (see `PROTECTION_COPY` in
`CartItemRow.jsx`). Eligibility is determined by the item's `warrantyEligible` attribute
(builder items) or its `itemTypeId` against the `WARRANTY_ELIGIBLE_TYPES` set (scenario items).

### Shopping Cart Features (selected settings)

| Key | Default | Values | Purpose |
|-----|---------|--------|---------|
| `holidayMode` | `false` | bool | Holiday urgency + delivery cutoffs |
| `saleMode` | `false` | bool | Promotional sale banners |
| `donationWidget` | `false` | bool | Charity donation banner |
| `donationPlacement` | `'center'` | `'center'` `'sidebar'` `'checkout'` | Where donation appears |
| `promoViz` | `false` | bool | Inline promo messages on eligible cart items |
| `registryDisplay` | `'off'` | `'off'` `'badge'` `'grouped'` `'card'` | Gift registry treatment |
| `cartSortOrder` | `'added'` | `'added'` `'delivery'` | Item sort order |
| `savedForLaterDisplay` | `'rows'` | `'rows'` `'cards'` | Saved items layout |
| `shipmentConsolidation` | `false` | bool | Ship-together option for overlapping windows |
| `b2bSelectiveCheckout` | `false` | bool | B2B per-item checkout selection |
| `chatCart` | `true` | bool | Chat FAB on cart page |
| `chatCheckout` | `false` | bool | Chat FAB on standard checkout |
| `chatFurnitureCheckout` | `true` | bool | Chat FAB on furniture checkout |
| `chatConfirmation` | `false` | bool | Chat FAB on confirmation pages |

See USER-GUIDE.md for the full 92-setting reference.

---

## What's Done vs What's Remaining

### Completed (all phases)
- Core NLA/BO/Partial flyout flow end-to-end with all 4 scenario presets
- Full control panel (92 settings, brand-aware accordion, tooltips, FAB toggle, config export)
- Checkout page (flat cards, 1440px, proper typography hierarchy)
- Cart page with empty cart landing (Recently Viewed, Shop by Category, Recommendations)
- Full site chrome: UtilityBar, Masthead, PrimaryNav, CategoryNav, SiteFooter
- All modals: address book, payment, gift options, SMS, multi-ship, legal (T&C / Privacy)
- DS object with V2 styling toggle, adopted in all modals + flyout + checkout
- Onboarding walkthrough: modal, coach marks, finger pointer, pre-scenario default
- Real product images: ~16,000 on disk, ~16,440 registered across all 8 active brands (100% coverage)
- All 9 brand catalogs with proper SKUs, colors, fonts, logos, favicons, and navigation
- Dev tools: Screen ID badges, keyboard shortcuts, NLA Controls hidden panel
- Cart builder: custom mode + Quick Start with 42 presets in 4 sections (Quick Builds, Rooms, Unique Rooms, Events)
- Code splitting (14 lazy components), confirmation popovers, delivery grouping styles
- Easter eggs: Pineapple Explosion (Ctrl+Shift+P), Reticulating Splines (Ctrl+Shift+L), Dark Mode toggle (Ctrl+Shift+M)
- All flyout settings wired: carouselOverflow, selectionMode, unified CTA copy
- Save for Later on empty cart, donation widget with brand-specific charities
- Sale Mode + Holiday Mode promotional banners with delivery copy
- Gift Registry display modes (Off / Ribbon / Grouped / Card)
- Cart sort order toggle (added order vs delivery type)
- Brand-aware Control Panel styling (accordion headers, toggles use brand color)
- Personalization / monogramming system: 5 new item types, 3-step PersonalizationModal
 (Select Design → Edit Text + Color → Summary), 8 live web font designs, brand-aware
 color palettes, real PBK/PBT/MG product images
- Gift Card Modal: physical + eGift card detail editing, inline calendar date picker
- Order Confirmation page: shown after Place Order, delivery-grouped items, payment summary, "You May Also Like" sidebar
- Cart polish: per-item gift indicator checkbox, styled details boxes toggle, PB lilac action links
- CYODD (Choose Your Own Delivery Date): route-filtered calendar picker for WS perishable foods
- BOPIS Order scenario: brand-specific last-minute pickup items with dynamic carts
- PUNC (Pick Up Near Campus): PBT-exclusive campus pickup — 3-step flyout (college search → store → date), cart banner (sign-up + enrolled states), CYODD extension, Campus Move-In preset, full Patina/toneStyle integration
- Master Card List: comprehensive combo matrix — pulls all products from brand catalog, cycles 40 attribute combos (pricing × qty × flags × delivery types × WG), 50–300 cards per brand (lazy-loaded)
- Device Preview mode: mobile (375×812) and tablet (768×1024) device frames with single-column layout overrides
- Mobile responsiveness: all key pages degrade gracefully on narrow viewports (375px+) — responsive images, stacking layouts, hidden desktop-only chrome, no horizontal overflow
- Dark mode for Patina: full dark palette, runtime CSS injection, brand color adaptation via `getDarkBrandColor()`, all 20+ component files adapted
- Split payment (2 cards): secondary card modal, amount allocation, CBCC recognition across split tender
- Rush shipping (next-day): order-level eligibility check, blocker callouts, $27.50 surcharge, hidden when ineligible
- Financing choice card ($750+): earn 5% rewards vs 0% APR for 12 months
- CBCC free shipping: automatic for Key Rewards Visa on WS, promotional banner
- Guest checkout form parity: Today matches production PB layout
- Inline address cards with radio selection for signed-in users
- Sign-in modal: 7-screen state machine (email → password → forgot → code → magic link → new password)
- Checkout sign-in gate: modal or flyout with guest checkout option
- Furniture checkout: inline confidence-first UX with auto-routing from cart (Patina + White Glove items)
- Brand fontScale: `<html>` root font-size scaling for brands with older demographics (MG = 1.22×)
- Comprehensive catalog pricing audit across all 9 brands
- MobileLayoutContext: React context + `useMobileLayout()` hook replacing 120+ `isMobilePreview` prop drills
- CSS `.mobile-layout` class system: 25+ layout override rules, migrated to `@container` queries in v0.9.99.67
- A/B Address Book test: single default-address card + "Change >" link (Today alternative)
- Smart chat agent: FAQ knowledge base with 50+ topics, priority-weighted matching, rotating fallbacks
- Furniture checkout polish: "What's covered" inline/modal modes, B2B/associate support, Add New Address in modal
- Shipment consolidation: delivery groups with overlapping windows offer ship-together option
- B2B selective checkout: per-item checkboxes for partial order checkout
- Key Rewards phone enrollment widget in payment section
- Chat widget per-page toggles: cart, checkout, furniture checkout, confirmation
- Server error simulation: 500 crash recovery screen on Place Order
- Express checkout: Apple Pay + PayPal buttons in order summary
- Feature retrofit toggles: splitPayment, financingChoice, rushShipping now individually toggleable
- `prefers-reduced-motion` respected across all CSS and JS animations (WCAG 2.1 SS2.3.3)
- Address verification (AVS): close-match + not-found modals on address submit, with setting toggle
- Analytics panel: simulated Adobe `digitalData` object + event log for analytics team demos
- Payment error simulations: card declined, CVV mismatch, insufficient funds, session timeout
- External link confirmation modal for outbound navigation
- Credit card art: brand wordmark + randomized color palettes on saved card display
- design system framework: 38+ design exploration patinas with design mode components (~195 components), copy system (~12,917 lines), WCAG-compliant dark mode across all patinas
- experimental design mode patina: drum machine UI with transport controls, LED readouts, vinyl groove textures
- design mode patina: aged/oxidized aesthetic with always-dark design mode dark mode
- design mode patina: SVG illustration system (3-phase build), design exploration control panel integration
- seasonal design mode patina: spring/Easter seasonal theme
- 8 brand-expression patinas: per-brand styling overrides (PB, WS, WE, PBK, PBT, MG, RJ, GR)
- 5 specialty patinas: design mode, design mode, design mode, design mode, adventure design mode
- Memphis DC Pickup for eligible associates (v0.9.99.96)
- 900 brand headlines for production modes (v0.9.99.95)
- Velvet rope passphrase gate on index.html (v0.9.99.97)
- Real magic link email via Cloudflare Worker + Resend API (v0.9.99.101)
- Remove confirmation dialog in all 37 design exploration CartItemRows
- 5 optional template slots + ATELIER_MAP delegation for all patinas
- design mode SVG illustration library + 3-phase implementation
- Site Management Hypervisor — 4-phase build (v1.0.8.35–v1.0.8.38): content registry + override store, SM Panel with content browser/search/filters, headline curator with live preview, changeset workflow (Draft→Submit→Approve→Commit), role simulation (Editor/Approver), 8 SM components, SiteManagementContext provider
- PatinaContext — thin global context layer for DS + brand, SiteChrome subtree migrated (v1.0.8.44)

### Remaining / Nice-to-Have
1. **Brand-specific product images** — Some category gaps remain (mostly DM + secondary brands). See .claude/private/IMAGE-TRACKER.md.
2. **More room presets** or per-brand preset tuning
3. **Additional polish** — Ongoing as needed

See CHANGELOG.md for full version history.

---

## Claude Products Do Not Share Context

Claude chat, Claude Code, and Claude in an IDE co-pilot are separate silos. They have no
shared memory, no coordination, and no knowledge of what the others have done or agreed to.

**You are the integration layer.** A decision made in a Claude chat conversation does not
carry to Claude Code unless you bring it explicitly. Work done across two parallel Claude
Code sessions is not visible to either session without a shared artifact like `CLAUDE.md`
or `MEMORY.md`. A suggestion from a co-pilot is gone the moment the session ends unless
you capture it.

The same question asked across different Claude products may produce contradictory answers
with no way for any instance to know a conflict exists.

`CLAUDE.md` and `MEMORY.md` are the nearest thing to shared context — files that any
Claude instance can read to understand the project's current state. They require deliberate
maintenance. Context that isn't captured there doesn't exist for the next session.

---

## PR Workflow

Keep PRs small (1-3 files) so they're easy to review. One PR per fix or feature.

### ⚠️ MANDATORY: Always Work in the Worktree

**All work MUST happen in the worktree.** Never `cd` to the main repo directory
(`/Users/shiva/Desktop/patina`) to write files, run generators, or make changes.
The main repo directory is effectively **read-only** for Claude. The worktree is
your workspace; main only updates via merged PRs.

This rule exists because Claude repeatedly wrote files to the main repo instead of
the worktree, then got confused about which copy was current, which led to lost
work, duplicated files, and branch spaghetti. The fix is simple:

1. **Write files** → worktree only
2. **Run generators/scripts** → from the worktree
3. **Commit and push** → from the worktree
4. **Create PRs** → from the worktree
5. **Main updates** → only via merged PRs, never by direct writes

If you catch yourself typing `cd /Users/shiva/Desktop/patina &&` instead of using
the worktree path, **stop**. You are about to break things.

**Every PR gets a fresh branch.** Never continue committing on a branch whose PR was
already merged — squash-merges make the old branch's history diverge from main, causing
conflicts that are painful to untangle. The workflow:

1. `git fetch origin main`
2. `git checkout -b claude/<new-branch-name> origin/main` — **always start from main**
3. Make changes, commit, push with `-u`
4. `gh pr create ...`

### ⚠️ MANDATORY: Stale Branch Check Before EVERY Commit

**Before EVERY `git commit`, run this command FIRST — no exceptions:**
```bash
gh pr list --state merged --head $(git branch --show-current) --json number,state
```
If that returns a merged PR, **STOP IMMEDIATELY** — you are on a stale branch.
Do NOT commit. Do NOT push. Create a fresh branch from `origin/main`:
```bash
git fetch origin main
git checkout -b claude/<new-branch-name> origin/main
```
Then re-stage your changes on the new branch.

**This is the single most time-wasting mistake in this project.** Committing to a
merged branch forces the user to tell you to create a new PR, wastes a PR number,
and breaks the commit history. It has happened repeatedly despite this rule existing.
The fix is simple: run the check. Every. Single. Time.

**Never amend a commit after its PR has been merged.** If you forgot something (like
doc updates), make a new commit on a new branch instead.

Each PR should only contain the diff for that specific fix/feature.

**Documentation checklist — verify before every PR** (see full table in "Documentation Is
Part of Every Change" above):
- [ ] `CHANGELOG.md` — entry added for the version bump
- [ ] `docs/engineering/DEV-GUIDE.md` — updated if architecture, components, hooks, data, or conventions changed
- [ ] `docs/engineering/DEV-GUIDE.md` Component Registry — "Last Modified" version updated for every file touched
- [ ] `USER-GUIDE.md` — updated if any user-facing feature, setting, or UI changed
- [ ] `docs/reference/UI-COMPONENT-INVENTORY.md` — updated if component capabilities or behavior changed
- [ ] `docs/ux/COPY-INVENTORY.md` — updated if user-facing copy changed
- [ ] `docs/reference/BUSINESS-RULES.md` — updated if business logic or policy changed
- [ ] `docs/reference/GLOSSARY.md` — updated if new terms introduced
- [ ] `docs/engineering/ACCESSIBILITY.md` — updated if accessibility features, ARIA, or focus management changed
- [ ] `docs/reference/SCREEN-IDS.md` — updated if screen ID badges added or renamed
- [ ] `src/data/chatFaq.js` — updated if any user-facing feature, setting, or flow changed
- [ ] `tests/helpers/patina.js` — updated if new patina added, persona added, or test helper API changed
- [ ] `CLAUDE.md` — updated if project structure, rules, or architecture changed

---

## Deployment

```bash
# Local dev
npm run dev

# Deploy (auto via GitHub Actions on push to main)
git add . && git commit -m "v0.X.X.X — description" && git push
```

**GitHub:** `shiva-harris/patina`
**Pages URL:** https://shiva-harris.github.io/patina/
**Base path:** `/patina/` (configured in vite.config.js)

---

## Files to Read First

1. **This file** (CLAUDE.md) — overview, rules, and architecture
2. **CHANGELOG.md** — every version with what/why/root-cause
3. **docs/engineering/DEV-GUIDE.md** — architecture, component map, hooks, data layer, conventions
4. **USER-GUIDE.md** — end-user guide: features, settings, workflows
5. **docs/reference/BUSINESS-RULES.md** — every business rule, constraint, and pricing/shipping table
6. **docs/reference/GLOSSARY.md** — checkout terms, acronyms, and abbreviations
7. **docs/why-patina/VALUE-PROP.md** — stakeholder value proposition: what Patina has surfaced
8. **docs/ux/PERSONAS.md** — 16 named user personas with backstories, sign-in emails, and test scenarios
9. **CONTROL-PANEL.md** — complete settings reference: every toggle, radio, and slider with values and defaults
10. **docs/why-patina/PRODUCT-PRINCIPLES.md** — design philosophy and UX principles that guide decisions
11. **docs/engineering/ARCHITECTURE.md** — technical architecture deep-dive: state flow, rendering, data pipeline
12. **docs/engineering/ENGINEERING.md** — engineering practices, quality standards, and discipline expectations
