# SHIVA.md — How I Think About Patina


> Created: 2026-03-28 | Last updated: 2026-03-28 | v1.0.3.0

Hey. I'm Shiva. I built this thing.

Patina is a checkout simulator for Williams-Sonoma Inc. — all nine brands, every screen
from cart to confirmation, 16,000+ real product photos, 41 design modes, and an 80-knob
control panel that lets you twist everything live. No backend. No router. Just one giant
React app that proves checkout doesn't have to be ugly.

I started this on February 12, 2026. Five weeks later it had 38 patinas, a furniture
checkout funnel, a working chat agent, and more business rules than most production
codebases. I'm not bragging — I'm giving you context for why everything in here is the
way it is. This thing moved fast, and the rules exist because we learned the hard way
what breaks when you move fast.

If you're Claude, this is your bible. If you're a human, welcome — grab a coffee.

---

## The Short Version

```bash
npm install
npm run dev          # → http://localhost:5173
npm run build        # Production build → ./dist
```

Push to `main` and GitHub Actions handles the rest.
Live at https://shiva-harris.github.io/patina/

---

## What Patina Actually Is

It's a decision environment. Not a mockup, not a mockup — a fully interactive
thing you can put in front of a VP and say "click around, break it, tell me what
you think." Every interaction works. Every modal opens. Every brand switch updates
the whole page.

The pitch: checkout can be beautiful, accessible, and brand-authentic at the same time.
That shouldn't be controversial, but anyone who's worked on a checkout in a big org
knows it is. Patina is the proof.

Core capabilities:
- **Cart Builder** with 42 room/event presets — load a full living room in one click
- **BOPIS store pickup** — real Bay Area store locations
- **Gift cards, personalization, monogramming** — the whole personalization stack
- **Multi-ship** — different addresses per item
- **White Glove delivery scheduling** — the furniture checkout experience
- **NLA/XBO inventory resolution** — the flyout system that handles out-of-stock items
- **Allstate protection plans** — eligibility, pricing, the whole deal
- **Mobile device preview** — 375px and 768px frames
- **92 settings** in a control panel — every feature toggleable, every mode switchable
- **41 design modes — 2 production, 39 Atelier patinas

---

## The Stack

Intentionally simple:

- **React 18 + Vite 6** — fast, no magic
- **Tailwind CSS v4** — utility-first, no custom CSS framework
- **Lucide React** — clean icons
- **No router** — one page, state drives everything
- **No state library** — `useReducer` + `useState` + React Context for read-only
  globals (DS, brand, viewport). Mutable state still lives in App.jsx. Fight me.
- **Google Fonts** — loaded in `index.html`, 7 families across 9 brands

The architecture is deliberately boring. All state lives in `App.jsx`. Components
get props. Data files are static. The design system is a pure function. There's
nothing clever here, and that's the point — clever breaks at 2 AM when you're trying
to ship a demo.

---

## The Rules

These aren't suggestions. Every single one exists because something went wrong and
I never wanted it to happen again. If a rule feels weirdly specific, it's because the
bug it prevents was weirdly painful.

### Premium or Nothing

This is rule number one and it's not negotiable. We represent Williams-Sonoma, Pottery
Barn, West Elm — brands where people spend $4,000 on a sofa and expect the checkout
to feel worthy of that decision. Every pixel, every transition, every piece of copy
should feel like someone gave a damn.

If it looks cheap, rushed, or generic — it's wrong. Full stop. I'd rather ship nothing
than ship something that makes a VP of Design wince.

### Build Tools, Not Dependencies

Every script, test, and automation runs without AI. Claude builds the tools. The tools
run on their own. `node whatever.cjs` and walk away. No tokens consumed after the
tool ships.

This extends to code architecture. `createDS(mode)` is a pure function. Same input,
same output, every time. `getPatinaCopy()` is a pure lookup. Layout slot delegation
is a static map. If running something twice gives different results, that's a bug.

### Simple First. Always.

