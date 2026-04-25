# Usability — What We Learned by Building the Thing


> Created: 2026-03-14 | Last updated: 2026-03-29 | v1.0.7.5

> This is not a usability audit report. It's a catalog of what we discovered
> by building a working checkout and clicking through it hundreds of times.
> Problems that were invisible in wireframes became obvious in the simulator.

---

## Why This Exists

Checkout is the highest-stakes page on the site. Every confusing label, every
unexpected layout shift, every "wait, what just happened?" moment costs real money.

You can't usability-test a wireframe with the same fidelity as a running
application. Patina exists so that usability problems can be *seen* and *felt*,
not hypothesized. When someone says "the flyout is confusing," they can point at
a working flyout and show exactly where they got lost.

This document catalogs the usability decisions Patina makes, the problems it
surfaces, and the questions it helps teams answer.

![Patina checkout page — a clickable, scrollable simulator that makes usability problems visible](../screenshots/checkout-full-pottery-barn.png)

---

## 1. Wireframes Can't Show This

Wireframes are essential for layout and flow. But checkout usability lives in
the details that wireframes can't express:

- **Timing.** How long does the "processing" animation take before the
  confirmation page loads? Too short feels unreliable. Too long feels broken.
  Patina uses ~1.5 seconds with a card authorization simulation — long enough
  to feel real, short enough to not frustrate.

- **State transitions.** What happens when an item becomes unavailable *after*
  the customer has started checkout? Wireframes show "before" and "after."
  Patina shows the actual moment — the flyout appearing, the customer navigating
  item by item, resolving each one.

![Annotated flow from cart to checkout — key state transitions and decision points](../screenshots/annotated/annotated-flow-cart-to-checkout.png)
*The cart-to-checkout transition, annotated with the state changes and user decisions that occur at each step.*

- **Brand parity.** Does the checkout feel like Pottery Barn when it's Pottery
  Barn? Does it feel like West Elm when it's West Elm? Patina renders the same
  checkout across 9 brands with distinct typography, color, and navigation, so
  brand identity breakdowns become immediately obvious.

- **Edge cases.** An empty cart, a $0 swatch order, a split payment with two
  credit cards, a B2B customer with tax exemption, an associate with a 40%
  discount — these states are hard to wireframe but easy to click through in
  a running simulator.

![NLA flyout appearing mid-checkout — the exact state transition that wireframes cannot express](../screenshots/flyout-nla-group.png)

---

## 2. Information Architecture

### 2a. Progressive Disclosure

Checkout shows a lot of information. The question is always: *how much at once?*

Patina's approach:

| Pattern | Example | Why |
|---------|---------|-----|
| **Collapsed sections** | Gift options hidden behind a button, not inline | Reduces visual noise for the 85% of orders with no gift message |
| **Flyout panels** | Inventory resolution in a side panel, not a full page | Keeps the cart visible as context while resolving problems |
| **Modal depth** | Address book → 100 addresses, searchable | Complex selection UI that would overwhelm the main checkout layout |
| **Inline expansion** | Protection plan details expand within the cart row | Related information stays near the item it describes |
| **Conditional sections** | SMS preferences, multi-ship, rush shipping appear only when relevant | Customers never see UI for features they are not using |
| **Hidden when no choice** | Shipping speed section hidden entirely when all items are ineligible for rush | No point showing a radio group with one disabled option — remove the noise |

![Annotated checkout flow — progressive disclosure of sections as the customer moves toward Place Order](../screenshots/annotated/annotated-flow-checkout-place.png)
*Step-by-step progression through checkout: each section reveals only when the previous one is complete.*

### 2b. Visual Hierarchy

The checkout page has a clear reading order:

1. **Delivery address** — Where is this going?
2. **Items with delivery dates** — What am I getting, and when?
3. **Shipping speed** — Can I get it faster?
4. **Payment** — How am I paying?
5. **Order summary** — What's the total damage?
6. **Place Order** — The single most important button on the page

Patina enforces this hierarchy with consistent typography weights (bold for
section headers, regular for content, light for helper text) and deliberate
whitespace between sections. The Place Order button is always visible in the
sticky sidebar — the customer never has to scroll to find it.

### 2c. Delivery Grouping

Items are grouped by delivery method, not by the order they were added to the
cart. This is a significant information architecture choice:

- **Ship to Home** items together, with a combined delivery window
- **White Glove** items together, with assembly/placement details
- **BOPIS** items with the pickup store name and ready-by time
- **Free Swatches** grouped separately with a distinct CTA

This grouping answers the customer's real question: "When will I get each thing,
and how?" Chronological cart order does not answer that question.

---

## 3. Error Prevention & Recovery

### 3a. Inventory Resolution (NLA/XBO Flyout)

