# Why Patina Matters

> What Patina demonstrates and why each capability matters for WSI checkout.
> Created: 2026-03-13 | Last updated: 2026-04-04 | v1.0.8.52

---

## Executive Summary

Every WSI brand invests heavily in the experience before checkout — beautiful photography,
thoughtful merchandising, rich storytelling. Then the customer hits checkout and it feels
like a government form. Patina exists to close that gap.

It's a working simulator, not a slide deck. Real product photos (16,000+), real business
rules (37 sections codified), real edge cases (NLA, backorder, split payment, B2B). It
renders the full checkout across all 9 brands with enough fidelity that stakeholders
forget they're looking at a simulator. That's the point.

![Patina checkout — Pottery Barn with full-fidelity products, pricing, and brand styling](../screenshots/ds-patina-light-checkout-top.png)

---

## 1. Inventory Resolution UX

**The problem:** A customer has 5 items in their cart. They go to checkout. One item sold
out since they added it. What happens? The item vanishes or shows a red error. No
explanation, no alternatives, no path forward. The customer abandons.

**What Patina demonstrates:**

![NLA flyout guiding customers through unavailable items with alternatives](../screenshots/flyout-nla.png)

- A flyout-based resolution flow that walks customers through each unavailable item
  one at a time, with empathy and clarity
- Four pre-built scenarios (NLA, Backorder, Partial Availability, Worst Case) that
  let stakeholders experience the problem firsthand
- Per-item alternatives: carousel of replacement products with real images, pricing,
  and availability
- Four resolution actions per item: Remove, Swap, Keep (backorder), Reserve Partial
- Group summary view that shows all affected items before diving into details
- Toast confirmations after each resolution so customers know their choices registered
- Dark mode support — the flyout renders beautifully on dark surfaces too

![NLA flyout in dark mode — warm palette, WCAG-compliant contrast](../screenshots/flyout-nla-dark.png)

**Why it matters:** Inventory problems affect every order where demand exceeds supply.
A guided resolution flow recovers revenue that would otherwise be lost to cart abandonment.
Patina lets the team see, test, and refine this flow before writing a single line of
production code.

---

## 2. Edge Case Discovery

**The problem:** Checkout edge cases get discovered in production. By customers. The
combinations of user states, item types, payment methods, and business rules create
a matrix too large to reason about in anyone's head.

**What Patina has surfaced:**
- **B2B sign-in mutation:** A guest adds Allstate protection plans to their cart, then
  signs in as a B2B/trade account. The plans are silently removed because trade accounts
  are ineligible — but the customer is never told. Patina now demonstrates this bug with
  a notification banner, making the problem visceral and the fix obvious.
- **Payment decline states:** What happens when Place Order fails? Error messaging,
  retry flows, card switching — none of which exist until you build the unhappy path.
- **AVS mismatches:** Address verification failures that block orders with no clear
  customer-facing explanation.
- **Cart Builder combinations:** 40 item types × attribute flags × delivery types ×
  pricing states create thousands of visual combinations. The Master Card List renders
  50–300 cards per brand, cycling through every combo to catch rendering bugs that only
  appear in specific attribute intersections.
- **Promo stacking conflicts:** What happens when a customer applies a promo code on
  top of a sale price on top of a credit card offer? The answer depends on business rules
  that live in different teams' heads.
- **Split payment CBCC recognition:** When a customer splits payment across two cards,
  does the second card's CBCC status count for free shipping and Gold tier? It should —
  but nobody had documented this until Patina made it testable.

**Why it matters:** Every edge case discovered in a simulator is one that does not reach
a customer. Patina turns abstract rule conflicts into visible, testable scenarios.

---

## 3. Business Rule Documentation

**The problem:** Ask three people how promo stacking works and you'll get three answers.
Checkout business rules are tribal knowledge — scattered across Confluence pages that
drift out of date, Jira tickets that close and are forgotten, and the heads of PMs who
may or may not still be on the team. New engineers discover the rules through production bugs.

**What Patina provides:**
- **37 sections** of codified business rules in a single reference document
  (docs/reference/BUSINESS-RULES.md), covering everything from brand architecture to fraud prevention
- Each rule is annotated with 🏢 (real WSI production rule) or 🎭 (Patina dramatization
  for demo purposes), so readers always know what is ground truth vs. simulated behavior