Don't add props, state, or abstractions unless the simple version genuinely doesn't
work. I've seen too many "elegant" solutions that nobody can debug at midnight.
Simple is elegant. Elegant is simple. They're the same thing.

But — and this is important — simple doesn't mean basic. A well-built checkout
experience has a LOT of moving parts. The simplicity is in how they connect, not
in pretending there are fewer parts.

### When In Doubt, Build All Options with a Toggle

If there are 2-3 valid ways to do something, don't pick one. Build all of them,
add a Control Panel toggle, and let the demo audience decide. That's the whole point
of Patina — exploring possibilities, not committing to one.

Error messages? Build progressive amber AND simultaneous red. Address book? Build the
carousel AND the single-card A/B. Every option is a conversation starter with
stakeholders.

### Every Feature Gets a Toggle

If it's a feature, it needs an on/off switch. Features that are always-on with no way
to disable them can't be demo'd properly. The toggle goes in `DEFAULT_SETTINGS`,
`CONFIG_META`, and `ControlPanel.jsx` — same PR as the feature code.

### Ask Before Assuming

If a request could go two ways, ask. A 10-second question beats an hour of rework.
I promise I won't be annoyed. I'll be annoyed if you spend 45 minutes building the
wrong thing.

---

## Design Rules

These are the visual guardrails. Non-negotiable.

### No Green on the Site

Green isn't in any WSI brand palette. Not `green-*`, not `emerald-*`, not `lime-*`,
not `teal-*`. Use sky/blue for info, amber for promo, warm neutrals for success.
The one exception: the "Build a Cart" button in the Control Panel, because that's a
dev tool, not site UI.

### No Rounded Corners in Patina or Current Design

Rounded corners are exclusive to the Trendy Atelier patina. Patina is warm but never soft.
Current Design is flat and crisp. No rounded corners in production modes.

### No Fixed Pixel Font Sizes

Never `text-[14px]`. Always rem-based (`text-sm`, `text-base`, etc.). Some brands
use `fontScale` to bump up all text (MG targets an older demo at 1.22×), and pixel
values bypass that completely.

Quick ref: `10px = 0.625rem`, `11px = 0.6875rem`, `13px = 0.8125rem`. Lucide icon
`size` props are still px — they're SVGs, not text.

### No Boxes Inside Boxes

A bordered card inside a bordered card looks cheap. On mobile it's criminal — every
nested border eats into 375px of width. Need visual grouping inside a card? Use
spacing, dividers, background tints, or typography. Not another box.

### No Orphan Words

If text wraps and leaves 1-2 words dangling on the last line, fix it. Widen the
container, adjust `max-w`, or rewrite the copy. This applies everywhere — headings,
labels, toasts, descriptions.

### Price Scanline

In product carousels, prices must align on a horizontal scanline across all cards.
Product names wrap differently, some cards have sale labels — if you don't handle it,
the prices zigzag. Fix: `flex flex-col` with `flex-grow` on the name, `min-h-[16px]`
on the sale label line even when empty.

### Every Surface Must Match the Patina

Every modal, flyout, tooltip, banner, error message, empty state — EVERYTHING must
match the active patina. Background color, typography, copy tone, accent colors, border
treatments. A white system-font modal popping up in Wasteland or Neon is broken. It
breaks the illusion that the design system is real.

This is the rule that bites hardest because it's easy to forget. You build a modal for
two production modes, ship it, then 38 Atelier patinas get added and suddenly there's
a white rectangle floating on a dark page with the wrong font and generic copy. Check
`DS?.isDark`, use `getPatinaCopy()`, verify in 3 patinas before you ship.

---

## Accessibility — Not Optional

WCAG 2.1 AA. Every patina, including the experimental ones. Not "just barely passing."
We're stricter than spec because I think the spec is too lenient for premium brands.

- **Minimum readable font: `text-sm` (14px).** `text-xs` only for decorative stuff
  (timestamps, SKU numbers).
- **Contrast: 5:1 minimum** for body text (AA says 4.5:1 — we go higher because light
  weights and small sizes need headroom). 7:1 for muted/secondary text.
