# Why It Feels Real

> The details no one asked for — but everyone notices.

---

## Why It Feels Real

People use Patina for five minutes and forget they're looking at a simulation. That's
not an accident.

The philosophy is simple: **an environment that feels fake teaches you nothing about real
checkout.** Every shortcut — hardcoded data, placeholder images, static dates — trains
stakeholders to dismiss what they're seeing. Patina takes the opposite approach: make
everything feel authentic, and the conversations shift from "imagine if this were real"
to "why doesn't ours do this?"

---

## The 1% Rule

One out of every hundred checkouts encounters an inventory problem.

This was intentionally built into Patina. In real checkout, stock availability is never
static — items sell out mid-session, warehouses run partial counts, suppliers revise
delivery timelines. These aren't edge cases. They're the constant background noise of
commerce, and any environment that ignores them teaches stakeholders the wrong lesson:
that checkout is a clean, predictable path. It isn't. So Patina simulates the randomness.

Not every time. Not on command. Just... sometimes. A random item becomes unavailable,
or backordered, or partially out of stock. The trigger fires at checkout transition —
the exact moment a real inventory check would happen. In Patina mode, the Concierge
Panel slides in — a warm, conversational experience that feels like a personal shopper
handling the problem. "We noticed a change with one of your items. Here's what we
recommend." No red badges, no clinical language. Just a solution, already prepared.
In Today the standard resolution flyout appears instead.

The probability is weighted to match real-world distribution:

| Problem type | Frequency | Why this ratio |
|---|---|---|
| Item no longer available | 35% of incidents | Most common — popular items sell through |
| Backordered (30–90 days) | 30% | Supplier delays, seasonal demand spikes |
| Partial stock remaining | 20% | Warehouse has some but not enough |
| Multiple problems at once | 15% | Real carts often have more than one issue |

Smart guards keep it realistic: the trigger never fires on scenario carts (those have
their own flyout controls), never affects carts with fewer than 2 items, never marks
donations as unavailable, and never makes *all* items unavailable — because that doesn't
happen in real life either.

This means a stakeholder doing a live demo has a small but real chance of encountering
inventory resolution *without expecting it*. That moment — the surprise, the "wait, what
just happened?" — teaches more about the feature than any scripted walkthrough. It's
the difference between seeing a fire drill and smelling smoke.

---

## Every Session Is Different

No two visits to Patina are identical.

**A random persona greets you.** Each page load picks from 17 named personas — Sarah
Mitchell, James Hartwell, Elena Vasquez — each with a unique name, rewards tier, and
default address. You're never "User #1." You're a person with a history.

**Delivery dates are generated, not hardcoded.** Every item calculates its own delivery
window based on delivery type: 3–7 days out for standard shipping, 14–28 days for White
Glove. The dates are always relative to today, always realistic, always different.

**Empty cart headlines rotate.** 2,500+ unique headlines shuffle on every visit — different
per brand, different per Atelier patina. No two empty carts say the same thing. The
headlines aren't random words; they're written in each patina's voice.

**Cart presets randomize.** The Quick Cart preset picks 3–8 random items with random
quantities. Holiday event carts randomize items and sale percentages (20–35% off). Same
preset, different cart, every time.

---

## Context That Remembers Who You Are

Some features feel real because they don't require you to explain yourself.

**Registry completion auto signs in.** When the "Complete the Registry" preset loads,
Patina automatically signs in as Nadia Graham — the registrant. This isn't a convenience
shortcut. It's the correct behavior. Registry completion requires authentication: the
discount, the completion window, the availability banner, the whole feature depends on
being signed in as the person who owns the registry. A demo that loads the completion
cart in guest mode is a demo that proves the feature is broken. So the preset carries
the registrant's identity with it, and the app signs in automatically when the preset
loads — via the Cart Builder, via the URL parameter `?preset=registryCompletion`, and
via the dev API. Three entry points, same outcome.

**The banner knows the occasion.** The registry completion section header reads "YOUR
WEDDING REGISTRY" — derived from the `registryOccasion` field on the cart item. It
doesn't say "Completing Nadia & Graham's registry." The registrant knows whose registry
it is. It's theirs. Treating them like a visitor who needs to be told the registrant's
name is a failure of context awareness.

