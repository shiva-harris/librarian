# ATELIER-PERSONAS.md — Thematic Test Personas for Experimental Patinas


> Created: 2026-03-22 | Last updated: 2026-03-29 | v1.0.7.5

These are **not** the 16 production personas in `docs/ux/PERSONAS.md`. Those represent real WSI customer archetypes for testing standard checkout flows. These personas live inside each patina's world — characters whose backstories match the aesthetic they're testing. They exercise the same checkout flows but through a thematic lens that makes patina demos more memorable and test runs more fun to read.

Every persona maps to a real WSI brand, a real cart preset, and a real checkout flow. The emails are fictional but follow the `@example.com` / `@b2b.com` domain convention where it matters for account type routing.

---

## Meadow

Wildflowers and warm light. Soft, pastoral, unhurried.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Fern Thistle | `bloom@meadowfarm.org` | Pottery Barn Kids | `nursery` | Signed-in, full checkout | Gift registry display modes (badge, grouped, card), gift message modal. Nesting season on the farm. |

**Fern Thistle** runs a small flower farm outside Asheville and is expecting her first child in July. The nursery needs everything — crib, rocker, changing table, mobiles, soft things in every shade of sage. Half the items are from her registry, tagged by friends and family. Tests the gift registry display across all three modes (ribbon badge, grouped by registrant, full card) and the gift message modal for items marked as gifts.

---

## Zen

Empty space is the point. Less is the whole philosophy.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Ren | `one@silence.jp` | West Elm | `studioApartment` | Signed-in, full checkout | Minimal cart (1-2 items only). Tests checkout with the smallest possible order — no delivery groups, no complexity, just one object and the space around it. |

**Ren** owns four things. A mat, a cup, a lamp, and a kettle. The kettle broke. He's replacing it — just the kettle, nothing else, no upsells, no "you may also like." He will remove items from the studio apartment preset until only one remains. Tests the single-item checkout: no delivery group headers, no order summary complexity, no cross-sell noise. The Zen patina's vast whitespace should make a single item feel intentional, not empty.

---

## Bubblegum

Candy colors, bouncy energy, zero cynicism.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Zoe Sparkle | `sparkle@candy.fun` | Pottery Barn Teen | `dormRoom` | Signed-in, full checkout | Personalization modal (monogramming on bedding, pillows). Pure enthusiasm. Every item gets a name embroidered on it. |

**Zoe Sparkle** is 16 and decorating her first solo bedroom. Everything must be pink, personalized, and perfect. She's monogramming the pillowcases, the throw blanket, and the desk organizer (which doesn't actually support monogramming, but she'll try). Tests the personalization flow in Bubblegum's candy palette: design selection, font and color picks that clash gloriously, and the moment when she discovers not every item is personalizable.

---

## Shadows

Film noir. High contrast. Venetian blinds casting stripes across everything.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Jack Malone | `private.eye@shadows.noir` | Rejuvenation | `diningRoom` | Signed-in, full checkout | Dark mode across every page (cart, checkout, confirmation). The kind of guy who drinks bourbon at his desk and notices when contrast ratios are wrong. |

**Jack Malone** is a private investigator working out of a second-floor office above a dry cleaner. The office has a desk, a chair, a filing cabinet, and a lamp that flickers. He's replacing the desk — the old one has a bullet hole in the drawer. Rejuvenation because everything in his world looks like it was built in 1947. Tests dark mode rendering across the full checkout flow: every page, every modal, every hover state. If any text disappears into the shadows, Jack notices.

---

## Mainframe

Green phosphor on black. Blinking cursors. Everything is a terminal command.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| root | `root@mainframe.sys` | Williams-Sonoma | `cozyKitchen` | B2B checkout | B2B procurement flow, corporate account. Requisitioning a coffee maker and a knife set for the server room break area because the team hasn't left the building in three days. |

**root** is a sysadmin who has been awake for 38 hours. The migration is almost done. The break room has instant coffee and a butter knife. This is unacceptable. They're ordering a proper coffee maker, a knife set, and a cutting board through the corporate procurement system. Tests B2B checkout in a monospace, terminal-styled patina: PO number entry, business address, selective item checkout.

---

## Slab

Brutalist concrete. Heavy, raw, unapologetic geometry.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Mies van der Beton | `concrete@slab.build` | West Elm | `homeOffice` | Signed-in, full checkout | Full checkout flow. An architect who only buys furniture that looks like it was poured from a mold. Every piece must have right angles. |

**Mies van der Beton** (legal name: Michael Benton, but he changed it after architecture school) designs buildings that look like parking garages on purpose. His home office has a concrete desk, a steel chair, and nothing else. The West Elm home office preset is the closest he'll get to furniture that meets his standards. Tests the full checkout in Slab's heavy typographic style: cart through confirmation, every section rendered in the brutalist aesthetic.

---

## Bauhaus

Form follows function. Primary colors. Geometric precision.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Prof. Greta Funktional | `form@bauhaus.edu` | Rejuvenation | `diningRoom` | Signed-in, full checkout | Full checkout flow. A design professor who evaluates every UI element for whether it earns its space. If a button has a drop shadow, she writes a letter. |

**Prof. Greta Funktional** teaches Design Theory at the Rhode Island School of Design. She's furnishing the faculty dining room with pieces that are "honest about their materials." Rejuvenation's arts-and-crafts heritage satisfies her requirement that furniture acknowledge its own construction. Tests the full checkout in Bauhaus's geometric, primary-color-accented style. She will notice if any element is decorative without being functional.

---

## Solarpunk