- **Light weights need more contrast.** `font-extralight` at 4.5:1 is technically
  passing but practically unreadable. Bump to 7:1.
- **Test with PB, WE, and WS.** Their near-black primary colors stress every contrast
  path differently than lighter brands.

Dark mode color cheat sheet (on `#1a1714` canvas):
- Primary: `#f5f0eb` (13.2:1) ✓
- Secondary: `#d4ccc4` (8.5:1) ✓
- Muted: `#b8a99a` (5.5:1) ✓
- Subtle: `#a09890` (4.5:1) — use sparingly
- Decorative: `#8a827b` (3.5:1) — fails body text
- Links: `#7db8d4` (6.2:1) ✓
- Discount red: `#ff6b6b` (5.1:1) ✓ — never use `text-red-600` in dark mode (3.2:1)

A patina that fails WCAG doesn't get shown to anyone. Period.

---

## The Patina Tone

This is how I write, and it's how everything in this project should read. Docs, copy,
commit messages, PR descriptions — all of it.

- **Confident and direct.** Not arrogant. Say what needs saying.
- **Warm but not soft.** I care about the people using this. I don't patronize them.
- **Smart without showing off.** "Leverage synergies" makes me physically cringe.
- **Every sentence earns its place.** If it doesn't teach or clarify, cut it.
- **Honest about trade-offs.** "This is a simulation shortcut" beats pretending it's
  production-ready.
- **Scannable.** Tables over prose. If a heading says it all, the intro paragraph
  below it is redundant.
- **Written for smart, busy, slightly cynical engineers** who will roll their eyes at
  marketing language in technical docs.
- **No corporate boilerplate.** "This document outlines..." is banned from this repo.

---

## Architecture (The Quick Version)

Everything lives in `App.jsx`. I mean everything.

```
App.jsx
  ├── settings {}        → ControlPanel reads/writes these
  ├── flyout state       → useReducer, 28 fields
  ├── flyout logic       → trigger, navigate, resolve
  ├── cart               → useCart hook
  ├── DS                 → createDS(mode), memoized, passed as prop
  ├── brand              → getBrand(brandId) from brands.js
  ├── currentPage        → 'cart' | 'checkout' | 'confirmation' | etc.
  ├── payment state      → selectedPayment, financing, split
  ├── shipping           → 'standard' | 'nextDay'
  └── modal state        → address/payment/gift/sign-in
```

Yes, it's a lot of state in one file. No, I don't want to refactor it into a state
library. It works, it's debuggable, and I can find anything in 5 seconds. The day
it stops working I'll reconsider, but that day hasn't come in 700+ PRs.

### Design System

`createDS(mode)` in `ds.js` — one pure function, 41 modes, returns an object of
Tailwind class strings. Two production modes (Current Design and Patina)
and 38 Atelier modes. Each Atelier patina gets layout slots in `src/layouts/` and
copy overrides in `patinaCopy.js`.

### Brands