**Availability problems surface before checkout.** By the time a registrant reaches
checkout, inventory state is already known from the cached layer. The completion banner
surfaces every affected item — NLA, backorder, excluded — at the cart, with images and
names and specific copy about what actually happens to each one. Nothing surfaces for
the first time on the payment screen.

---

## Patterns That Feel Organic

Some behaviors aren't random — they're *cyclical*, which feels more natural than true
randomness.

**Social proof appears on every third item.** "Over 12 people recently added this to
their cart." Then nothing for two items. Then "Over 35 people recently added this."
The numbers cycle through 12, 20, 35, 50, 8. Not random — rhythmic. The way a real
e-commerce site staggers its nudges.

**Low stock urgency appears on every fourth item.** "Only 2 left — order soon." The
stock counts cycle: 2, 3, 1, 5, 4. Always believable. Never on gift cards or donations
(because that would be absurd).

**Personalization varies by position.** The first personalized item gets Classic Script
in Navy. The second gets Block Letters in Gold. The third gets Garamond in Black. Eight
designs, eight texts, four colors — cycling by item index. Every personalized item looks
different without any explicit randomization.

---

## Addresses That Scale With the Persona

Consumer personas get 100 generated US addresses. B2B trade accounts get 537 — because
a real trade buyer ships to hundreds of client sites, job sites, and warehouses, and
real data never comes in round numbers.

Every address has real street patterns, real Bay Area zip codes, a 30% chance of an
apartment number, and a random phone number. The entire array is Fisher-Yates shuffled
per session, then the first address is stamped with the session persona's name.

Why these numbers? Because the address book modal needs to demonstrate scrolling, search,
A-Z navigation, and selection at scale. Five addresses is a toy. A hundred is a workflow.
Five hundred is a business.

---

## Simulated Friction

**Gift card balances are random.** Apply a gift card and the balance comes back between
$50 and $500. Sometimes it covers the order. Sometimes it doesn't. The partial-payment
math has to work either way.

**Chat responses have typing delay.** The furniture checkout chat widget pauses 1–2
seconds before responding — long enough to feel like someone is thinking, short enough
to not feel broken.

**Backorder dates are plausible.** When the 1% inventory problem triggers a backorder,
the restock date is 30–90 days out. Not "tomorrow" (unrealistic) and not "next year"
(unhelpful). The range matches real WSI backorder timelines.

---

## Credit Cards That Know Who You Are

Saved payment cards aren't grey rectangles with a Visa logo. Each card renders as a
unique SVG with the brand's wordmark and a randomized color palette — cobalt and cream,
slate and gold, warm terracotta. They look like real cards in a real wallet.

But the intelligence goes deeper than aesthetics. The rewards banner in the order summary
reacts to *who you are* and *how you're paying*:

| Scenario | Banner |
|----------|--------|
| Gold member paying with Key Rewards Visa | "Thank you for being a Gold Member — earning 5% ($X) back on this order" |
| Gold member paying with a different card | "Use your Key Rewards Visa to earn 5%" — a nudge to switch |
| Silver member | "Earn 10% back with a new Key Rewards card" — upgrade prompt |
| Guest / non-member | New card acquisition offer |

The banner doesn't just change copy — it changes urgency, tone, and the credit card
art it displays. A Gold member using the wrong card sees their Key Rewards Visa tilted
at a jaunty angle with a gold gradient ribbon, silently asking to be picked. The math
updates in real time: switch cards, and the earn rate recalculates instantly.

Split payment adds another layer. Split across two cards, and if *either* is a Key
Rewards Visa, the entire order earns at the 5% Gold rate — because that's how the real
program works. The banner knows. The math knows. The free shipping knows (WS only,
cardholder benefit, triggered by card *selection* not dollars charged).

These aren't edge cases. They're the scenarios that trip up real checkout implementations
— and the ones stakeholders never think to ask about until they see them working.

---

## Address Verification That Catches What Humans Miss

When a customer enters a shipping address, Patina runs it through a simulated AVS
(Address Verification System) with three outcomes — the same three outcomes production
checkout encounters from USPS CASS, Melissa, or SmartyStreets:

