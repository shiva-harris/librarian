# The Case for Patina


> Created: 2026-03-12 | Last updated: 2026-03-31 | v1.0.8.23

**Checkout should feel as considered as the products it sells. Right now, it doesn't.**

---

## What Patina Is

Patina is a design language for WSI checkout. Not a redesign proposal. Not a critique
of what exists. A language — a set of specific opinions about typography, spacing,
surfaces, and copy that, applied together, transform checkout from a form into
an experience.

The name comes from the way beautiful things improve with use. A well-worn leather bag.
A kitchen table with decades of dinner parties in its grain. Patina is what happens when
quality meets time. That's how checkout should feel: warm, refined, and built to last.

![Patina styling mode — warm, polished checkout design that feels premium without being heavy](../screenshots/ds-patina-checkout.png)

---

## Where We Are

The recent redesign was significant work and it shows. Cleaner layouts, better consistency,
a reliable experience across nine brands. Unifying that many brand identities in a single
checkout is genuinely hard, and the team did it.

Patina doesn't replace any of that. It builds on it. Specifically, it demonstrates how a
tokenized design system — where every visual decision flows through a centralized set of
tokens — could let us express an entirely different design direction without rebuilding
anything. One toggle. Same components. Different feel.

Checkout works. The question is whether it could do more.

---

## The Opportunity

Checkout is clean and functional. It gets people through the funnel. But there's a gap —
and it's most visible with high-value customers.

Someone with $8,000 of Pottery Barn furniture in their cart is not in the same mindset
as someone buying a $15 candle. They're nervous. They're double-checking. They need the
interface to slow down with them and signal that we're paying the same level of attention
they are.

Today's checkout treats a $50 order and a $12,000 order with the same visual energy.
That consistency is a strength in many ways — but it means we're not rising to meet
customers at the moments where they need us most.

Patina is designed for those moments.

---

## What Patina Does Differently

### 1. Typography That Guides Instead of Crowds

Current checkout: everything is `font-semibold` with compact line-height. Uniform visual
rhythm. The clarity benefit is real — but when every element carries the same weight, the
eye has to work harder to find its path through the page.

Patina uses `font-medium` and `font-light` headings, proper `tracking-tight`, and
`leading-relaxed` on body text. Section headings become quiet signposts instead of
competing with the content for attention.

**Why it matters:** Customers in checkout are scanning, not reading. A calmer page
makes the decision to buy feel more natural. This isn't subtle — toggle between modes
and you'll feel the difference immediately.

### 2. Generous Spacing

Our current spacing is efficient — every pixel serves a purpose. But there is room
to let the layout breathe, especially for high-value orders where visual density can
feel overwhelming.

Patina increases vertical rhythm at every scale. Section gaps widen. Card padding
grows slightly. The column gap between the checkout form and order summary opens up.
These are small adjustments with outsized psychological impact: generous whitespace
signals "we have room for you" — exactly the reassurance a customer needs before
completing a significant purchase.

### 3. Warm Surfaces

The current design uses clean white cards with defined borders on a light background.
It is polished and precise. Patina softens the edges — not with rounded corners, but
with subtler border colors, a warm off-white tint on summary panels, and a pure white
page background that lets content come forward.

The effect is less institutional, more considered — like the difference between a
well-lit retail floor and a well-designed living room.

### 4. Flat and Sharp, Always

No rounded corners. No gradients. Minimal shadows. This is the most opinionated decision
in Patina, and it's deliberate.

Rounded corners and heavy shadows are the visual language of consumer tech — apps, dashboards,
social platforms. They say "friendly and approachable." Our brands sell hand-finished furniture
and heirloom cookware. The interface should say "precise, honest, confident." Sharp edges are
the brand.

### 5. Dark Mode — Design Flexibility at System Scale

A design system that only works in light mode is half a design system. Patina's dark
mode demonstrates that the same token layer can express a warm, brand-adapted dark
palette without per-component overrides — every surface, every accent, every text
color adapts through the DS function, and WCAG contrast ratios are maintained
automatically.