The biggest usability problem in checkout is when items disappear. The thing
the customer wanted is gone, backordered, or only partially available. Most
checkouts handle this with a red error banner and a "Remove" button. Technically
functional. Also jarring, unhelpful, and revenue-destroying.

Patina's flyout-based resolution flow addresses this with:

- **One problem at a time.** The flyout presents each affected item individually,
  with its photo and details, so the customer focuses on one decision.
- **Alternatives offered.** Instead of just "remove," the customer sees similar
  products with real images and pricing — a path forward, not a dead end.
- **Clear action language.** "Remove Item," "Swap for This," "Keep on Backorder,"
  "Reserve Available Quantity" — four distinct verbs, four distinct outcomes.
- **Group summary first.** Before diving into individual items, the flyout shows
  a summary of all affected items so the customer understands the scope.
- **Toast confirmations.** After each resolution, a brief toast confirms the
  action: "York Sofa removed from your cart." The customer knows their choice
  registered.

![Empty cart landing page with progressive disclosure — sign-in prompt, category tiles, and recommendations](../screenshots/cart-empty-pottery-barn.png)

### 3b. Form Validation

Checkout forms use immediate inline validation, not post-submit error pages.
Specific patterns:

- **Password strength** — Real-time rule checklist (8–64 chars, uppercase,
  lowercase, number, special char, no sequences) with check/cross indicators
  that update as the user types
- **Card number formatting** — Auto-spaces every 4 digits, validates length
  per network (15 for Amex, 16 for Visa/MC)
- **Expiry date** — Prevents past dates, auto-formats MM/YY
- **Promo codes** — Immediate feedback: "Code applied" or specific error
  ("Expired," "Minimum not met," "Not valid with current promotions")

### 3c. Destructive Action Confirmation

Actions that remove items or leave checkout require explicit confirmation:

- **Leave checkout** — A "Leave checkout?" popover when clicking the logo,
  back button, or any navigation link. "Your cart will be saved."
- **Remove item** — No confirmation (the action is low-stakes and reversible
  via "Save for Later"), but a toast confirms the removal
- **Place Order** — Validation gate prevents submission with incomplete fields.
  The button is visually disabled until all requirements are met.

---

## 4. Cognitive Load Reduction

### 4a. Recognition Over Recall

Customers should never have to remember information from a previous screen:

- **Address display** — Full address shown inline, not just "Shipping Address 1."
  The customer can see *exactly* where the order is going without opening a modal.
- **Payment display** — Card art (visual SVG), network name, last 4 digits,
  expiry — all visible. The customer recognizes their card visually.
- **Item images** — Every cart item has a real product photo. No generic
  placeholders, no icon-only rows. ~16,000 images across 8 active brands.
- **Delivery windows** — "Feb 20 – Mar 10" not "5–10 business days." Concrete
  dates are easier to evaluate than abstract ranges.
- **Price hierarchy** — Line item totals are visually dominant over unit prices.
  The customer's primary question is "how much is this costing me?" not "what is
  the per-unit price?" Total comes first; unit price is secondary context.

### 4b. Smart Defaults

Good defaults prevent the customer from having to make decisions they don't
care about:

- **Standard shipping pre-selected** — The most common choice is already chosen
- **Default address pre-filled** — The most recently used address is the
  default. One-click "Change Address" for others.
- **Key Rewards Visa pre-selected** — If the customer has a WSI credit card,
  it's the default payment (higher reward rate, good for the customer and
  the business)
- **Financing vs. Rewards** — The "Earn Rewards" option is pre-selected because
  most customers prefer points. Financing is one click away for those who
  want it.

### 4c. Consistent Patterns

Once a customer learns one interaction pattern, every similar interaction
works the same way:

| Pattern | Used In |
|---------|---------|
| Side-panel modal with search | Address Book, Payment Methods |
| Inline toggle with preview | Gift wrap, protection plans, SMS preferences |
| Delivery group with accent bar | Ship to Home, White Glove, BOPIS, Swatches |
| Sticky sidebar with running total | Cart page, Checkout page |
| Brand-colored CTA button | Every primary action across all 9 brands |

---

## 5. Accessibility (WCAG Foundations)

Patina implements accessibility as a structural concern, not a cosmetic
afterthought:

### Keyboard Navigation
- **Focus trapping** — Modals (address book, payment, gift options, legal,
  personalization, gift card) trap Tab/Shift+Tab focus within the dialog.
  Escape closes the modal and returns focus to the trigger element.
- **Keyboard shortcuts** — Ctrl+Shift+P (pineapple easter egg),
  Ctrl+Shift+L (reticulating splines), Ctrl+Shift+D (debug panel),
  Ctrl+Shift+E (Toggle NLA Controls — demo mode),
  Ctrl+Shift+M (toggle dark mode — Patina only)