| Outcome | What triggers it | What happens |
|---------|-----------------|--------------|
| **Verified** | Address passes all checks | Silent pass. Checkout proceeds. No modal. |
| **Close Match** | Casing errors, ZIP mismatch, missing suffix | Side-by-side modal: "You entered" vs. "We suggest." Customer picks one. |
| **Not Found** | Gibberish city, `00000` ZIP, invalid patterns | Gate modal: "We couldn't verify this address." Edit or proceed at own risk. |

The close-match detection isn't a coin flip. It inspects specific patterns:

- **Casing**: "san francisco" triggers a suggestion of "San Francisco." All-lowercase
  street addresses get proper-cased.
- **ZIP mismatch**: Enter "San Francisco, CA 10001" and AVS suggests 94102. The system
  knows the correct prefix for 20 major US cities.
- **Missing suffix**: "123 Main" gets a suggested " St" appended. Twelve standard
  suffixes are recognized.
- **State conflict**: Enter "San Francisco, TX" and it quietly corrects to CA.

The `changes` array tracks exactly which fields differ, so the modal bolds the
corrections. A customer who typed everything correctly never sees the modal at all —
the verified path is invisible. That's the point: real AVS is silent when things are
right and helpful when they're wrong.

---

## Shipping Restrictions That Actually Block

PO Box addresses and Alaska/Hawaii furniture shipments aren't warnings with an override
button. They're gates.

**PO Box detection** uses regex pattern matching (`P.O. Box`, `PO Box`, `Post Office Box`,
with or without periods and spaces). When a PO Box is detected, the entire order is
blocked — no carrier delivers to PO Boxes. The copy is direct: "We're unable to deliver
to PO Box addresses. Please provide a street address."

**Alaska/Hawaii furniture restrictions** are item-specific. Standard parcel items ship
fine. But White Glove and Doorstep delivery items are blocked because the freight
carrier network doesn't serve those states for in-home delivery. The system identifies
exactly which items can't ship, names the state, and provides a phone number for the
customer to explore alternatives. Non-furniture items in the same cart proceed normally.

These aren't theoretical rules buried in a FAQ. They fire when you enter the address.
The customer sees them before they waste time filling out payment.

---

## Rush Shipping That Knows Why It Can't

Next-day shipping is order-level: every item must qualify, or the option doesn't appear.
Eight delivery types are ineligible, and each has a specific reason:

| Delivery Type | Why it can't rush |
|---------------|------------------|
| White Glove | Carrier-scheduled furniture delivery, 2-4 week lead time |
| Doorstep | Freight carriers, not next-day capable |
| Perishable | Route-based food delivery with its own CYODD scheduling |
| Digital | No physical shipment |
| Free Swatch | Vendor-fulfilled, not expeditable |
| BOPIS | In-store pickup — shipping speed doesn't apply |
| Ship to Store | Store transfer logistics |
| Backorder | Item isn't in stock — can't rush what doesn't exist |

When a cart contains even one ineligible item, the rush option is hidden and a blocker
callout lists every offending item by name with its specific reason. A sofa and a candle
in the same cart? The candle could ship next-day, but the sofa can't, and the sofa
blocks the entire order. The callout explains why, item by item.

The rush surcharge is $27.50, added on top of the standard parcel rate.

---

## Clearance Prices That End in .97

Every clearance price snaps to a `.97` ending. This is a real WSI pricing convention —
walk into any Williams-Sonoma store and check the clearance tags. Patina replicates it
exactly.

The math: take the discounted price, round to the nearest dollar, subtract three cents.

| Original | Clearance % | Raw discount | After .97 snap |
|----------|-------------|-------------|----------------|
| $299.00 | 40% off | $179.40 | $178.97 |
| $89.00 | 50% off | $44.50 | $44.97 |
| $449.00 | 30% off | $314.30 | $313.97 |

This matters because stakeholders who see "$179.40" on a clearance item *know* it's
fake. The people reviewing this prototype work in retail. They've seen clearance tags
their entire careers. The `.97` ending is subliminal credibility — they don't notice it
consciously, but they'd notice if it were wrong.

---

## Discounts That Don't Stack

Only one discount type applies per item. This is the real WSI rule, and Patina enforces
it with explicit priority:

1. **On Sale** (percentage off MSRP)
2. **Clearance** (percentage off, snapped to .97)
3. **Outlet / Open Box** (percentage off for returned/display items)
4. **Registry Completion** (15% off, system-applied)