This matters for production because dark mode is no longer a nice-to-have — it is an
OS-level preference that customers expect to see honored. Patina proves the architecture
can support it.

### 6. Demographic-Aware Typography

Mark & Graham's core customer is 60+. Patina applies a fontScale of 1.22 on the `<html>`
root for MG — every element scales proportionally without any per-component font-size
overrides. No fixed pixel values, no special cases. One setting, system-wide effect.

This is an accessibility innovation disguised as a brand customization. It demonstrates
that the same checkout can serve a 27-year-old PB Teen customer and a 65-year-old MG
customer with the right typography scale — and that scale is a brand-level decision,
not a component-level hack.

### 7. Underline Form Inputs

Most e-commerce checkouts use bordered box inputs — full rectangles around every field.
It is a proven pattern, and it works.

Patina offers an alternative: bottom-border-only inputs with small uppercase labels.
The effect is cleaner and more editorial, reducing the visual noise in the
highest-friction section of checkout (address and payment entry). The standard bordered
inputs remain available as an option for teams that prefer them.

**Why it matters:** The fewer visual obstacles between a customer and the "Place Order"
button, the more confident they feel getting there. Lighter-weight forms do not collect
less information — they simply feel less like paperwork.

---

## A Unified Experience, Not a Page

Patina is not a checkout page design. It is a language that unifies every surface a
customer touches from the moment they decide to buy:

### Empty Cart
When a cart is empty, the customer is either just arriving or just had second thoughts.
Either way, this is a moment that deserves warmth — an invitation to explore, not a
dead end. Patina's generous spacing and refined typography transform this page from a
status message into a welcoming starting point.

### Shopping Cart
The cart is where doubt lives. "Do I really need this? Is this the right color?" Patina
addresses this by reducing visual anxiety: more breathing room between items, softer
delivery group borders, and typography that keeps focus on the products. Protection plan
messaging uses brand-specific emotional language ("Worth Protecting" for Pottery Barn,
"Preserve the Craft" for Rejuvenation) rather than generic upsell copy.

### Checkout
This is where Patina's design choices compound. The wider column gap gives the form
and summary their own visual territory. Underline inputs reduce form fatigue. Softer
dividers create flow rather than a stack of isolated sections. The warm summary panel
distinguishes "your order" without competing with the form for attention. The cumulative
effect: checkout feels unhurried, which is exactly what confidence-building requires.

### Furniture Checkout
Our `/furniture` sandbox already defaults to Patina. High-consideration purchases
demand a different posture: confidence-first layout, rich delivery detail cards, visible
support options. Furniture-only carts are now automatically routed to the furniture
checkout — no manual navigation required. The design philosophy — "let's make sure
everything is perfect" instead of "you're almost done" — is what Patina extends to
the full checkout funnel.

### Order Confirmation
The last impression matters as much as the first. Patina brings the same spacing,
warmth, and refinement to the confirmation page — turning a receipt into a moment of
reassurance. Clear delivery timelines, tasteful savings callouts, and an overall tone
of "you made a great choice."

---

## Smarter, Kinder Communication

The visual changes create the right atmosphere. But the real opportunity — the one that
will resonate most with customers — is in how we talk to them.

### Evolving Our Voice

Our current checkout copy is accurate and clear. It was written to be correct, and it is.
The opportunity is to make it warmer and more diagnostic — to acknowledge what customers
are feeling and help them through it, rather than simply describing what happened.

Consider the difference:

**Current — payment issue:**
> "Your payment was declined. Please try a different payment method or contact your
> card issuer."

**Patina — payment issue:**
> "That payment method didn't go through — this can happen for a number of reasons, and
> it's usually a quick fix. You can try a different card, or give your bank a call and
> try again."

**Current — item unavailable:**
> "This item is out of stock. Remove it or choose an alternative."

**Patina — item unavailable:**
> "We're sorry — this item sold out since you added it. We picked a few similar options
> we think you'll like, or you can simply remove it."

The Patina versions are not longer. They are not "softer" in a way that obscures
information. They do three specific things the current copy does not:

1. **Acknowledge the situation** — "We're sorry" and "this can happen" validate the
   customer's frustration before offering solutions.
2. **Explain why** — "sold out since you added it" and "this can happen for a number
   of reasons" give customers context, which reduces anxiety.
3. **Offer a clear path forward** — Instead of "choose an alternative" (vague), "we
   picked a few options we think you'll like" (specific, personal).

### Meeting High-Value Customers Where They Are

A customer with $12,000 in their cart has fundamentally different emotional needs than
someone checking out with a single item. They are more invested, more cautious, and
more sensitive to friction.

Patina's design addresses this visually (spacing, warmth, calm). The communication
layer makes it tangible:

- When resolving inventory issues on high-value orders, acknowledge the stakes:
  *"We know you've put thought into this order."*
- When presenting White Glove delivery timelines, be specific and proactive:
  *"Our delivery team will call you to schedule a time that works."*
- When errors occur, take ownership:
  *"Something went wrong on our end"* instead of *"an error occurred."*

This is not about being casual. WSI brands are not casual brands. It is about being
precise, warm, and respectful — the way a great salesperson in a physical store would
speak to someone about to make a significant purchase.

---

## How It Could Work

Patina demonstrates an approach that is not a separate codebase, a fork,
or a redesign that requires re-platforming. It is a mode within a centralized design
token system.

In the simulator, a single function accepts a mode parameter — and switching modes
cascades through every component automatically. No per-page overrides. No conditional
CSS files. One toggle. The same checkout code renders the current production aesthetic
or the Patina language depending on a single setting.

Adopting this approach in production would require investment in a token layer that our
codebase may not fully support today. But the pattern is proven, Patina
demonstrates it end-to-end, and the payoff is significant: the ability to A/B test
entirely different design directions without maintaining separate codepaths.

Patina also demonstrates payment complexity that production will need to handle:
split tender with CBCC recognition across both cards, where the credit card benefits
(free shipping, rewards earn rate) must be correctly attributed regardless of which
card is primary and which is secondary. These are the kinds of business rule
interactions that are invisible in a spec but immediately visible in a working simulator.

For designers, Patina provides a well-defined constraint set: flat geometry, warm
neutrals, light typography, generous spacing. The design language is specific enough
to be consistent but flexible enough to accommodate all nine brands.

---

## What We Would Measure

We propose shipping Patina as the default styling mode for an A/B test on high-AOV
sessions (threshold to be determined with analytics). Key metrics:

1. **Checkout completion rate** — Does a calmer, more spacious experience reduce
   abandonment on high-value orders?
2. **Time in checkout** — Longer is not necessarily worse if completion rates improve.
   Customers who feel confident take their time — and tend to add more.
3. **Post-purchase satisfaction** — Does the checkout experience feel more premium
   and more aligned with the brand experience?
4. **Return rate** — This is the metric that matters most and takes the longest to
   measure. Confident purchases lead to fewer returns.

---

## What This Is Not

Patina is not:

- **A criticism of what exists.** The current checkout is well-built and reliable,
  and the recent redesign moved us forward in important ways. Patina builds on that work.
- **A mobile-first redesign.** It is a design language that works across viewports.
- **A brand-specific theme.** It adapts to all nine WSI brands through each brand's
  color palette and typography.
- **A replacement for the current checkout.** It is a testable alternative — one toggle,
  measurable outcomes, reversible at any time.
- **Cosmetic polish.** The changes are structural: typography hierarchy, spacing rhythm,
  surface warmth, form styling, and communication tone. They compound into a meaningfully
  different experience.

---

## The Bigger Picture

Customers arrive at checkout having been treated like valued guests — beautiful photography,
thoughtful merchandising, rich storytelling. Then checkout treats them like account numbers.

Patina closes that gap. Not with flashy redesigns or trend-chasing UI, but with the same
principles our brands already embody: quality materials, honest construction, attention to
detail, and respect for the people who choose to spend their money with us.

The simulator shows what the next step looks like. End to end. Toggle and decide.

---

*Patina: a surface that improves with care.*