### Color & Contrast
- **Minimum contrast ratios** — Informational text uses `text-gray-500`
  (not `text-gray-400`) to maintain 4.5:1 contrast against white backgrounds
- **No green on the site** — Green is not in any WSI brand palette and
  carries ambiguous meaning. Informational states use sky/blue, promotions
  use amber, success uses warm neutrals.
- **Brand colors for interactivity** — Every brand's UI color is chosen to
  work as a button color, link color, and accent color simultaneously
- **Dark mode Patina** — A warm dark palette with brand color adaptation.
  Colors are not simply inverted — surfaces use warm dark tones, text uses
  warm off-whites, and brand accent colors are adjusted for contrast against
  dark backgrounds. All WCAG contrast ratios are maintained.

### Semantic HTML
- **Heading hierarchy** — H1 for page title, H2 for delivery groups, H3 for
  subsections. No skipped levels.
- **Form labels** — Critical form fields have `htmlFor`/`id` associations
  so screen readers announce field purpose
- **ARIA attributes** — `role="dialog"`, `aria-modal`, `aria-label` on all
  modal containers. `aria-invalid` and `aria-describedby` on form fields
  in error state.
- **Live regions** — `aria-live="polite"` on toast notifications so screen
  readers announce resolution confirmations

---

## 6. Emotional Design

Checkout is stressful. The customer is about to spend money. The best checkout
experiences reduce that stress through confidence-building design:

### 6a. Trust Signals

- **Security badge** — Lock icon + "SECURE CHECKOUT" in the header. Small,
  but it matters. Baymard Institute research consistently shows this reduces
  cart abandonment.
- **"Secure / Protected / Privacy"** — Three trust labels below the Place
  Order button, visible without scrolling
- **Real card art** — The payment section shows a visual SVG credit card with
  the customer's network and last 4. It looks *real* — not like a form field.
- **Order total always visible** — The sticky sidebar means the customer
  always knows the total. No "surprise at the end" anxiety.

### 6b. Tone of Voice

Patina mode uses copy that is warmer and more reassuring than functional
checkout copy:

