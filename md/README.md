# Patina — WSI Checkout Decision Environment

> Created: 2026-02-26 | Last updated: 2026-03-30 | v1.0.8.12

**pa · ti · na** — a warmth and richness of character that develops through use, care, and the passage of time.

> **First time here?** See the **[Setup Guide](SETUP.md)** — assumes zero technical
> experience. Best viewed on [GitHub](https://github.com/shiva-harris/patina/blob/main/SETUP.md)
> where markdown renders properly.

A working checkout simulator for all 9 Williams-Sonoma Inc. brands. Every screen
from cart through order confirmation — with 16,440 real product images, 40 visual
modes, 88 configurable settings, and enough fidelity that people forget they are
looking at a decision environment. React + Vite, no backend, no real transactions. A design
and decision tool.

**Live:** [shiva-harris.github.io/patina](https://shiva-harris.github.io/patina/)

---

## Quick Start

```bash
npm install
npm run dev       # http://localhost:5173
npm run build     # Production build → ./dist
```

Deploys automatically to GitHub Pages on push to `main`.

---

## What It Does

### Cart Builder
40 item types across 9 brands. 42 preset carts (rooms, events, edge cases) or
full custom mode with per-item attribute control. Switch brands mid-build and
the catalog, images, and pricing follow.

### Shopping Cart
Delivery-grouped items (Ship to Home, White Glove, BOPIS, Doorstep, Perishable),
sticky order summary with zone-aware shipping rates from real WSI tables, promo
codes, Allstate protection plans, Save for Later, Share Cart (real link + email
via Cloudflare Worker), donation widget, and product recommendation carousels.
Full site chrome on every page: utility bar, masthead, dual nav, sign-in banner,
5-column footer.

### Sign-In
7-screen authentication flow: email lookup, password, account creation,
forgot-password (6-digit code or magic link with real email delivery via Resend),
and Google/Apple social sign-in. Modal or flyout presentation. All simulated —
any email works.

### Checkout
100-address book, saved payment cards with branded credit card art, gift options,
SMS toggles, multi-ship, split payment with CBCC recognition, Key Rewards
enrollment, and address verification (AVS close-match + not-found). CYODD
calendar for WS perishables. Express checkout (Apple Pay + PayPal). Payment error
simulations (declined, CVV mismatch, insufficient funds, session timeout).

### Furniture Checkout
Carts with White Glove items in Patina or Atelier modes auto-route to a
dedicated confidence-first checkout: wider spacing, rich delivery detail cards
with scheduling windows, inline protection plans, and warm copy. The most
item-aware funnel in the system.

### Order Confirmation
Delivery-grouped order summary, payment details, cross-sell recommendations.
Preview Email renders a brand-styled confirmation email mockup. Server error
simulation (500 crash recovery screen).

### Inventory Resolution Flyout
Four scenarios demonstrate how checkout handles stock problems:
- **NLA** — out of stock, swap or remove
- **Backorder** — revised delivery, keep or swap
- **Partial** — limited quantity available
- **Worst Case** — all three in one cart

Grouped and individual views with alternative product suggestions.

### 41-Mode Design System
Two production modes and 38 experimental Atelier patinas, each with its own
visual identity, typography, copy voice, and layout components:

- **Today** — flat, sharp, production-baseline
- **Patina** — warm, spacious, premium — the thesis statement

Atelier patinas range from editorial (Galleria, Broadsheet) to speculative
(Neon, Wasteland, TR-808). Each patina overrides up to 9 layout slot components,
injects patina-specific copy via `getPatinaCopy()`, and adapts every surface —
modals, flyouts, error states — to its visual identity. Dark mode supported
across all modes. ~195 layout components total.

### Control Panel
92 settings across brand selection, styling mode, cart features, checkout
options, payment behavior, error simulation, Atelier patinas, and dev tools.
A simplified demo mode strips it to 4 settings for stakeholder presentations.

### More
- **Personalization** — 5 item types, 3-step editor, brand-aware palettes
- **Device Preview** — mobile (375px) and tablet (768px) frames on desktop
- **Analytics Panel** — simulated Adobe `digitalData` object + event log
- **Chat Widget** — FAQ knowledge base with 120 topics, per-page toggles
- **17 Test Personas** — named users with backstories, rewards tiers, payment cards
- **Cinematic Intro** — first-visit keynote overlay
- **Master Card List** — 50-300 cards per brand cycling all attribute combos

---

## Tech Stack

- **React 18** + **Vite 6** (3 dependencies, 8 dev dependencies)
- **Tailwind CSS v4**
- **Lucide React** icons
- No router. No state library. Single-page app, `useReducer` + `useState` + React Context.

---

## Project Structure

```
src/
├── App.jsx                        # Root: all state, settings, modal wiring
├── components/
│   ├── cart-builder/              # Cart composer (Quick Start + Custom)
│   ├── cart-page/                 # Shopping Cart + item rows + order summary
│   ├── checkout/                  # Checkout + confirmation + 15 modals
│   ├── controls/                  # Sidebar control panel (dev + demo)
│   ├── dev/                       # Master Card List, Screen ID, Analytics, Split Screen
│   ├── easter-eggs/               # Pineapple Explosion + Reticulating Splines
│   ├── flyout/                    # NLA/XBO inventory resolution
│   ├── layout/                    # Site chrome (masthead, nav, sign-in, footer)
│   ├── onboarding/                # Walkthrough modal + coach marks + cinematic intro
│   ├── shared/                    # External link modal, loading spinner
│   └── icons/                     # Custom SVG icon components
├── furniture/                     # Furniture checkout (6 components)
├── layouts/                       # Atelier layout slots (~195 components, 38 patinas)
├── contexts/                      # MobileLayoutContext
├── data/                          # Brands, catalogs, scenarios, shipping, copy, presets
├── hooks/                         # useCart, useFlyoutState, useFlyoutLogic, useFocusTrap
├── utils/                         # Design system, pricing, eligibility, dark mode, analytics
└── styles/                        # Tailwind + custom CSS
```

---

## Documentation

Patina ships with ~30 docs. Here is where things live.

**Getting Started**

| File | What it covers |
|------|----------------|
| [SETUP.md](SETUP.md) | Zero-to-running in 5 minutes |
| [USER-GUIDE.md](USER-GUIDE.md) | Features, settings, workflows |
| [CONTROL-PANEL.md](CONTROL-PANEL.md) | All 92 settings with values and defaults |
| [CART-BUILDER.md](CART-BUILDER.md) | Presets, custom mode, tips |
| [TEST-DATA.md](TEST-DATA.md) | Test credentials and input reference |
| [CHANGELOG.md](CHANGELOG.md) | Every version, what changed, why |

**Engineering**

| File | What it covers |
|------|----------------|
| [DEV-GUIDE.md](docs/engineering/DEV-GUIDE.md) | Component registry, state, data layer, conventions |
| [ARCHITECTURE.md](docs/engineering/ARCHITECTURE.md) | Technical deep-dive: state flow, rendering, data pipeline |
| [ENGINEERING.md](docs/engineering/ENGINEERING.md) | Practices, quality standards, discipline |
| [ACCESSIBILITY.md](docs/engineering/ACCESSIBILITY.md) | WCAG 2.1 AA compliance and criterion map |
| [DARK-MODE-AND-LIGHT-MODE.md](docs/engineering/DARK-MODE-AND-LIGHT-MODE.md) | Dark/light mode implementation |

**Reference**

| File | What it covers |
|------|----------------|
| [BUSINESS-RULES.md](docs/reference/BUSINESS-RULES.md) | 37 sections, 180+ real WSI business rules |
| [GLOSSARY.md](docs/reference/GLOSSARY.md) | 161 checkout terms, acronyms, abbreviations |
| [UI-COMPONENT-INVENTORY.md](docs/reference/UI-COMPONENT-INVENTORY.md) | 71 components with capabilities and behavior |
| [USER-FLOWS.md](docs/reference/USER-FLOWS.md) | 162 user flows: guest, signed-in, B2B, associate |
| [EVERY-FLOWCHART.md](docs/reference/EVERY-FLOWCHART.md) | Mermaid diagrams for every checkout path |
| [PATINA-API.md](docs/reference/PATINA-API.md) | Dev API reference (`window.__PATINA`) |
| [DETAILED-REQUIREMENTS.md](docs/reference/DETAILED-REQUIREMENTS.md) | Comprehensive WSI checkout requirements |
| [SCREEN-IDS.md](docs/reference/SCREEN-IDS.md) | Screen ID registry for every page and modal |
| [USABILITY.md](docs/reference/USABILITY.md) | Usability analysis and heuristics |

**Strategy**

| File | What it covers |
|------|----------------|
| [VALUE-PROP.md](docs/why-patina/VALUE-PROP.md) | What Patina demonstrates and why it matters |
| [PATINA-BUSINESS-CASE.md](docs/why-patina/PATINA-BUSINESS-CASE.md) | Design philosophy and strategic case |
| [TECHNICAL-STRATEGY.md](docs/why-patina/TECHNICAL-STRATEGY.md) | Technology strategy and production implications |
| [PRODUCT-PRINCIPLES.md](docs/why-patina/PRODUCT-PRINCIPLES.md) | 22 product design principles |
| [PATINA-AS-PLATFORM.md](docs/why-patina/PATINA-AS-PLATFORM.md) | Platform vision beyond checkout |
| [LESSONS-LEARNED.md](docs/why-patina/LESSONS-LEARNED.md) | What worked, what surprised us |

**UX**

| File | What it covers |
|------|----------------|
| [COPY-INVENTORY.md](docs/ux/COPY-INVENTORY.md) | User-facing copy catalog for voice audit |
| [DESIGN-GUIDELINES.md](docs/ux/DESIGN-GUIDELINES.md) | Visual rules, UX principles, brand constraints |
| [PERSONAS.md](docs/ux/PERSONAS.md) | 17 named personas with backstories and test data |
| [DESIGN-SYSTEM.md](docs/ux/DESIGN-SYSTEM.md) | Mode-aware token layer reference |