- **~130-term glossary** (docs/reference/GLOSSARY.md) defining every acronym, system name, and domain
  term — NLA, XBO, BOPIS, CYODD, CBCC, PLCC, SFS, BOSFS, and dozens more
- Cross-referenced sections: protection plan ineligibility in §7 points to trade account
  rules in §18; promo stacking in §15 references credit card offers in §17
- UAT test cases for the inventory resolution feature, with pass/fail criteria

**Why it matters:** Imagine onboarding a new engineer who can read one document and
understand the checkout domain — instead of spending three months discovering rules
through bugs. That's what BUSINESS-RULES.md does. It eliminates the "I thought it
worked differently" conversations that delay every project.

---

## 4. Cross-Brand Consistency

**The problem:** WSI operates 9 brands that share checkout infrastructure but have
distinct visual identities. Ensuring that a feature works correctly — and looks right —
across Pottery Barn, Williams Sonoma, West Elm, PB Kids, PB Teen, Mark and Graham,
Rejuvenation, Green Row, and Dormify is a combinatorial challenge.

**What Patina demonstrates:**

Dark mode renders correctly across every brand — each with its own adapted color palette:

| | | |
|---|---|---|
| ![PB dark checkout](../screenshots/dark-checkout-pottery-barn.png) | ![WS dark checkout](../screenshots/dark-checkout-williams-sonoma.png) | ![WE dark checkout](../screenshots/dark-checkout-west-elm.png) |
| Pottery Barn (parchment + crimson) | Williams Sonoma (warm red) | West Elm (slate) |
| ![RJ dark checkout](../screenshots/dark-checkout-rejuvenation.png) | ![PBK dark checkout](../screenshots/dark-checkout-pottery-barn-kids.png) | ![MG dark checkout](../screenshots/mg-dark-checkout-top.png) |
| Rejuvenation (warm olive) | Pottery Barn Kids (sky blue) | Mark & Graham (wisteria + fontScale) |

- Every feature renders across all 9 brands with correct colors, fonts, logos, navigation,
  and product imagery
- Brand switching is instant — one click in the control panel swaps the entire experience
- Each brand has its own product catalog with real SKUs and curated product photos
- Brand-specific behaviors: WS-only electrics eligibility for protection plans, brand-gated
  BOPIS stores, per-brand charity partners, brand-specific protection plan copy
- **Dark mode color adaptation** — each brand gets a unique dark palette: PB uses parchment
  text with a crimson CTA, MG uses wisteria accents with an amethyst CTA, WS keeps its
  signature warm red. No brand looks generic in dark mode.
- **Demographic-aware typography** — Mark & Graham (60+ demographic) renders at fontScale
  1.22, applied at the `<html>` root so every component scales proportionally without
  per-component overrides

**Why it matters:** Cross-brand bugs are the ones that slip through because testing one
brand does not test them all. Patina makes it trivial to verify any feature across every
brand in seconds.

---

## 5. Checkout Confidence Signals

**The problem:** Checkout is where trust is earned or lost. A customer who has browsed,
selected, and carted is one page away from revenue — but checkout pages are often
utilitarian, dense, and anxiety-inducing.

**What Patina demonstrates:**
- Full checkout flow: cart → sign-in gate → checkout → confirmation, with every
  intermediate state rendered
- Delivery grouping by type (Ship to Home, White Glove, BOPIS, Digital, etc.) with
  branded accent bars, delivery windows, and consolidation logic
- Order summary with real-time totals: subtotal, savings, shipping (zone-aware with
  ZIP lookup), tax, promo codes, and credit card offers
- Express checkout options: Apple Pay, PayPal, Affirm
- Error states: promo code failures, order ceiling limits, payment declines
- Guest checkout inline forms with card type auto-detection and address validation modes
- Confirmation page with delivery-grouped items, payment summary, and post-purchase
  product recommendations
- **Trust badges** — Secure, Protected, Privacy indicators sized with rem-based classes
  so they scale with fontScale and always remain readable

**Why it matters:** Confidence signals reduce abandonment. Seeing the full flow — including
error states and edge cases — lets the team design for the moments that matter most.

---

## 6. Presentation & Demo Power

**The problem:** Showing checkout work to stakeholders typically means screenshots,
slide decks, or staging environments that take minutes to configure and break between
demos. The audience sees a snapshot, not an experience.

**What Patina provides:**