Registry completion is last in the chain — it only fires when no other discount is
active. A clearance rug doesn't get an additional 15% off because the registrant is
completing their registry. The clearance price wins. This prevents the discount-stacking
exploits that plague real checkout implementations where promo + sale + completion can
pyramid into absurd totals.

The exclusive groups extend beyond pricing: delivery methods are mutually exclusive
(White Glove, Doorstep, BOPIS, Ship to Store, PUNC — pick one), and promo status
toggles (eligible vs. excluded) are binary. The Cart Builder UI disables conflicting
options in real time — select White Glove and the Doorstep toggle greys out.

---

## Payment Errors That Feel Like Payment Errors

Clicking "Place Order" with a decline simulation active doesn't show a generic red
banner. It shows a payment-specific error with the kind of detail a real processor
returns:

- **Card Declined**: The card was rejected by the issuing bank. Suggests trying another
  card or contacting the issuer.
- **CVV Mismatch**: The security code doesn't match the card on file. Asks the customer
  to check the back of their card.
- **Insufficient Funds**: The card doesn't have enough balance. Suggests a different
  payment method.
- **Session Timeout**: 30 seconds of inactivity on the checkout page triggers an
  expiration overlay — the same behavior real checkout uses to protect payment sessions.
  The overlay offers to refresh or return to cart.
- **Server Error**: A full 500 crash recovery screen with a simulated error reference
  code.

Each error type adapts its copy across all 38+ patinas. Wasteland doesn't say "Oops,
something went wrong." It says something appropriate to a post-apocalyptic wasteland.
The error codes are randomized hex strings (`ERR-` prefix) — realistic enough that
a QA engineer would believe them.

---

## Swatch-Only Checkout

When every item in the cart is a free swatch (fabric samples, material samples),
Patina auto-detects the $0 cart and routes to a streamlined flow. No payment section
renders — because there's nothing to charge. The customer provides a shipping address
and that's it.

