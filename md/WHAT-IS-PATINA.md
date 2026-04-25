# What Is Patina?


> Created: 2026-03-26 | Last updated: 2026-03-29 | v1.0.7.5

**Patina is a checkout design environment for Williams-Sonoma.**

It lets you see, compare, and validate checkout experiences across all nine WSI brands
without touching production. Think of it the way a flight simulator works for aviation:
you can test every scenario, every condition, every configuration, and the only thing
at risk is your assumptions.

![Patina checkout — Pottery Barn, full fidelity](docs/screenshots/ds-patina-light-checkout-top.png)

---

## One Environment, Many Capabilities

Patina is hard to describe in a single word because it genuinely does many things. But
every capability serves a single purpose: **helping WSI make better decisions about
checkout, faster.**

| Capability | What it does |
|---|---|
| **Checkout Decision Environment** | Renders the full checkout across 9 brands with 16,000+ real product images, real pricing, and real business rules. Stakeholders interact with it and forget they're in a decision environment. |
| **Design System** | Three complete design modes (Today, Patina) built on a shared token layer. One toggle, same components, completely different feel. |
| **Brand System** | Every WSI brand rendered with correct colors, typography, logos, navigation, and product catalogs. Switch brands instantly. |
| **Decision Tool** | 92 live-switchable settings let you compare approaches side by side: delivery grouping, promo treatments, registry displays, checkout flows. No waiting for a build. |
| **Experimentation Tool** | Atelier mode with 38 patinas for rapid visual exploration. See what checkout looks like as a newspaper, a leather journal, a neon marquee, a cast iron skillet. |
| **Knowledge Base** | 180+ codified business rules, 17 named user personas, 144 user flows, a glossary of 120 checkout terms. The institutional knowledge that usually lives in people's heads, written down. |
| **Document Repository** | 66+ markdown documents with an auto-synced portal. Architecture, requirements, accessibility compliance, copy inventories, design guidelines. |

![Three design modes: Today and Patina](docs/screenshots/ds-current-design-checkout-top.png)

---

## Why "Environment"?

A mockup shows you one thing. An environment lets you explore.

Patina doesn't just show a checkout redesign. It lets you switch between brands,
toggle settings, load edge-case scenarios, preview on mobile devices, compare design
modes, and validate business rules, all without leaving the browser. The 92-setting
control panel is the cockpit. The simulator is the runway. The documentation is the
flight manual.

![Control Panel — 88 live settings for instant configuration](docs/screenshots/feature-control-panel-dev.png)

---

## What You Can Do With It

**Validate a design direction** — Switch between Today and Patina modes
to see the same checkout rendered three different ways. Debate with real pixels, not
slide decks.

**Stress-test edge cases** — Load a cart with NLA items, backorders, gift cards, monogrammed
products, white-glove furniture, and BOPIS pickups. Watch the checkout handle all of it
gracefully, or discover where it breaks.

![NLA flyout — guiding customers through unavailable items](docs/screenshots/flyout-nla.png)

**Explore brand fidelity** — Does Williams-Sonoma red work for error states? Does West Elm's
minimalism survive a complex multi-ship order? Does Pottery Barn Kids feel trustworthy
for a $3,000 nursery? See it, don't guess.

![Brand checkout — Williams-Sonoma, West Elm, Pottery Barn](docs/screenshots/brand-checkout-williams-sonoma.png)

**Test on every device** — Device Preview mode renders the checkout in a phone or tablet
frame at actual pixel dimensions. No separate mobile build, no "imagine it smaller."

![Mobile and tablet preview](docs/screenshots/mobile-checkout.png)

**Build conviction with stakeholders** — Patina is its own demo. Load a scenario, pick a
brand, walk through the flow. The fidelity does the persuading.

---

## The Name

Patina is what happens when quality meets time. A well-worn leather bag. A kitchen table
with decades of dinner parties in its grain. A copper pot that deepens with every use.

Checkout should feel like that: warm, refined, and built to last. Not disposable. Not
generic. Not an afterthought.

The name is the aspiration.

---

## Quick Facts

| | |
|---|---|
| **Brands** | 9 (Pottery Barn, Williams-Sonoma, West Elm, PB Kids, PB Teen, Mark and Graham, Rejuvenation, GreenRow, Dormify) |
| **Product images** | 16,000+ real photos |
| **Business rules** | 180+ codified across 37 sections |
| **Design modes** | 2 production modes + 38 Atelier patinas |
| **User personas** | 17 named, with backstories and test credentials |
| **Settings** | 92 live-switchable |
| **Documents** | 66+ with auto-synced portal |
| **Accessibility** | WCAG 2.1 AA compliant |
| **Backend required** | None. Runs entirely client-side. |
| **Tech** | React 18 + Vite 6 + Tailwind CSS v4 |

---

> *Patina is a checkout design environment. Everything else is detail.*