| | |
|---|---|
| ![Cart Builder](../screenshots/feature-cart-builder.png) | ![Control Panel](../screenshots/feature-control-panel-dev.png) |
| Cart Builder — 42 presets, custom mode | Control Panel — 92 settings, brand-aware |

- **16,000+ real product images** across all 9 brands — the cart looks real because the
  products are real
- **Onboarding walkthrough** with coach marks and guided steps for first-time viewers
- **Device preview mode** for mobile (375×812) and tablet (768×1024) with device frames
- **Demo mode** that simplifies the control panel to four key settings and scenario cards
  with descriptions — designed for live presentations
- **Cart Builder** with 42 Quick Start presets (rooms, events, edge cases) and a custom
  mode with 40 item types — build any cart in seconds
- **Instant brand switching** — demonstrate cross-brand consistency live
- **Config export** — save and restore exact Patina states for reproducible demos

| | | |
|---|---|---|
| ![Mobile cart](../screenshots/responsive-mobile-cart.png) | ![Mobile checkout](../screenshots/responsive-mobile-checkout.png) | ![Dark mobile checkout](../screenshots/responsive-mobile-dark-checkout.png) |
| Mobile cart (375px) | Mobile checkout | Dark mode mobile |

**Why it matters:** A simulator that is easy to demo gets demoed. A simulator that looks
real earns trust. Patina is designed to be shown, not explained.

---

## 7. Design System Exploration

**The problem:** Design system decisions (rounded corners vs. sharp edges, shadows vs.
flat, warm vs. neutral) are difficult to evaluate without seeing them applied at scale.
Mockups show one component; a working simulator shows the system.

**What Patina demonstrates:**
- **Two production modes** toggled live:
  - **Today** — flat, no shadows, no rounded corners, minimal decoration

  - **Patina** — flat but warm, polished, spacious, intentional — the house recommendation

| | |
|---|---|
| ![Today checkout](../screenshots/ds-current-design-checkout-top.png) | ![Patina checkout](../screenshots/ds-patina-light-checkout-top.png) |
| Today — accordion, dense, flat | Patina — warm, spacious, polished |

- **Dark mode** for Patina — a warm dark palette with brand color adaptation and
  WCAG-compliant contrast, demonstrating that the design system can express light and
  dark surfaces without per-component overrides

| | |
|---|---|
| ![Patina light checkout](../screenshots/ds-patina-light-checkout-top.png) | ![Patina dark checkout](../screenshots/ds-patina-dark-checkout-top.png) |
| Patina Light | Patina Dark |

- **Demographic-aware typography** — fontScale 1.22 for Mark & Graham (60+ demographic),
  applied at the `<html>` root so every component scales proportionally
- **92 configurable settings** that control layout, features, and visual treatment
- Every mode applied consistently across cart, checkout, confirmation, flyout, modals,
  and all 9 brands
- DS tokens (`createDS(mode)`) produce Tailwind class strings consumed by every component —
  switching modes is a single state change that cascades through the entire application
- **No fixed pixel font sizes** — every text element uses rem-based sizing so fontScale
  works globally. This is a codified rule, not a suggestion.

**Why it matters:** Design system exploration at simulator fidelity reveals problems that
component-level reviews miss — spacing conflicts, typography hierarchy breaks, color
clashes that only appear when real content fills real layouts.

---

## 8. The Contrast Is the Argument

**The problem:** Telling stakeholders "our checkout could be better" is abstract. Showing
a polished simulator is impressive but disconnected from reality. The most persuasive
argument is the gap between what exists and what could exist — shown side by side.

**What Patina demonstrates:**

Patina's two production modes are not just a design exercise — they are a rhetorical device.
**Today** mode faithfully reproduces the production checkout: stepped accordion
sections, boxed form inputs, TBD shipping totals, a plain credit card promo tile, and no
visual warmth. It is accurate, and it is underwhelming.

![Today checkout — numbered accordion, dense layout, no visual warmth](../screenshots/annotated/annotated-current-design-checkout.png)

Toggle to **Patina** mode and the same page transforms: warm spacing, polished typography,
elegant underline inputs, animated promos, all sections visible at once, and a
designer-quality feel — with zero additional engineering complexity.

![Patina checkout — warm, spacious, everything visible, Gold Member badge, financing cards](../screenshots/annotated/annotated-patina-checkout.png)