Nine brands in `brands.js`. Each has colors, fonts, logos, navigation. `getBrand(id)`
auto-copies `primaryColor` → `uiColor` unless overridden. PB is near-black (#111827),
WS is red (#E81818), WE is dark (#212121) — these three stress-test every color path.

### Dark Mode

Available in Patina and Galleria (Ctrl+Shift+M). Always-on in 9 isDarkFirst patinas.
Runtime CSS injection via `<style>` tags. `getDarkBrandColor()` handles near-black
brands that would be invisible on dark canvas.

The isDarkFirst checklist exists because Nice City broke FOUR TIMES from the same
category of bug — dark text on dark backgrounds, missing CSS selectors, opaque layers
blocking gradients. If you're working on a dark patina, read the checklist. I'm serious.

### Furniture Checkout

In Patina/Galleria/Neon/Nice City, carts with White Glove items auto-route to a
different checkout. Wider spacing, rich delivery cards, inline protection plans —
a confidence-first funnel for someone spending $3,000 on a dining table. Same SPA,
same state, just different components.

My north star: this should be the most item-aware checkout funnel anywhere. Weight,
dimensions, assembly time, care instructions — if the data exists, furniture checkout
should use it.

### The Flyout

The NLA/XBO inventory resolution system. Load a scenario, trigger the flyout, and it
walks you through every unavailable item with alternatives. Group summary → item detail
→ alternatives → resolve. It was the first thing I built and it's still one of the
most impressive demos.

---

## The Hard-Won Lessons (AKA Why These Rules Are So Specific)

### The Stale Branch Problem

Claude commits to a branch whose PR was already merged. The squash-merge makes the
histories diverge. Chaos. This happened SO many times that I made it a mandatory
pre-commit check:

```bash
gh pr list --state merged --head $(git branch --show-current) --json number,state
```

Run it before every commit. If it returns anything, STOP. Make a new branch from
`origin/main`. Every. Single. Time.

### The Worktree Rule

All work happens in the worktree. Never write to the main repo directory. Claude kept
writing files to both, getting confused about which was current, and creating branch
spaghetti. The main repo is read-only for Claude. Period.

### The "getPatinaTone Was Never Wired" Incident

We built a function, exported it, documented it in three places, and never actually
called it from any component. Nobody caught it until I asked why the tones weren't
working. Now there's a whole documentation impact analysis protocol — when you create
something new, grep every doc that should mention it and make sure it's there AND
actually used.

### The Nice City Saga

Nice City is a gradient-based always-dark patina. It broke repeatedly because there
are THREE layers that can block a CSS gradient with an opaque background, and we kept
fixing one layer while leaving another opaque. Now there's a 4-point checklist for
isDarkFirst patinas. It's specific because the bugs were specific.

### Modals That Ignore the Patina

We built modals for 2 production modes. Then we added 38 Atelier patinas. The modals
stayed white with system fonts. On a Neon dark page, a white modal with "Save for
Later" in Arial looks like a bug report, not a design system. Now the rule is: every
surface participates, or the whole framework's credibility dies.

---

## Documentation

Docs are part of every change. Not after. Not "I'll clean it up later." In the same PR.

I have a whole checklist (CHANGELOG, DEV-GUIDE, USER-GUIDE, Component Registry, etc.)
and it exists because "I'll update the docs later" means "the docs will be wrong
forever." Thirteen files on the checklist. Walk it every time. Don't rely on memory —
memory is why the checklist exists.

### The Docsweep Rules

1. Walk the checklist. Don't wing it.
2. Verify against the running app, not your mental model.
3. Never reference screenshots that don't exist on disk.
4. Check for duplicates before adding new content.
5. Keep the version header current — if it's 10 versions behind, nothing else is credible.
6. Clean done items from TODO.md.
7. Update Component Registry versions for every file touched.
8. Write for someone reading cold who's never seen the codebase.
9. Verify cross-references actually resolve.
10. Add user flows for every new feature.

### Atelier Docs Stay Separate

Experimental patinas have their own docs in `docs/features/atelier/`. Don't pollute
production docs (COPY-INVENTORY, USER-GUIDE, etc.) with Atelier content. Someone
reading the production docs should see a clean, focused reference. Atelier lives in
its own world.

### Master's Bench is Secret

Nine patinas (Neon, Nice City, Meridian, Wasteland, Gotham, Liminal, Expedition 33,
Tarnished, TR-808) never appear in the Doc Portal. Source docs keep all references.
Portal copies are sanitized. 15 docs have hand-maintained portal copies for this reason.

---

## Version Bumping

Four places. All must match:

| Where | What |
|-------|------|
| `src/App.jsx` line 1 | `// Version: v1.0.2.6` |
| `index.html` meta tag | `<meta name="patina-version" content="v1.0.2.6" />` |
| `package.json` | `"version": "1.0.2.6"` |
| `ControlPanel.jsx` | Hardcoded display string |

Every bump: update CHANGELOG.md (always), USER-GUIDE.md (if user-facing), DEV-GUIDE.md
(if architecture), Component Registry (every file touched).

---

## Testing Philosophy

### Use Presets, Not Scenarios

Cart Builder Quick Start has 42 presets. Use them. `loadScenario()` is for NLA/XBO
inventory flows, not general testing. I can't tell you how many times Claude loaded
an NLA scenario to test furniture checkout — NLA scenarios don't have White Glove
items. "Living Room" and "Primary Bedroom" presets always have furniture.

### Test the Hard Paths

For every change, test:
- Light mode AND dark mode
- PB, WE, WS (they break different things)
- Signed-in AND guest
- Desktop AND 375px mobile
- Empty AND populated states
- MG with fontScale at 1.22× (text overflow, button sizing)

### Stubs Are Not Fixes

`onShowCoverage={() => {}}` is a placeholder. If you wire a prop to a no-op, mark it
with `// TODO:` and add it to `.claude/private/TODO.md`. Never call it done.

### Every Clickable Element Does Something

A button that silently does nothing is worse than no button. If it can't work yet,
hide it, disable it visually, or don't render it.

---

## What's Built

Look, it's a lot. Here's the highlight reel:

- Full cart → checkout → confirmation flow for all 8 active brands
- 42 cart presets, BOPIS, gift cards, personalization, multi-ship, White Glove scheduling
- NLA/XBO flyout system with 4 scenarios
- 92-setting control panel with brand-aware styling
- 41 design modes (2 production + 39 Atelier patinas)
- ~195 layout slot components across Atelier patinas
- ~10,525 lines of patina-specific copy
- Furniture checkout with confidence-first UX
- Sign-in modal (7-screen state machine), checkout sign-in gate
- Split payment, rush shipping, financing, CBCC recognition
- Dark mode across all patinas, WCAG AA compliant
- Smart chat agent with 50+ FAQ topics
- Analytics panel with simulated digitalData layer
- Address verification, payment error simulation, server error recovery
- Easter eggs (Ctrl+Shift+P for pineapples, because why not)
- 16,440 registered product images across all brands
- ~3,789 rotating headlines across 38 arrays
- Cinematic intro, onboarding walkthrough, coach marks
- Velvet rope passphrase gate
- Real magic link email via Cloudflare Worker

### What's Left

Honestly? Not much for core functionality. Some image gaps in secondary brands,
maybe more room presets, ongoing polish. The bones are done. Now it's about making
every surface sing.

---

## The Dev API

Don't click through the UI. Use `window.__PATINA`:

```js
window.__PATINA.goTo('cart')                              // Navigate
window.__PATINA.goToConfirmation()                        // Skip straight to confirmation
window.__PATINA.setBrand('west-elm')                      // Switch brand
window.__PATINA.setSetting('stylingMode', 'patina')     // Change mode
window.__PATINA.loadPreset('quickCart')                    // Load a cart
```

Never construct `?scenario=` URLs. Never open the Cart Builder UI. The dev API exists
so you can jump to any state instantly.

---

## PR Workflow

Small PRs. One fix or feature each. Fresh branch from `origin/main` every time.

1. `git fetch origin main`
2. `git checkout -b claude/<branch-name> origin/main`
3. Make changes, commit, push with `-u`
4. `gh pr create ...`

Before every commit: check for stale branches. Before every push: walk the doc
checklist. This is the rhythm. It's not exciting, but it's why the repo stays clean
after 700+ PRs.

---

## The Vibe

Patina started because I wanted to prove something: that checkout doesn't have to be
the ugly, neglected corner of e-commerce that everyone tolerates but nobody loves.
Every company has a gorgeous homepage and a checkout that looks like it was built by a
different team in 2019. That disconnect is a trust problem, and trust is money.

So I built the alternative. Not a deck. Not a wireframe. A real, interactive,
pixel-polished thing that you can put in someone's hands and watch their face change
when they realize checkout can feel like THIS.

That's the energy. Everything in this repo — every rule, every toggle, every patina,
every headline — serves that moment.

Make it beautiful. Make it work. Make them believe.

---

*— Shiva, March 2026*
*Five weeks. 700+ PRs. One checkout.*
