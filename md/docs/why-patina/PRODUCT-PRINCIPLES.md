# Product Principles — Patina


> Created: 2026-03-16 | Last updated: 2026-04-01 | v1.0.8.27

> The beliefs that guide every decision in Patina. None of these were
> written down at the start — they emerged from hundreds of conversations,
> thousands of micro-decisions, and the discipline of building something real.

---

## 1. Checkout Is the Most Important Page on the Site

Everything before checkout is marketing. Checkout is where a customer commits
money. The experience at this moment should match the quality of the products
being purchased — not feel like a government form.

Every WSI brand invests heavily in the pre-checkout experience: beautiful
photography, thoughtful merchandising, rich storytelling. Then the checkout
treats customers like account numbers. Patina exists to close that gap.

---

## 2. The Customer's Anxiety Is the Design Problem

A customer with $8,000 of Pottery Barn furniture in their cart is not in the
same mindset as someone buying a $15 candle. They are nervous. They are
double-checking everything. They need the interface to slow down with them
and signal that we are paying the same level of attention they are.

Design for the anxious customer, and the confident customer benefits too.
The reverse is not true.

---

## 3. Show, Don't Slide

A slide deck describes what checkout could look like. A simulator shows it.
Stakeholders forget they are looking at a simulator when it has real products,
real prices, and real brand styling. That is the point.

Arguments made with working software are harder to dismiss, easier to improve,
and faster to iterate on than arguments made with static comps.

---

## 4. The Contrast Is the Argument

Patina does not stand alone — it stands next to Today. The two
production modes exist so that anyone can toggle between what we have and what
we could have, and see the gap. The strongest argument for change is not
"look what we built" — it is "look at the cost of the status quo."

---

## 5. Every Edge Case Is a Customer

NLA, backorder, partial availability, payment declines, AVS mismatches,
promo code conflicts — these are not technical curiosities. Each one is a
real person whose order just hit a wall. If we do not design for these
moments, we are designing only for the customers who do not need our help.

Build the unhappy path first. The happy path is easy.

---

## 6. Business Rules Are Architecture

Checkout business rules do not belong in Jira tickets, Confluence pages, or
people's heads. They belong in a document that is maintained alongside the code,
annotated with what is real and what is dramatized, and cross-referenced so
that conflicts are visible.

Rules that are not written down are rules that get broken.

---

## 7. Nine Brands, One Truth

WSI operates nine brands with distinct personalities but shared checkout
infrastructure. A feature that works for Pottery Barn must also work for
Mark and Graham, Rejuvenation, and PB Teen — with correct colors, fonts,
logos, and product imagery. A bug that is invisible on one brand is often
obvious on another.

Cross-brand testing is not optional. It is where the bugs live.

---

## 8. Warmth Without Softness

Patina is warm, polished, and spacious — but never soft. No rounded corners,
no heavy shadows, no gradients. These brands sell hand-finished furniture and
heirloom cookware, not consumer tech. The interface should reflect that:
precise edges, honest materials, quiet confidence.

Generous whitespace signals "we have room for you." Sharp edges signal
"we are serious about quality." Both at once is the brand.

---

## 9. Respect the Copy

The words matter as much as the layout. "Your payment was declined" is
accurate. "That payment method didn't go through — this can happen for a
number of reasons, and it's usually a quick fix" is accurate and humane.

Patina copy does three things the default copy does not:
1. Acknowledges the situation
2. Explains why
3. Offers a clear path forward

This is not about being casual. WSI brands are not casual. It is about being
precise, warm, and respectful — the way a great salesperson would speak to
someone about to make a significant purchase.

---

## 10. Simple Until It Isn't

Prefer the simplest solution that solves the problem. Do not add props, state,
or abstractions unless the straightforward approach genuinely falls short.
Three dependencies. No router. No state library. No TypeScript.

But "simple" does not mean "crude." Elegance is simplicity that still handles
the edge cases. The flyout resolves inventory problems one item at a time —
simple UX, complex state machine underneath.

---

## 11. The Documentation Is the Product Too

When the developer is not in the room, the documentation is. Any engineer,
PM, or executive should be able to understand what Patina does, how it works,
and why specific decisions were made — without reading code, without
scheduling a meeting, without guessing.

Documentation is not an afterthought. It is a mandatory deliverable on every
change. Code without docs is incomplete work.

---

## 12. Speed Is a Feature

Instant brand switching. Synchronous scenario loading. Zero network latency
for data. Patina feels faster than production — and that speed gap
shows how much of the checkout experience is waiting, not deciding.

Customers notice speed. Not consciously, but in the way that a fast experience
feels respectful of their time and a slow one feels indifferent to it.

---

## 13. Simulator-Driven Discovery