The contrast sells itself. Here is what changes with a single toggle:

### Layout & Information Architecture

| Today | Patina | Why It Matters |
|---------------|--------|----------------|
| **Numbered accordion** — one section visible at a time, clicking "Continue" between each | **All sections visible** — shipping, payment, delivery, items, all at once | The customer sees their full order context while filling in each section. No more "wait, what was my total?" |
| **1100px narrow** layout with dense spacing | **Full 1440px** layout with generous whitespace and breathing room | Whitespace is not waste — it is confidence. Dense layouts feel rushed; spacious layouts feel considered. |
| **"Shipping: TBD" and "Tax: TBD"** in the cart sidebar | **Calculated totals** with zone-aware shipping rates and real tax estimates | TBD is anxiety. A real number — even an estimate — is trust. |
| **Full-page two-column sign-in gate** — customer must choose "Sign In" or "Guest Checkout" on a separate page, losing all context of their cart | **Compact contextual modal** with social sign-in (Google, Apple) alongside email — cart stays visible behind it | Every page navigation is a chance to lose a customer. The modal keeps them anchored. |

### Visual Polish & Warmth

| Today | Patina | Why It Matters |
|---------------|--------|----------------|
| **Flat gray banners** for White Glove and perishable notices | **Brand-tinted banners** using the brand's own color palette | A gray banner says "system message." A brand-colored banner says "we are speaking to you." |
| **Dense boxed form inputs** with full borders stacking gray boxes | **Elegant bottom-border underlines** that reduce visual noise and form fatigue | Forms are where checkout lives or dies. Every pixel of visual clutter adds cognitive load. |
| **Plain bordered trust badge cards** | **Styled cards** with hover states and visual warmth | Trust signals must feel trustworthy. A gray box with small text is ignorable. |
| **No entrance animations** — page loads static | **Fade-in transitions** on sections, error states, and confirmation moments | Animation is not decoration — it is orientation. It tells the eye where to look. |
| **No dark mode** | **Warm dark palette** with brand color adaptation and WCAG contrast | Dark mode is not a theme — it is accessibility. It respects the customer's preference and environment. |

### Rewards, Payment & Confidence

| Today | Patina | Why It Matters |
|---------------|--------|----------------|
| **Plain text** "You could earn up to $X" in small font | **Gradient-animated credit card promo tile** that commands attention | If you want customers to open a card, make the offer impossible to miss. |
| **Flat gray rewards tier** indicator | **Gold and Silver gradient badges** that make tier status feel aspirational | Gold members spend more. Making them *feel* Gold is worth real money. |
| **Payment buried behind 2014-era tabs** (Credit Card / PayPal / Venmo / Affirm) | **Clean payment card** with co-branded card art, tier badges, and inline rewards calculations | Payment is the most anxious moment of checkout. It deserves the most polish. |
| **No credit card art** | **Tilted SVG card artwork** with brand-specific colors and network logos | Seeing your card makes it feel real. It is a small touch with an outsized emotional impact. |
| **No financing visualization** | **Interactive rewards vs. 0% APR financing choice card** with calculated monthly payments | "$157.25/mo for 12 months" is more persuasive than "Apply for financing." |
| **No split payment** | **Full split payment flow** with second card selection, amount allocation, and CBCC recognition across both cards | Split payments unlock orders that a single card's limit would block. |
| **Static legal security footer** customers ignore | **Honest, brand-colored reassurance popup** with plain-English tokenization explanation, triggered at the point of anxiety | People do not read footers. They do feel anxiety at payment. Meet them there. |

![MG dark mode checkout — Gold Member badge, financing choice cards, wisteria accents, fontScale 1.22](../screenshots/annotated/annotated-mg-dark-checkout.png)

![MG dark mode financing — adapted border colors, WCAG-compliant contrast on dark surfaces](../screenshots/annotated/annotated-financing-dark.png)

### Price Display Hierarchy

| Today | Patina | Why It Matters |
|---------------|--------|----------------|
| **Unit price and line total** at the same visual weight | **Line total dominant** (`text-lg font-bold`), unit price secondary (`text-sm font-medium`) | When buying 3 items at $1,429 each, the customer needs to see $4,287 first — that is the number they are committing to. |
| **Fixed pixel font sizes** that ignore fontScale | **All rem-based sizing** that scales with the `<html>` root | A 60-year-old MG customer deserves readable prices without a browser zoom. |