| Today/Functional | Patina |
|-------------------|--------|
| "Shipping: $45.00" | "Shipping & Processing: $45.00" |
| "5-10 business days" | "Estimated Delivery: Feb 20 – Mar 10" |
| "PLACE ORDER" | "PLACE YOUR ORDER" (subtle possessive — it's *your* order) |
| "Item removed" | "York Sofa removed from your cart" (names the item) |

These are small differences. Collectively, they shift the tone from "processing
a transaction" to "completing your purchase."

### 6c. Celebration

The confirmation page is not an afterthought. It is the final impression:

- **Animated entrance** — Fade-in with upward slide, staggered timing
- **Checkmark header** — Large brand-colored circle with a checkmark
- **"Thank you — your order is on its way!"** — Warm, personal
- **"You May Also Like"** — The relationship continues. The brand is not
  done caring about the customer.
- **Print / Email options** — Customers get to keep a record on their terms

![Annotated confirmation page — success state with celebration elements and next-step prompts](../screenshots/annotated/annotated-flow-confirmation.png)
*The confirmation page as a success state: animated entrance, warm copy, and continued engagement via recommendations.*

---

## 7. Multi-Brand Usability

Running 9 brands through the same checkout reveals usability issues that
single-brand testing misses:

### 7a. Font Readability at Checkout Scale

Some brand fonts that look beautiful in headlines are harder to read at 13px
body text size. Patina makes this visible by rendering full checkout content
in each brand's primary font:

- **Pottery Barn** (Montserrat) — Excellent readability at all sizes
- **Williams-Sonoma** (Roboto) — Clean sans-serif, very readable
- **West Elm** (DM Sans) — Clean sans-serif, very readable
- **Mark & Graham** (Jost) — Clean geometric sans, readable at all sizes. MG applies a
  fontScale of 1.22 on the `<html>` root to serve its 60+ demographic — every element
  scales proportionally without per-component overrides, demonstrating that typography
  accessibility can be a brand-level setting rather than a site-wide compromise

### 7b. Color as Interaction Signal

Each brand's primary color becomes the CTA button color, link color, and
accent color. This creates a natural test: *does this brand's color palette
work for interactive elements?*

- **Pottery Barn** (#000000, black) — Maximum contrast, clear buttons
- **Williams-Sonoma** (#111827, near-black) — Strong contrast, clean and refined
- **West Elm** (#212121, dark gray) — Understated, relies on typography
- **Pottery Barn Kids** (#7B9EB8, soft slate blue) — Approachable, child-friendly

### 7c. Navigation Density

Each brand has different navigation complexity (category count, sister brand
count, footer column depth). Patina renders the full site chrome for each
brand, revealing how much screen real estate navigation consumes before the
customer even reaches checkout content.

![Williams Sonoma checkout showing brand-specific typography, color, and navigation](../screenshots/brand-checkout-williams-sonoma.png)

---

## 8. Mobile & Responsive Usability

Patina includes a device preview mode (mobile 375px, tablet 768px) that
demonstrates responsive checkout behavior:

- **Single-column layout** — Cart items stack vertically, sidebar becomes
  inline content
- **Sticky elements** — Order summary sticks to the bottom on mobile, not
  the side
- **Touch targets** — Buttons and interactive elements maintain minimum
  44×44px touch targets
- **Reduced chrome** — Desktop-only navigation elements (utility bar, footer
  columns) are hidden or collapsed on mobile
- **No horizontal overflow** — Every layout degrades gracefully at 375px
  without requiring horizontal scroll

![Mobile viewport cart page demonstrating responsive layout at 375px width](../screenshots/mobile-cart.png)

---

## 9. Performance as Usability

If it's slow, it's broken. Doesn't matter how pretty it is. Patina demonstrates
performance-conscious patterns:

- **Code splitting** — 24 lazy-loaded components (modals, confirmation page,
  cart builder, master card list, furniture checkout) so the initial load only
  includes what the customer sees first
- **Memoized computations** — Order totals, delivery grouping, product
  recommendations are all `useMemo`-wrapped to prevent unnecessary recalculation
- **Image optimization** — Product images are sized appropriately for their
  display context (thumbnails in cart rows, larger in flyout detail views)
- **No layout shift** — Image containers have fixed dimensions so content
  doesn't jump as images load

---

## 10. Things You Can Only Do in a Simulator

Production can't do this. A simulator can:

| Capability | What it reveals |
|-----------|----------------|
| **Instant brand switching** | Cross-brand inconsistencies become visible in seconds |
| **Pre-built problem scenarios** | NLA, backorder, partial availability — loaded with one click |
| **3 design modes** | Today vs. Patina — same content, different styling |
| **Dev mode controls** | Toggle individual features on/off to isolate their impact |
| **No backend dependencies** | Every state is instant — no waiting for APIs, no stale data |
| **Shareable URLs** | Exact configurations can be shared with stakeholders via URL |

### Real Questions, Answered by Clicking

These come up in every checkout redesign conversation. Patina lets you answer
them by clicking through the thing instead of debating in a meeting:

1. **"Is the flyout too complex?"** — Load the Worst Case scenario (13 items
   with mixed NLA/backorder/partial), walk through it, and decide.
2. **"Do customers need to see delivery dates on the cart page?"** — Toggle
   between "added order" and "delivery type" sort to see the difference.
3. **"Should gift options be inline or behind a button?"** — The current
   design uses a button. Try imagining every checkout with an inline gift
   form and feel how much noise it adds.
4. **"Can checkout handle 100 saved addresses?"** — Open the address book
   modal. Scroll. Search. Select. Does it work?
5. **"What does a $0 order look like?"** — Load the Free Swatches preset.
   Go through checkout. See how the confirmation page adapts.
6. **"How does Pottery Barn Kids checkout differ from Pottery Barn?"** —
   Switch brands. The answer is visible in 2 seconds.

---

## 11. Usability Debt We've Found

No checkout is perfect. Here's what Patina makes visible, even when it doesn't
solve all of it:

### Addressed in Patina
- Inventory resolution has no guided flow today → Patina's flyout solves this
- Gift options are buried or absent → Patina surfaces them as a clear button
- Delivery dates are vague ("5–10 business days") → Patina shows concrete dates
- Brand consistency is hard to verify → Patina renders all 9 brands identically
- Rush shipping eligibility is unclear → Patina shows item-level blocker callouts

### Open Questions for Production
- **Address validation** — Should invalid addresses be caught before Place Order,
  or is post-order correction sufficient?
- **Save for Later persistence** — How long should saved items persist? Across
  sessions? Across devices?
- **Multi-ship complexity** — Per-item address assignment works, but is the UI
  approachable for customers shipping to 3+ addresses?
- **Split payment discoverability** — Is "Split Tender" discoverable enough,
  or do customers not know they can use two cards?
- **Cart abandonment recovery** — Patina saves cart state in-session.
  Production needs cross-session persistence and email recovery flows.

---

## Closing Thought

The best usability work is invisible. When checkout just *works* — when the
customer never pauses, never squints, never wonders "did that save?" — that's
hundreds of small decisions made well.

Patina makes those decisions visible, debatable, and testable. Not every
decision here is correct. But every decision is *there*, in a form that can
be clicked, felt, and improved. Try getting that from a wireframe.