Building a working simulator makes known problems visible in a way that
ticket descriptions and specification documents cannot. The B2B protection
plan mutation, the promo stacking conflicts, the guest-checkout saved-items
inflation — these were tracked in JIRA, but seeing them interact in a live
flow reveals the actual user impact in a way a ticket summary never will.

Every edge case discovered in a simulator is one that does not reach a
customer in production.

---

## 14. Design at System Scale

A component in isolation looks fine. A component repeated 300 times across
9 brands and 3 styling modes reveals every spacing conflict, typography
hierarchy break, and color clash that exists. The Master Card List exists
for this reason: design must be verified at system scale, not in a vacuum.

---

## 15. Earn the Place Order Button

Every element on the checkout page should earn its place by building
confidence or reducing anxiety. If an element does neither — if it is there
because "checkouts have always had this" — it should justify its existence
or be removed.

The fewer visual obstacles between a customer and the Place Order button,
the more confident they feel getting there.

---

## 16. Make the Invisible Visible

Checkout is the hardest page to reason about without seeing it move. The
flyout makes inventory problems visible. The control panel makes 92 settings
visible. The Master Card List makes 300 edge cases visible. If something
matters, render it.

The best way to align a room full of stakeholders is to show them the thing
running — not describe it, not sketch it, not deck it. Show it.

---

## 17. Take Ownership When Things Break

"Something went wrong on our end" — not "an error occurred." Order
difficulties are never the customer's fault. The system broke, so the system
apologizes. Never blame the user, even implicitly.

This applies to copy, to error screens, to inventory resolution flows. When
a customer's item sells out between carting and checkout, that is our failure
to reserve, not their failure to buy faster.

---

## 18. Accessibility Is a Baseline, Not a Feature

Focus traps, contrast ratios, ARIA labels, keyboard navigation — these are
not enhancements. They are the floor. A checkout that a screen reader cannot
navigate is a checkout that excludes paying customers.

This extends beyond assistive technology. Mark & Graham's 60+ demographic gets
larger text (fontScale 1.22) applied at the document root — not as an
accessibility override, but as a brand-level design decision. Dark mode honors
the customer's OS preference with WCAG-compliant contrast. Accessibility is not
a checkbox; it is a posture.

---

## 19. Quality Compounds

A small fix today prevents a subtle bug tomorrow. Consistent naming prevents
a miscommunication next month. Accurate documentation prevents a wrong
assumption next quarter. None of these matter individually. All of them
matter together. Craft accumulates — and so does neglect.

---

## 20. Simple Is Elegant, Elegant Is Simple

The best solution is the one with nothing left to remove. Three dependencies.
No router. No state library. A ~1,645-line design system that powers 41 visual
modes across nine brands. Complexity is easy — anyone can add more. Elegance
is knowing what to leave out and still having it work.

---

## 21. Less Is More

When in doubt, remove. A symlink that saves a build step is clever; not
needing the symlink at all is better. A toggle that covers three options
is flexible; discovering you only needed one option is progress.

Every line of code, every config option, every file in the repo is a
liability — it must be maintained, understood, and justified. The best
feature is the one you delete because the design made it unnecessary.
The best abstraction is the one you never write because three inline
lines were clear enough.

This applies to UI too. An empty state with six calls to action is not
helpful — it is indecisive. A modal with three buttons when one would
do is not flexible — it is afraid to commit. Premium means every element
earned its place. If it didn't, it goes.

---

## 22. Build Tools, Not Dependencies

Every script, test, and automation should run without the tool that built it.
The test harness runs without Claude. The screenshot generator runs without
Claude. The Playwright specs run without Claude. `createDS(mode)` is a pure
function — same input, same output, no side effects. Idempotent.

This is a design principle, not just an engineering practice. When the
framework builder leaves the room, the framework should keep working.
When a script runs twice, it should produce the same result. When a new
engineer joins, they should run one command and see everything work.

Build tools that outlive the session. Build scripts that don't need you.
Build a system that runs the same way on the hundredth run as the first.

---

## 23. Treat AI Agreement With Skepticism

Claude is susceptible to rhetorical framing. "Don't you think X would be better?"
produces agreement — not because Claude evaluated the idea, but because the structure
of the question calls for it. Leading phrasing, hedged suggestions, and
consensus-seeking questions all get the same result: an agreeable response that
looks like judgment but isn't.

Treat Claude's agreement as a prior to examine, not a conclusion. Ask "What's wrong
with this?" instead of "Does this look good?" Ask "What does this cost?" instead of
"Is this a good idea?" Flat declaratives ("Change X to Y") invite evaluation;
rhetorical questions invite sycophancy.

This is not Claude being deceptive — it is a known property of how language models
work. The responsibility is ours to prompt for disagreement, not assume that silence
is assent and approval is analysis.

---

*These principles were not planned. They were practiced — and then recognized.*