![Price hierarchy — line total dominant, unit price secondary, both rem-based](../screenshots/annotated/annotated-price-hierarchy.png)

**Why it matters:** The strongest value proposition is not "look what we built" — it is "look
at the gap between what we have and what we could have, and notice how little effort bridges
it." When a VP toggles between Today and Patina, they are not evaluating a simulator.
They are seeing the cost of the status quo.

The engineering complexity is identical. The component tree is the same. The data flow is
the same. The only difference is the design system tokens — and Patina proves that the
right tokens, applied consistently, transform a utilitarian checkout into an experience
that earns trust.

---

## 9. Gifting and Registry — Checkout That Knows Why You're There

**The problem:** Three distinct kinds of customers walk into checkout. A registrant
completing their own registry. A gift giver buying from someone's registry. A regular gift
giver sending something to a friend. Each has a different context, different anxiety, and
different information they need — and production checkout treats all three identically.

**What Patina demonstrates:**

For registrants completing their registry:
- The cart identifies itself immediately: "YOUR WEDDING REGISTRY — 15% registry discount
  applied. Valid until August 15, 2026." No ambiguity, no hunting.
- Every item with an availability issue is surfaced before checkout — NLA items say "No
  longer available — this item won't ship with your order." Backorder items show a real
  date and an explicit reassurance: "Ships around July 2026. Your 15% discount applies
  when it ships." Neither discovery happens mid-checkout.
- Excluded items (lighting, kitchen electrics, clearance) are listed by name before the
  customer enters a credit card number. The exclusion policy is a button click away.
- The preset auto signs in as Nadia when it loads. Registry completion only works for a
  signed-in registrant — a demo that loads the cart in guest mode proves the feature
  doesn't work. Patina signs in automatically, because that's the correct demo.

For gift givers shopping from a registry:
- Four display modes (Off, Badge, Grouped, Card) let stakeholders compare approaches
  with real names and real products — not wireframe placeholders.
- The cart names the occasion: "From Nadia & Graham's Wedding Registry." A wedding gift
  and a baby shower gift are different emotional acts. The cart reflects that.
- The NLA/XBO resolution flyout works on registry items exactly as it does on any item.
  If something becomes unavailable, alternatives appear. This doesn't exist in production.

For regular gift givers:
- Multi-ship is fully demable end-to-end: one order, multiple destinations, per-item
  address assignment, 100-address book.
- Gift options (message, wrap, recipient notification) are accessible per-item from the
  cart, not buried in account settings.
- Personalization covers 12 item types with a live-preview 3-step editor.
- The CYODD calendar at Williams-Sonoma lets perishable gift buyers choose the arrival
  date — not the fastest date, but the right date.

**Why it matters:** Every one of these people is trying to do something that matters to
them. The registrant spent a year curating a list. The registry gift buyer is showing up
for someone's life event. The gift giver is trying to get something to the right person
at the right time. Checkout is not the point — it's the friction between them and the
point. Patina argues that checkout should know what that point is, and behave accordingly.

See also: [What Patina Does for People Who Give Gifts and People Who Use Registries](../misc/ODDS-AND-ENDS.md)

---

## 10. What Patina Improves

Section 8 makes the case in depth. This section catalogs every specific improvement
Patina introduces over the production checkout — organized by where the customer encounters
it. Each item was verified by comparing production screenshots against Patina's Current
Design mode and confirming what production lacks.

### Cart Page

| Production | Patina |
|-----------|--------|
| Plain text labels on order summary lines (Subtotal, Shipping, Tax) | Contextual icons (Package, Tag, Truck) give each line visual identity |
| "Order Summary" in bold, utilitarian heading | Lighter heading weight with warm typography options |
| No share functionality | Share Cart button — send a cart link or email for collaborative shopping |
| No donation option | Brand-specific charity donation widget with configurable placement |
| No per-item promo signals | Inline promo messages on eligible items confirming which discounts apply |
| Promo code section is plain text | Ticket icons on expand toggle, applied pill, and discount line reinforce the promo experience |
| Static item rows with no transitions | Smooth fade animations on cart item add/remove |

![Today cart](../screenshots/ds-current-design-cart.png)
![Patina cart — warmer, more spacious, brand-aware](../screenshots/ds-patina-light-cart.png)

### Checkout — Visual Polish