Optimistic futures. Green technology. Community over consumption.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Sage Collective | `green@solarpunk.coop` | Green Row | `livingRoom` | Signed-in, full checkout | Green Row brand-specific features and copy. A community organizer furnishing a co-op common room with sustainable materials. |

**Sage Collective** is not a person — it's a purchasing committee of five people who share a single checkout account for their housing cooperative. They're furnishing the common room with Green Row because the co-op bylaws require sustainably sourced materials. Tests the Green Row brand experience end-to-end: brand-specific copy, sustainable product messaging, and the full checkout flow with a brand that emphasizes environmental values.

---

## Millennium

Y2K web design. Animated GIFs. "Welcome to my homepage."

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| xXx_WebMaster_xXx | `webmaster@geocities.y2k` | Williams-Sonoma | `outdoorLiving` | Signed-in, full checkout | Full checkout flow. Hosting a millennium party (25 years late) and needs a grill, string lights, and everything from the outdoor entertaining preset. |

**xXx_WebMaster_xXx** peaked in 1999 and has been trying to recapture that energy ever since. They're throwing a Y2K-themed backyard party — millennium bug costumes, a Napster playlist, and a buffet that requires a serious grill. The outdoor living preset covers the hardware; the Millennium patina covers the vibes. Tests the full checkout flow in a retro web aesthetic: cart building, delivery scheduling for outdoor items, and an order confirmation that should probably have a visitor counter.

---

## Broadsheet

Newspaper typography. Serifs. Column layouts. Above the fold.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Margaret Aldrich | `editor@broadsheet.press` | Mark and Graham | `giftBasket` | Signed-in, full checkout | Gift card modal (physical + eGift), personalization modal (monogramming). An editor-in-chief buying dignified gifts for the editorial board. |

**Margaret Aldrich** is the editor-in-chief of a literary magazine that still publishes in print. She buys end-of-year gifts for her editorial board — monogrammed notebooks, engraved pens, gift cards tucked into hand-written notes. Every gift gets a personal message. Tests the gifting pipeline in Broadsheet's editorial typography: personalization modal for monograms, gift card modal for both physical and eGift cards, and gift message composition.

---

## Galleria

Ultra-minimal luxury editorial. Vast whitespace. Hairline borders. Uppercase micro-labels.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Dominique Blanc | `curator@galleria.art` | West Elm | `mainBedroom` | Signed-in, full checkout | Full checkout in Galleria's editorial layout. A gallery curator with an eye for negative space. Tests whether the ultra-minimal patina renders every checkout step without losing information in all that whitespace. |

**Dominique Blanc** curates a contemporary design gallery in Chelsea. Their apartment is indistinguishable from the gallery — white walls, a single statement piece per room, and lighting that cost more than the furniture. The primary bedroom preset maps to their approach: a bed, nightstands, a lamp, and empty space that does the heavy lifting. Tests Galleria's layout slots across the full checkout: the editorial cart, the stripped-down checkout typography, and a confirmation page where every element has room to breathe.

---

## Leather

Warm, worn, lived-in. A house that has been a home for decades.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Tom Weatherby | `home@leather.comfort` | Pottery Barn | `livingRoom` | Signed-in, full checkout | Full checkout, signed-in with saved addresses and payment. A homeowner who has been shopping at PB for 20 years. The sofa has an ass groove and he's finally replacing it. |

**Tom Weatherby** is 58 and has lived in the same house in Marin County for 22 years. He's a Pottery Barn lifer — the living room has been furnished from PB since 2004. The leather sofa finally gave out (it lasted 14 years, which he'll tell you about). He's replacing it, plus a new coffee table because the old one has ring marks from two decades of mugs without coasters. Tests the full signed-in checkout of a long-term customer: 100 saved addresses (mostly the same house, different "attention to" names for family), saved payment cards, Gold rewards tier, and the comfortable familiarity of someone who has done this many times before.

---

## Carbon Steel

Professional kitchen. High heat. Precision tools. No nonsense.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Chef Lena Sear | `chef@carbonfire.kitchen` | Williams-Sonoma | `semiProKitchen` | Signed-in, full checkout | WS-specific features: CBCC free shipping, perishable CYODD calendar, Allstate protection plans for electrics. A professional chef outfitting a kitchen with serious equipment. |

**Chef Lena Sear** runs a 32-seat restaurant in the Mission and is upgrading the home kitchen where she tests recipes. Stand mixer, food processor, professional-grade knives, and a set of carbon steel pans she'll season herself. Everything ships to her house except the stand mixer, which she'll pick up at the Corte Madera store because she wants to feel the weight before committing. Tests WS-specific checkout features: CBCC free shipping (she has the Key Rewards Visa), Allstate protection plans on electrics, the CYODD delivery calendar for any perishable add-ons, and the BOPIS pickup flow for in-store items.

---

## Cast Iron

Heirloom quality. Generational warmth. Things built to be passed down.

| Name | Email | Brand | Preset | Flow | Tests |
|------|-------|-------|--------|------|-------|
| Nana Rose | `nana@castiron.family` | Pottery Barn Kids | `nursery` | Signed-in, full checkout | Gift options (wrapping + messages), gift registry modes, gifting for grandchildren. A grandmother who buys with love and wraps with tissue paper. |

**Nana Rose** has four grandchildren and a fifth on the way. She's been the primary gift-giver at every baby shower, first birthday, and room redecoration for 12 years. She knows the PBK catalog better than most employees. Every item gets gift-wrapped, every package gets a handwritten message (digitally approximated), and half the items are from the registry. Tests the gifting and registry pipeline: gift options modal, gift message composition, registry badge display, and the particular warmth of checkout when every item is for someone you love.