The order confirmation shows a swatch-specific headline ("Your free swatches are on
the way!") and the order number starts with `7` instead of the usual `9` prefix —
matching the real WSI convention where swatch orders use a different numbering series
than merchandise orders.

When a cart has a mix of swatches and regular items, only the swatches are removed after
the swatch checkout completes. The remaining items stay in the cart for a separate
purchase. This mirrors the real behavior: swatch orders and merchandise orders are
separate fulfillment streams.

---

## Doorstep Delivery Probability

Not every piece of furniture can be left at the curb. Some items flatpack and ship in
a box. Others are solid wood and require in-home setup. Patina simulates this with
per-item-type probability tables and a seeded hash that makes the result deterministic
per product:

| Item Type | Doorstep Probability | Why |
|-----------|---------------------|-----|
| Sofa | 0% | Always upholstered, always needs White Glove |
| Rug | 95% | Rolled in a tube — almost always doorstep-eligible |
| Bookcase | 80% | Classic flatpack candidate |
| Desk | 75% | Majority flatpack well |
| Dresser | 55% | Casegoods — depends on construction |
| Accent Chair | 35% | Many are upholstered |
| Bed Frame | 30% | Panel beds flatpack; upholstered headboards don't |
| Chandelier | 15% | Fragile, requires installation |
| Dining Table | 10% | Rarely flatpacked — usually heavy solid wood or marble |

The seeded hash (`seededRandom`) converts the item's SKU into a stable number between
0 and 1. Same product, same result, every render. A specific bookcase is always either
doorstep-eligible or White Glove-only — it never flickers between sessions. This is
how the real PIP (Product Information Page) works: eligibility is stored on the product
record, not computed randomly at checkout.

Made-to-order items bypass the table entirely — custom fabric, long lead time, always
White Glove.

---

## Financing vs. Rewards — A Real Tradeoff

Orders over $750 with a Key Rewards credit card surface a choice that real WSI
cardholders face: **earn 5% back in rewards** or **get 12 months at 0% APR financing**.
They're mutually exclusive. The customer picks one.

This isn't a theoretical feature buried in terms and conditions. It's a live decision
point in the checkout flow — a card selector with clear copy explaining the tradeoff.
Pick rewards and the earn amount updates in real time. Pick financing and the monthly
payment calculates instantly. Switch cards and the option disappears (non-CBCC cards
don't qualify).

The $750 threshold, the 5% earn rate, the 12-month term — all match the actual Key
Rewards Visa program. A stakeholder who holds that card recognizes the numbers
immediately.

---

## Promo Code Validation with Simulated Latency

Enter a promo code and there's a 400ms pause before the result appears. Not because
the system needs time to think — because real promo validation hits a server, and
instant results feel fake.

Six demo codes are available:

| Code | Type | Discount |
|------|------|----------|
| SAVE10 | Percent | 10% off |
| SAVE20 | Percent | 20% off |
| WELCOME15 | Percent | 15% off |
| SHIP4FREE | Free shipping | $0 shipping |
| TAKE25 | Flat | $25 off |
| VIP50 | Flat | $50 off |

Invalid codes get a helpful error: "Hmm, that code didn't work. Try SAVE10, SAVE20,
or WELCOME15." One code per order — entering a second replaces the first.

Promo codes are mutually exclusive with three system-applied discounts:
- **Registry completion** (15%) — the system-applied `_REGCOMP15` takes precedence
  when the registrant is in the completion window.
- **B2B tier pricing** (5-20%) — trade accounts get automatic tiered discounts that
  can't stack with manual promos.
- **Associate discount** (40%) — employee pricing. Attempting to enter a promo code
  while signed in as an associate returns: "Promo codes cannot be combined with your
  associate discount."

These mutual exclusivity rules are the kind of edge cases that break real checkout
implementations when the promo engine doesn't know about the loyalty engine. In Patina,
they're wired together.

---

## Persona Carts That Tell Stories

Patina ships 44 named personas across three tiers — consumer, B2B trade, and associate
— each with a hand-curated cart that reflects their backstory.

Sarah Mitchell is a marketing director in San Francisco who treats her home like a
portfolio piece. Her cart is a full Pottery Barn living room refresh: Turner Square Arm
Sofa, Wells Tufted Armchair, Chunky Wool Jute Rug, Parker Recycled Glass Table Lamp
(qty 2), Belgian Flax Linen Pillow Cover (qty 4, gift-wrapped), and a Cozy Recycled
Sherpa Throw. Every item has a real product name from the PB catalog.

James Hartwell is a high school English teacher in Portland who agonized over his dining
room for six weeks. His cart has a Benchwright Extending Dining Table, Calais Upholstered
Dining Chairs (qty 4), an Adeline Tufted Wool Rug, an Aubrey Tall Bookcase, and a
Paxton Glass 8-Light Pendant. He's Silver tier. He doesn't have a Key Rewards card.

These aren't random product IDs. Each persona's `whatItTests` field documents exactly
which checkout features the cart exercises: Gold tier rewards, CBCC free shipping on WS,
0% APR financing, multiple WG deliveries, chandelier measure guide, non-Key Rewards
card. A QA tester loading James Hartwell's cart knows they're testing Silver tier + WG
delivery + chandelier measurement guide without reading any documentation.

The items are resolved against the persona's primary brand catalog at runtime. Switch
brands and the product names change, but the cart structure — the story — stays the same.

---

## Voice-Matched Copy Across 38 Patinas

12,917 lines of `patinaCopy.js`. 353 keys per patina. Every user-facing string — every
button, heading, error message, description, and tooltip — is written in the patina's
voice.

The copy system is a two-layer lookup: `getPatinaCopy(DS, key)` resolves a key against
the active patina's copy block; `getPatinaTone(DS)` returns the patina's typographic
and stylistic rules (font family, casing, punctuation, warmth level, formality). Together
they ensure that a modal opened in Wasteland doesn't read like it was written for Meadow.

Here's the same action across five patinas:

| Key | Polished | Meadow | Wasteland | Mainframe | Bubblegum |
|-----|----------|--------|-----------|-----------|-----------|
| `cart.removeItem` | Remove | Set Aside | DISCARD | `> DEL` | Bye-bye! |
| `checkout.placeOrder` | Place Order | Complete Your Gathering | EXECUTE_ORDER | `SUBMIT_TXN` | Let's Go! |
| `checkout.orderSummary` | Order Summary | Your Gathering | MANIFEST | `SYS_TOTAL` | The Deets |
| `cart.emptyHeading` | Your cart is empty | The meadow awaits | NOTHING_REMAINS | `NULL_CART` | Nothing here yet! |
| `checkout.errorDecline` | Card declined | Oh dear, that didn't go through | PAYMENT_REJECTED | `ERR: CARD_DENIED` | Uh oh, that card didn't work! |

This isn't a find-and-replace rebrand. Each patina's copy is written from scratch to
maintain internal consistency. Wasteland is terse, uppercase, clinical. Meadow is warm,
lowercase-feeling, uses nature metaphors. Mainframe is monospaced terminal output.
Bubblegum is enthusiastic and exclamation-heavy. When a stakeholder switches patinas,
the entire personality of the checkout shifts — not just the colors and fonts.

---

## Real Shipping Rate Tables

Shipping costs aren't placeholder flat fees. They're computed from rate tables modeled
on the real WSI shipping info page:

**Standard parcel** (order-total tiers):

| Order Total | Rate |
|-------------|------|
| Up to $15 | $6 |
| $15.01 - $25 | $9 |
| $25.01 - $45 | $11 |
| $45.01 - $65 | $15 |
| $65.01 - $90 | $18 |
| $90.01 - $125 | $20 |
| $125.01 - $200 | $25 |
| $200.01 - $300 | $30 |
| $300.01+ | 10% of merch total |

**White Glove** (flat rate per order, unlimited items):

| Zone | Up to $999 | Over $999 |
|------|-----------|-----------|
| Local (0-50 mi) | $179 | $279 |
| Metro (51-99 mi) | $199 | $299 |
| Regional (100-199 mi) | $229 | $379 |
| National (200+ mi) | $309 | $429 |

**Doorstep** (flat rate per order, 3 tiers):

| Zone | Up to $499 | Up to $999 | Over $999 |
|------|-----------|-----------|-----------|
| Local | $59 | $79 | $179 |
| Metro | $69 | $99 | $199 |
| Regional | $99 | $129 | $279 |
| National | $159 | $209 | $309 |

Speed multipliers: Expedited is 1.75x base. Express is 3x. Next-day adds $27.50.
BOPIS, digital, free swatches, and ship-to-store are $0. Tax is SF combined rate:
8.75%.

ZIP codes map to zones using 3-digit prefixes: 941 (San Francisco) = local, 950
(San Jose) = metro, 900 (Los Angeles) = regional. Unknown prefixes default to national.
The zone lookup uses the same warehouse-origin model as the real delivery route system.

A stakeholder who ships furniture to SF sees a $199 White Glove fee. Ship the same
order to New York and it's $429. They don't need to be told this is realistic — the
math tells them.

---

## Brand-Aware Scenario Resolution

The NLA, Backorder, Partial, and Worst Case scenarios aren't hardcoded to Pottery Barn
products. Each scenario is a template of item types and availability patterns, resolved
at runtime against whichever brand is active.

The NLA scenario template says: "1 accent chair (available, on sale), 1 rug (available,
White Glove), 2 candles (available), 1 vase (NLA)." Switch to West Elm and the accent
chair becomes a Mid-Century Chair, the rug becomes a Watercolor Trellis Rug, and the
candle becomes a Citrus Cedarwood Candle — all pulled from WE's catalog via
`getRandomProduct(brandId)`.

Templates use common item types (rug, candle, vase, accent chair, pillow, throw) that
exist across most brands for maximum compatibility. If a brand doesn't carry a specific
type, the slot resolves to whatever the catalog has. The result: every brand gets a
complete, visually distinct scenario cart that exercises the same inventory resolution
patterns.

Switching brands mid-session re-resolves the scenario. The items change. The prices
change. The product images change. The availability problems stay the same. A VP
watching a demo can see the exact same NLA resolution flow in Pottery Barn and then
in West Elm — same UX, different products — without any manual setup.

---

## Why This Matters

Every one of these details exists for the same reason: **to make stakeholder
conversations productive.**

When a VP sees a hardcoded "Delivery: 3-5 business days" on every item, they think
about Patina. When they see "Get it by Apr. 10 - Apr. 24" on a sofa and
"Get it by Apr. 2 - Apr. 5" on a throw pillow — dates that change every visit —
they think about the *experience*. They stop evaluating Patina and start
evaluating the checkout.

That shift — from "is this demo realistic?" to "should our checkout work this way?" —
is the entire point.