| Production | Patina |
|-----------|--------|
| 1100px narrow layout with dense spacing | Full 1440px layout with generous whitespace and breathing room |
| Flat gray banners for White Glove and perishable notices | Brand-tinted banners using the brand's own color palette |
| No entrance animations — page loads static | Fade-in transitions on empty state, error state, and section reveals |
| Gray security icons in trust modal | Brand-aware sky-blue icons with contextual reassurance copy |
| Plain bordered trust badge cards | Styled cards with hover states and visual warmth |
| No checkout confirmation when navigating away | "Leave checkout?" popovers on logo and cart clicks prevent accidental abandonment |
| Sharp, dense form inputs with full borders | Two input styles: production-match boxed (Today) and elegant bottom-border underlines (Patina) |
| No dark mode — white page only | Warm dark mode with brand color adaptation, WCAG contrast, and adapted alert banners |
| Fixed pixel font sizes (bypass browser zoom) | All rem-based fonts that scale with fontScale and browser preferences |

### Checkout — Information Architecture

| Production | Patina |
|-----------|--------|
| Accordion: one section visible at a time, clicking "Continue" between each | All sections visible simultaneously — full order context always available |
| "Shipping & Processing: TBD" and "Tax: TBD" until payment | Calculated totals with zone-aware shipping rates and real tax estimates |
| No icons on delivery group headers | Lucide icons (Truck, Package, Monitor, etc.) + brand-colored accent bars per delivery type |
| Plain text delivery group labels | Rich headers with sublabels ("Boxes and waste packaging hauled away") |
| Full-page two-column sign-in gate — loses cart context | Compact contextual modal with social sign-in (Google, Apple) alongside email, cart stays visible |
| Payment buried behind 2014-era tabs (Credit Card / PayPal / Venmo / Affirm) | Clean payment card with co-branded card art, tier badges, and inline rewards calculations |
| No per-item promo confirmation at checkout | Contextual promo messages on qualifying items |
| Static legal security footer customers ignore | Honest, brand-colored reassurance popup with plain-English tokenization explanation, triggered at the point of anxiety |
| Exclusion info requires navigating to a separate (often outdated) page | Contextual popover with standard exclusion categories at the promo line — zero clicks |
| Shipping speed section always visible, even when no choice exists | Section hidden when all items are ineligible — reduces visual noise |

### Checkout — Rewards & Payment

| Production | Patina |
|-----------|--------|
| Plain text "You could earn up to $X" in small font | Gradient-animated credit card promo tile that commands attention |
| Flat gray rewards tier indicator | Gold and Silver gradient badges that make tier status feel aspirational |
| No credit card art | Tilted SVG card artwork with brand-specific colors and network logos |
| No visual distinction between payment tiers | Tier-aware sidebar promo tiles: Gold+Visa thank-you, Silver upgrade nudge, non-member signup incentive |
| No financing visualization | Interactive rewards vs. 0% APR financing choice card with calculated monthly payments |
| No split payment UI | Full split payment flow: second card selection, amount allocation, dual card display with CBCC recognition across both cards |

### Order Confirmation

| Production | Patina |
|-----------|--------|
| Basic receipt-style layout | Celebration moment: animated checkmark, gradient header, warm copy |
| No progress indicator | Cart → Checkout → Confirmed stepper showing completed journey |
| Plain text payment summary | Credit card art with tilted SVG cards and visual payment breakdown |
| No post-purchase engagement | "You May Also Like" product recommendations and "Preview Email" button |
| Static "Print Order Details" | Styled print button integrated into the page design |
| No email preview | Branded confirmation email preview modal — see exactly what arrives in the inbox |
| Flat gray rewards summary | Gradient rewards banner matching checkout tier treatment |

| | | |
|---|---|---|
| ![Today confirmation](../screenshots/ds-current-design-confirmation.png) | ![Patina confirmation](../screenshots/ds-patina-light-confirmation.png) | ![Patina dark confirmation](../screenshots/ds-patina-dark-confirmation.png) |
| Today — receipt | Patina Light — celebration | Patina Dark — warm, polished |

### Cart Builder & Demo Tools

| Production | Patina |
|-----------|--------|
| No way to quickly test checkout with different cart contents | Cart Builder with 42 Quick Start presets (rooms, events, edge cases) and custom mode with 40 item types |
| Testing requires manually adding items through PDP flows | Build any cart in seconds — dining room, nursery, holiday party, edge cases |
| No scenario testing for inventory issues | Four pre-built scenarios: NLA, Backorder, Partial Availability, Worst Case |
| No design system comparison tool | Two production modes toggled live — instant visual comparison |
| Demos require staging environment setup | Demo mode with simplified controls, config export/import for reproducible presentations |
| No device testing without browser tools | Built-in mobile (375×812) and tablet (768×1024) preview with device frames |
| No way to test all brands quickly | Instant brand switching across all 9 brands with correct colors, fonts, logos, and navigation |

### Accessibility & UX Quality

| Production | Patina |
|-----------|--------|
| No guided resolution for unavailable items | Flyout-based resolution flow: alternatives, swap, remove, keep, reserve partial |
| Items vanish or show red errors when unavailable | Empathetic per-item walkthrough with real alternative products |
| No address validation suggestion flow | "Did you mean...?" original vs. suggested address side-by-side |
| No shipping speed selection in checkout | Standard vs. Next-Day Rush radio with eligibility blockers and surcharge math |
| No visual delivery date formatting | "ESTIMATED DELIVERY DATE" with shipping method and bold date range |
| No shipping confirmation per item | "Fast Free Shipping" label below each qualifying item |
| No BOPIS store selection in checkout | Store picker flyout with brand-specific locations |
| No CYODD for perishables | Choose Your Own Delivery Date calendar picker with route-aware availability |
| No dark mode | Warm dark mode for Patina with brand color adaptation and WCAG-compliant contrast ratios |
| No demographic-aware typography | fontScale 1.22 for Mark & Graham (60+ demographic) — larger text on the `<html>` root without per-component overrides |
| Placeholder/round-number product pricing | Realistic catalog pricing across all 9 brands — prices that feel real because they are modeled on actual WSI price points |
| Shipping speed section always visible | Shipping speed section hidden when no choice to make (all items ineligible) — reduces noise |
| Shipping restriction banners invisible in dark mode | Amber/sky banners with adapted dark mode colors (bg-amber-950/40, proper text contrast) |
| Unit price and line total at same visual weight | Clear price hierarchy — line total dominant, unit price secondary with "each" suffix |
| Alert banners (address verification, restrictions) use light-only colors | Full dark mode adaptation for every alert banner type |

**Why this matters:** These are not theoretical improvements. Every item in this table is
built, rendered, and testable in Patina today. The production column is not speculation — it
is verified against real production screenshots. The gap between the two columns is the
opportunity cost of the current checkout experience, and Patina makes that cost visible
with a single toggle.

---

## 10. The Philosophy

Patina is named after the warmth and richness that develops through use, care, and the
passage of time. That is not accidental.

The production checkout treats the customer as a form to be filled. It is functional,
correct, and forgettable. Patina treats the customer as a person making a consequential
decision — spending real money on things they care about for homes they love. The design
reflects that respect:

- **Warmth over sterility.** Warm neutrals, generous spacing, considered typography.
  Not because it is prettier, but because it communicates care.
- **Empathy over efficiency.** When items are unavailable, walk the customer through
  alternatives instead of deleting their selections. When an address fails verification,
  show them what we think they meant instead of a red error.
- **Confidence over anxiety.** Show the total, not "TBD." Show the card, not a text label.
  Show everything at once instead of hiding it behind accordion walls.
- **Accessibility as a posture, not a checkbox.** fontScale for demographics that need it.
  Dark mode that adapts brand colors instead of washing them out. Rem-based sizing everywhere
  so nothing breaks when the text gets bigger.
- **Brand authenticity in every mode.** Dark mode is not "invert the colors." It is
  PB in parchment and crimson, MG in wisteria and amethyst, WS in warm red on charcoal.
  Every brand feels like itself, even on a dark surface.

![Mark & Graham dark mode — wisteria accents, fontScale 1.22, Gold Member badge](../screenshots/mg-dark-checkout-financing.png)

This is what Patina means: the checkout should feel like it was *made* for you, not
*assigned* to you.

---

## Appendix: Problems Discovered

Specific bugs, gaps, and design issues that Patina has surfaced through building and
demonstrating the checkout experience:

- **B2B protection plan silent mutation** — Guest adds plans, signs in as trade → plans
  vanish without notification (now demonstrated with amber banner)
- **Promo code stacking ambiguity** — No clear rules for which promos stack, which
  override, and what messaging to show when a customer tries an invalid combination
- **Gift card cross-market restriction** — US-issued cards cannot be redeemed on Canadian
  brands and vice versa, but no UI communicates this at the point of entry
- **Sale event banner copy** — Original banner referenced a non-existent SAVE40 promo
  code and implied unrealistic discount stacking (regular sale + promo + free shipping
  all compounding)
- **Shipping restriction gaps** — No handling for AK/HI restrictions, PO Box limitations,
  or made-to-order furniture delivery constraints
- **Missing address validation** — No "Did you mean...?" suggestion flow for unverifiable
  addresses
- **No shipping speed selection** — Shipping cost is calculated but never chosen by the
  customer (Standard vs. Expedited vs. Express)
- **Inventory cache debate** — No consensus on when to reserve inventory (at cart-add vs.
  checkout-start vs. payment), leading to oversell risk
- **Guest checkout saved-items inflation** — Signing in at checkout gate restored saved
  items into the cart, potentially turning a $200 order into $10,000+ (now blocked)
- **Credit card offer confusion** — CBCC free shipping eligibility, financing options,
  and rewards tier discounts interact in ways that are not documented anywhere
- **Double-scaling font sizes** — Manual font bumps combined with fontScale on `<html>`
  root caused text to render 2× larger than intended. Discovered by building and testing
  MG with real content.
- **Dark mode alert banners invisible** — Shipping restriction and address verification
  banners used light-mode-only colors, rendering as invisible gray-on-gray in dark mode.
  Only visible when actually testing dark mode with real cart contents.
- **Price hierarchy inversion** — Unit price rendered as the dominant number while line
  total was stuck at fixed 15px. Only caught by testing with qty > 1 items where the
  distinction matters.

---

## Appendix: Screenshot Reference

All screenshots were captured at 1440×900 @2x resolution using Playwright automation.

### Design System Comparison
| Screenshot | Description |
|-----------|-------------|
| `ds-current-design-cart.png` | Today — cart page |
| `ds-current-design-checkout-top.png` | Today — checkout (accordion layout) |
| `ds-patina-light-cart.png` | Patina Light — cart page |
| `ds-patina-light-checkout-top.png` | Patina Light — checkout (all sections visible) |
| `ds-patina-dark-cart.png` | Patina Dark — cart page |
| `ds-patina-dark-checkout-top.png` | Patina Dark — checkout |

### Mark & Graham Dark Mode
| Screenshot | Description |
|-----------|-------------|
| `mg-dark-checkout-top.png` | MG dark — Gold badge, wisteria accents, fontScale |
| `mg-dark-checkout-financing.png` | MG dark — financing choice cards |
| `mg-dark-checkout-items.png` | MG dark — price hierarchy, item rows |
| `mg-dark-confirmation.png` | MG dark — order confirmation |

### Multi-Brand Dark Mode
| Screenshot | Description |
|-----------|-------------|
| `dark-checkout-pottery-barn.png` | PB dark (parchment + crimson) |
| `dark-checkout-williams-sonoma.png` | WS dark (warm red) |
| `dark-checkout-west-elm.png` | WE dark (slate) |
| `dark-checkout-rejuvenation.png` | RJ dark (warm olive) |
| `dark-checkout-pottery-barn-kids.png` | PBK dark (sky blue) |

### Annotated
| Screenshot | Description |
|-----------|-------------|
| `annotated-current-design-checkout.png` | Today with "CURRENT DESIGN" badge |
| `annotated-patina-checkout.png` | Patina with "PATINA" badge |
| `annotated-mg-dark-checkout.png` | MG dark with Gold badge, trust, CTA callouts |
| `annotated-financing-dark.png` | MG dark financing cards with WCAG callouts |
| `annotated-price-hierarchy.png` | Price display: line total vs unit price callouts |

---

*Patina is a simulator. It does not process real orders, store real data, or connect to
any backend. Its value is in making checkout visible, testable, and discussable — before
production code is written.*

---

## See Also

- [DESIGN-SYSTEM.md](../ux/DESIGN-SYSTEM.md) — Token architecture that powers the mode-switching demonstrated above
- [ODDS-AND-ENDS.md](../misc/ODDS-AND-ENDS.md) — Essays including "What Patina Does for People Who Give Gifts and People Who Use Registries"
