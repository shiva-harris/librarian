# PERSONAS.md — Patina User Personas

> Created: 2026-03-15 | Last updated: 2026-04-05 | v1.0.8.67

## Real people with real checkout problems. Sign in as any of them.

---

## How Personas Work

Every Patina session starts with a randomly selected session persona — a name, a rewards tier, and a default payment card. This persona is "you" for the session: their name appears in the sign-in banner, their address tops the address book, their rewards tier determines what loyalty banners and financing options appear.

You can override the session persona by signing in with a specific email. Three email domains trigger special account types:

| Domain | Account Type | Example |
|--------|-------------|---------|
| `@example.com` | Regular consumer (session persona) | `sarah.mitchell@example.com` |
| `@rewards.com` | Rewards tier override | `gold@rewards.com` |
| `@b2b.com` | Business/Trade account | `alex@b2b.com` |
| `@wsi.com` | WSI Associate (employee) | `jamie@wsi.com` |

Any password works for all accounts. Enter `wrong` as the password to test the error state.

> **Note on `@example.com` emails:** Typing a specific address like `sarah.mitchell@example.com` does **not** select that persona. The app generates a random session persona on sign-in — the specific local part (`sarah.mitchell`, `james.hartwell`, etc.) is ignored. Any `@example.com` address activates the regular consumer flow. Only the domain matters: `@b2b.com` for B2B/Trade, `@wsi.com` for Associate, `@rewards.com` for a guaranteed rewards tier. If you need a deterministic tier, use `gold@rewards.com`, `silver@rewards.com`, or `none@rewards.com`.

---

## Consumer Personas

These are the 10 session personas randomly assigned on each visit. Sign in via the cart page banner, the masthead account icon, or the checkout sign-in gate.

---

### Sarah Mitchell

<img src="/patina/images/personas/sarah-mitchell.jpg" width="120" alt="Sarah Mitchell headshot" />

Email: `sarah.mitchell@example.com` · Rewards: Gold · Card: Key Rewards Visa ***6839 · Also: `gold@rewards.com`

Sarah is a 38-year-old marketing director in San Francisco who treats her home like a portfolio piece. She redecorated her Pacific Heights apartment twice in three years — not because anything was wrong, but because she saw something better. She's the person who notices when a throw pillow is 2 inches off-center.

Methodical shopper. She builds carts over days, comparing across brands, then commits all at once. She always uses her Key Rewards Visa because the 5% back adds up fast at her spending level. She's earned Gold tier honestly — $4,200 in purchases last year alone.

Tests: Gold tier rewards badges, Key Rewards Visa earn rates, CBCC free shipping (on WS), 0% APR financing eligibility ($750+ orders), credit card promo banners. Sarah is your go-to persona for testing the full loyalty experience.

She has 100 saved addresses (gifts for everyone she knows). She always adds gift wrap. She's never checked out as a guest in her life.

---

### James Hartwell

<img src="/patina/images/personas/james-hartwell.jpg" width="120" alt="James Hartwell headshot" />

Email: `james.hartwell@example.com` · Rewards: Silver · Card: Mastercard ***4521 · Also: `silver@rewards.com`

James is a 45-year-old high school English teacher in Portland who buys furniture like he grades essays — carefully, with a red pen nearby. He's the guy who reads every product review, checks the dimensions twice, and still calls customer service to confirm the color is "really more of a warm gray, not a cool gray."

Deliberate shopper. One or two big purchases a year, usually timed around sales. He earned Silver tier through consistent but measured spending — the dining table he agonized over for six weeks, the reading chair he test-sat at three stores before buying online.

Tests: Silver tier messaging, non-Key Rewards card flows, standard earn rates. James shows what checkout looks like for a loyal but not top-tier customer — the middle of the funnel.

He uses the Mastercard because he's not sure the Key Rewards Visa is worth the annual fee. He always reads the fine print. Always.

---

### Elena Vasquez

<img src="/patina/images/personas/elena-vasquez.jpg" width="120" alt="Elena Vasquez headshot" />

Email: `elena.vasquez@example.com` · Rewards: Gold · Card: Key Rewards Visa ***6839

Elena is a 33-year-old UX designer at a fintech startup in Austin. She's the person who screenshots bad checkout flows and posts them on LinkedIn with "we can do better than this." (She's not wrong.) She furnishes spaces the way she designs interfaces — with intention, hierarchy, and just enough white space.

Fast and opinionated. She knows exactly what she wants, adds it to cart, and checks out in under 3 minutes. She hates unnecessary steps, unclear copy, and modals that don't close when you click the backdrop.

Tests: Gold tier + Key Rewards Visa (same as Sarah), but Elena's value is speed. She's the persona you use when you want to test the happy path — everything works, no edge cases, just a clean Gold-tier checkout from cart to confirmation.

She will absolutely notice if a button label is inconsistent between pages. She has opinions about the placement of the promo code field.

---

### David Thornton

<img src="/patina/images/personas/david-thornton.jpg" width="120" alt="David Thornton headshot" />

Email: `david.thornton@example.com` · Rewards: None · Card: Mastercard ***4521 · Also: `none@rewards.com`

David is a 52-year-old civil engineer in Denver who just bought his first house after 20 years of renting. He needs everything — furniture, lighting, kitchen stuff, bedding — and he's overwhelmed by the options. He's used to buying things at hardware stores where the checkout is "scan, pay, leave."

Reluctant shopper. His wife sends him links and he adds them to cart. He doesn't have a rewards card, doesn't want one, and closes every "Sign up for 10% off!" popup within 0.3 seconds. He's the customer who just wants to pay and be done.

Tests: No rewards tier, no Key Rewards card, no loyalty banners. David is the baseline — what does checkout look like when there's no loyalty program engagement at all? No tier badges, no earn rate messaging, no financing offers. Just a clean, unadorned transaction.

He's the most likely persona to check out as a guest. He doesn't have 100 saved addresses. He has zero.

---

### Priya Kapoor

<img src="/patina/images/personas/priya-kapoor.jpg" width="120" alt="Priya Kapoor headshot" />

Email: `priya.kapoor@example.com` · Rewards: Silver · Card: Mastercard ***4521

Priya is a 29-year-old pediatrician in Chicago who's furnishing her first real apartment after years of residency hand-me-downs. She has taste that exceeds her current budget, so she's strategic — splurging on the sofa, thrifting the side tables, and watching every West Elm sale like a hawk.

Strategic shopper. She loads carts during sales, compares the discount against her rewards earning, and calculates cost-per-use before clicking "Place Order." She's Silver tier but trending toward Gold — she just needs one more big purchase to cross the threshold.

Tests: Silver tier on the cusp of Gold, sale mode interactions, promo code stacking. Priya is the persona for testing "aspirational loyalty" — what does the experience feel like when you're close to the next tier but not there yet?

She always checks if free shipping applies before adding the promo code. She's been burned before.

---

### Michael Brennan

<img src="/patina/images/personas/michael-brennan.jpg" width="120" alt="Michael Brennan headshot" />

Email: `michael.brennan@example.com` · Rewards: Gold · Card: Key Rewards Visa ***6839

Michael is a 41-year-old attorney in Manhattan who buys furniture the way he drafts contracts — with meticulous attention to detail and a slight sense of dread about the total. His Upper West Side brownstone is impeccably furnished because his husband has exceptional taste and Michael has an exceptional credit limit.

Thorough shopper. He reads product descriptions, checks dimensions against his floor plan app, and always opts for White Glove delivery because "I'm not carrying a dresser up three flights of brownstone stairs." He's Gold tier because his orders tend to be large and infrequent.

Tests: Gold tier with White Glove delivery, large-order financing ($750+ for 0% APR), multiple delivery groups in a single order. Michael's carts are big — furniture plus accessories plus lighting — which makes him ideal for testing order summary accuracy and delivery group sorting.

He wants to see the full cost breakdown before committing. Every line item. Every surcharge. No surprises.

---

### Olivia Chen

<img src="/patina/images/personas/olivia-chen.jpg" width="120" alt="Olivia Chen headshot" />

Email: `olivia.chen@example.com` · Rewards: Silver · Card: Mastercard ***4521

Olivia is a 35-year-old product manager at a tech company in Seattle who treats home decor as a side hobby that's slowly becoming a main hobby. She follows 14 interior design accounts on Instagram, has a "Dream Room" Pinterest board with 847 pins, and once flew to High Point Market "just to look."

Impulsive but not reckless. She adds things to cart as inspiration strikes, lets them sit for a day or two, then edits down to what she actually needs. Her Save for Later list is longer than most people's purchase history.

Tests: Silver tier, Save for Later interactions, cart editing (quantity changes, item removal), and the empty cart experience. Olivia's pattern of add-then-reconsider makes her the perfect persona for testing cart state management.

She's the persona most likely to have items in Save for Later. She also checks the "Trending Now" carousel on the empty cart page — and occasionally adds something from it.

---

### Marcus Reid

<img src="/patina/images/personas/marcus-reid.jpg" width="120" alt="Marcus Reid headshot" />

Email: `marcus.reid@example.com` · Rewards: None · Card: Mastercard ***4521

Marcus is a 27-year-old software engineer in Atlanta who just got his first apartment after sharing a house with three roommates. He owns a mattress on the floor, a folding table, and a very expensive gaming setup. His mom keeps sending him Pottery Barn links with "just a suggestion" in the subject line.

Quick and efficient. He knows what he needs (his mom's list), finds it, and checks out. He doesn't browse. He doesn't "discover." He certainly doesn't sign up for a credit card at checkout. He's the least engaged customer in the persona set — and that's exactly why he matters.

Tests: No rewards, no loyalty, minimal engagement. Marcus tests the "cold" checkout — what does it feel like when the customer has zero relationship with the brand? No personalized messaging, no tier badges, no "Welcome back." Just the transaction.

He will use guest checkout. He might add a promo code if he Googled one. He will not add gift wrap, monogramming, or a protection plan. He just wants his stuff.

---

### Hannah Torres

<img src="/patina/images/personas/hannah-torres.jpg" width="120" alt="Hannah Torres headshot" />

Email: `hannah.torres@example.com` · Rewards: Silver · Card: Mastercard ***4521

Hannah is a 30-year-old brand strategist in Brooklyn who is getting married in four months. She and her partner created a wedding registry on Pottery Barn three weeks after getting engaged — before they'd even picked a venue. Hannah is not shopping. Hannah is curating.

She has 47 items on her registry and has opinions about every single one. The Carrara marble serving board is non-negotiable. The linen napkins are essential, but not in ecru — in flax. She's swapped the flatware pattern twice since Tuesday. She checks the registry weekly to see what's been purchased, mentally tracking the gap between what guests have bought and what she'll need to buy herself after the wedding.

Her cart is a staging area, not a shopping cart. Items move in and out as she refines the vision. Save for Later is her "maybe" list — things she's not ready to commit to but can't bear to delete. She removes items not because she doesn't want them, but because she found a better version. She adjusts quantities with the precision of someone who knows exactly how many place settings she needs for Thanksgiving at the new apartment (twelve, because her partner's family is large).

Tests: Registry display modes (badge, grouped, card), gift registry items in cart, registry-specific messaging and attribution, Save for Later as a deliberation tool, quantity adjustments on registry items, registry item removal and re-addition. Hannah is the persona for verifying that the registry experience feels like a planning tool, not just a shopping list.

She doesn't need rewards messaging. She's not here to earn points. She's here to build a home.

---

### Ryan Kimura

<img src="/patina/images/personas/ryan-kimura.jpg" width="120" alt="Ryan Kimura headshot" />

Email: `ryan.kimura@example.com` · Rewards: None · Card: Visa ***0002

Ryan is a 26-year-old data analyst in Denver whose college roommate is getting married. He got the registry link in a group text, clicked it on his phone during lunch, and is now staring at a Pottery Barn page full of things he didn't know existed. A "footed wooden dough bowl"? Sure. He's here for the $89 throw blanket because it's in his budget and he can pronounce all the words in the product name.

He doesn't have an account. He doesn't want an account. He will check out as a guest, enter his card number manually, type a gift message that he will agonize over for exactly 90 seconds ("Congrats you two! Here's to the next chapter" — no, too generic — "So happy for you both" — fine, that works), and make sure the price doesn't show on the packing slip. The gift is shipping to the couple's address in Portland, not his apartment in Denver, and he will double-check that three times before clicking Place Order.

He wants gift wrapping. He does not want to create an account, sign up for rewards, download an app, or hear about the Key Rewards Visa. He wants to buy a blanket, write a nice note, and get back to his lunch.

Tests: Guest checkout with gift options, gift message entry and character limits, gift wrap selection and pricing, shipping to a different address (not billing), price hidden on packing slip toggle, registry item purchase flow from the buyer's side, no rewards tier and no loyalty messaging. Ryan is the persona for testing the gift-giving checkout path — a flow that's surprisingly common but rarely optimized.

He will be mildly annoyed if the checkout asks for more than two screens of information.

---

## Brand & Scenario Gap Personas

These 7 personas fill specific gaps in brand coverage, demographic representation, and checkout scenario testing. Unlike session personas (randomly assigned), these are purpose-built test accounts activated by signing in with their `@example.com` email or the corresponding `@rewards.com` shortcut. Each targets a brand, feature, or buyer archetype that no existing persona covers.

---

### Margaret "Peggy" Caldwell

<img src="/patina/images/personas/placeholder.jpg" width="120" alt="Peggy Caldwell headshot — silver-haired woman in her early 60s, warm smile, reading glasses pushed up on her head, wearing a soft cashmere cardigan" />

Email: `peggy.caldwell@example.com` · Rewards: Gold · Card: Key Rewards Visa ***6839

Peggy is a 63-year-old retired school principal in Scottsdale who has turned gifting into a second career. Every birthday, retirement party, wedding, and "just because" gets a monogrammed Mark & Graham item with a handwritten card she composes on the drive to the post office. She keeps a spreadsheet — actual spreadsheet, in Excel, with conditional formatting — of every gift she's sent in the last four years: recipient, occasion, item, monogram text, date shipped. She has never sent the same gift twice.

Her cart is always 4-6 personalized items going to different addresses. The leather tote for her daughter-in-law's birthday. The engraved wine glasses for the neighbors' anniversary. The monogrammed throw blanket for the retiring teacher she mentored. Each item has different monogram text, different gift messaging, and ships to a different address. Multi-ship is not a feature she discovers — it's a feature she expects.

She's Gold tier because she spends $3,800 a year at MG and WS combined. The Key Rewards Visa earns her enough points for a free gift every quarter, which she considers an elegant system.

Tests: MG personalization flow end-to-end (monogram + engraving), multi-ship with 5 different recipient addresses, per-item gift messaging, MG fontScale (1.22x) across all checkout surfaces, the 60+ demographic experience (font readability, form field clarity, trust signals, button sizing). Peggy is the persona for verifying that MG's fontScale doesn't just make text bigger — it makes the entire checkout feel approachable for someone who reads with bifocals.

She will read every confirmation message. She will verify every monogram spelling before placing the order.

---

### Nora Okafor

<img src="/patina/images/personas/placeholder.jpg" width="120" alt="Nora Okafor headshot — Black woman in her mid-30s, natural hair, thoughtful expression, wearing a linen blouse in a warm neutral tone" />

Email: `nora.okafor@example.com` · Rewards: Silver · Card: Mastercard ***4521

Nora is a 34-year-old environmental policy analyst in Portland who researches every purchase the way she researches policy briefs — materials sourcing, manufacturing practices, end-of-life recyclability. She chose Green Row because it aligns with values she holds non-negotiably. She cross-shops West Elm for the modern aesthetic when GR doesn't carry what she needs, but she checks the product description for materials composition before adding anything to cart.

Her orders are deliberate: a reclaimed wood dining table she measured three times, organic cotton bedding she compared against four competitors, recycled glass vases she found after an hour on the site. She cares about packaging waste and would notice if a single item came in excessive boxing. The White Glove delivery for the table is a practical choice — she can't carry it — not a luxury one.

Silver tier, close to Gold. She's aware of her rewards balance the way she's aware of her carbon footprint: precisely, but without obsessing over it.

Tests: Green Row brand experience end-to-end, GR product catalog coverage, the sustainability-conscious buyer journey, mixed delivery types (White Glove for furniture + standard for small items), mid-tier rewards user near the Gold threshold. Nora is the persona for verifying that GR feels like a real brand with a real checkout — not a secondary brand with a half-built experience.

She will notice if the delivery group labels don't specify eco-friendly packaging options.

---

### Chef Anthony Russo

<img src="/patina/images/personas/placeholder.jpg" width="120" alt="Anthony Russo headshot — Italian American man in his mid-40s, close-cropped dark hair with gray at the temples, wearing a crisp white chef's coat with sleeves rolled, confident grin" />

Email: `anthony.russo@example.com` · Rewards: Gold · Card: Key Rewards Visa ***6839

Anthony is a 45-year-old restaurant consultant in Napa Valley who hosts dinner parties for 12 with the precision of a restaurant service and the warmth of an Italian grandmother. His home kitchen has better equipment than most restaurant kitchens because he's spent 20 years selecting every piece. He buys Williams Sonoma exclusively — the cookware, the serveware, the linens, the specialty foods — and his cart looks like a restaurant supply order filtered through someone with impeccable taste.

His typical order: a stand mixer, a Dutch oven, a knife set, linen tablecloths, napkin sets, wine glasses (always in pairs of sets — one for red, one for white), a charcuterie board, olive oil selections, and artisan pasta. Ten items, all WS, total around $2,200. He knows the CYODD calendar by heart because the olive oil and pasta are perishable and he needs them for a specific dinner party date.

Gold tier with the Key Rewards Visa. He hits the $750 financing threshold on most orders, and he takes the 5% rewards over the 0% APR every time because he pays his card in full. CBCC free shipping on WS saves him $80-120 per order.

Tests: WS brand experience with a large WS-only cart (8-12 items), mixed delivery types (Ship to Home for cookware, CYODD for perishable foods), high cart total triggering the financing choice card ($750+), CBCC free shipping on WS, WS product catalog depth. Anthony is the persona for stress-testing the WS-specific features that no other persona exercises: CYODD with multiple perishable items, the financing card appearing naturally, and a cart large enough to test order summary accuracy.

He will absolutely notice if the CYODD calendar doesn't show the right delivery routes for his ZIP code.

---

### Zoe Nakamura-Park

<img src="/patina/images/personas/placeholder.jpg" width="120" alt="Zoe Nakamura-Park headshot — 18-year-old Japanese American young woman with long dark hair, bright smile, wearing a casual PBT-aesthetic outfit, looking like she just got her acceptance letter" />

Email: `zoe.nakamura@example.com` · Rewards: None · Card: None (guest checkout)

Zoe is an 18-year-old incoming freshman at UC Davis who is setting up her dorm room on a budget that combines her summer job savings with her mom's Visa. She wants the Pottery Barn Teen aesthetic — she's been saving PBT room boards on Pinterest since sophomore year — but she watches prices carefully and will abandon cart if the total creeps past $500.

This is her first significant online purchase. She's never created a WSI account. She doesn't know what Key Rewards is and doesn't care. She will check out as a guest, split the payment between her debit card (accessories) and her mom's Visa (the furniture), and try the WELCOME15 promo code she found on Reddit. She might create an account at the end if the experience earns it — but she's not starting there.

Her cart: PBT twin XL bedding set, desk lamp, storage ottoman, shower caddy, a personalized pillowcase with her initials (her one monogram indulgence), and string lights. Total around $450. She considered the PUNC campus pickup option but her move-in date is still uncertain.

Tests: PBT brand experience end-to-end, guest checkout (no account), the college move-in shopping pattern, budget-conscious behavior (promo code usage, price sensitivity), split payment (her debit card + parent's Visa), personalization on a single PBT item, the young adult first-purchase experience. Zoe is the persona for testing what checkout feels like when the buyer has zero relationship with WSI — no account, no rewards, no saved anything — and is spending someone else's money on half the cart.

She will Google a promo code. She will not add a protection plan. She might add gift wrap to the pillowcase because it's going to her roommate.

---

### Graham Whitfield

<img src="/patina/images/personas/placeholder.jpg" width="120" alt="Graham Whitfield headshot — man in his early 50s, salt-and-pepper hair, architect's glasses, wearing a well-worn Filson jacket, standing in front of what might be a Craftsman porch" />

Email: `graham.whitfield@example.com` · Rewards: Silver · Card: Mastercard ***4521

Graham is a 52-year-old architect in Portland who is renovating a 1920s Craftsman bungalow room by room, and Rejuvenation is his hardware store. He buys pendant lights, cabinet pulls, house numbers, door hardware — the details that make a period home feel authentic instead of flipped. His orders are project-based: one room at a time, 6-15 items per order, all coordinated to arrive within the same week so the contractor doesn't have to make two trips.

His current order is for the kitchen renovation: 3 pendant lights (White Glove delivery — they're heavy and fragile), 8 sets of cabinet pulls (Ship to Home), and a PB dining table that complements the period style. Twelve items, mostly RJ, with one PB piece. Total around $3,800. He's Silver tier working toward Gold, and he'll get there by the end of this renovation.

He shops Rejuvenation the way a design professional shops — with specific part numbers, finish specifications, and dimensional requirements — but he's not B2B. He's a homeowner with professional-grade taste and the budget to back it up. He cross-shops PB for furniture because RJ doesn't carry dining tables, and he needs the pieces to feel like they belong in the same house.

Tests: RJ brand experience end-to-end, RJ product catalog coverage, project-based large orders (12+ items), mixed delivery groups (White Glove for chandeliers/pendants + Ship to Home for hardware), the design-professional-adjacent buyer who isn't B2B but shops like one. Graham is the persona for verifying that RJ feels like a serious brand for serious buyers — not a niche afterthought in the WSI portfolio.

He knows the lead time on every fixture he's ordered. He will call if the delivery window conflicts with the contractor's schedule.

---

### Diane & Richard Ashford

<img src="/patina/images/personas/placeholder.jpg" width="120" alt="Diane Ashford headshot — woman in her late 50s, elegant silver bob, pearl earrings, warm confident expression, the kind of person who has a color-coded moving spreadsheet" />

Email: `diane.ashford@example.com` · Rewards: Gold · Card: Key Rewards Visa ***6839

Diane is 58 and Richard is 61. They just sold their 5-bedroom Colonial in Wellesley and bought a 3-bedroom condo in Boston's Back Bay. They're furnishing it from scratch — every room, every piece — because nothing from the old house fits the new floor plan and Diane has been waiting 25 years for this. She has a room-by-room spreadsheet, a Pinterest board per room, and a budget that Richard reviews weekly with the attentiveness of the CFO he used to be.

This is the biggest single checkout Patina can handle. Eighteen items: PB sofa, loveseat, dining table, 6 dining chairs, bed frame, 2 nightstands, dresser, area rug, 2 table lamps, bedding set, bath towels, plus a WS knife block Richard insisted on. Multiple White Glove deliveries for the furniture. Ship to Home for the soft goods. Protection plans on every furniture piece because Diane doesn't take chances on $16,500 worth of new furniture. The financing choice card will appear. CBCC benefits at Gold tier apply across the entire order.

They've been planning this for months. Diane has visited the PB showroom in Natick three times. Richard has a calculator app open on his phone. They are ready.

Tests: Maximum cart complexity (18 items), multiple White Glove delivery groups, mixed delivery types across a single order, furniture checkout auto-routing (auto-routes to FurnitureCheckoutPage), Allstate protection plans on every furniture piece, high cart total ($16,500+), financing choice card, CBCC benefits at Gold tier, multi-delivery-group confirmation page. The Ashfords are the stress-test persona — if checkout handles their order gracefully, it handles anything.

Diane will verify every delivery window. Richard will verify every dollar.

---

### Lillian "Lil" Beaumont

<img src="/patina/images/personas/placeholder.jpg" width="120" alt="Lillian Beaumont headshot — elegant woman in her early 70s, silver hair swept up, wearing a silk blouse and statement necklace, the kind of person who still writes thank-you notes by hand on monogrammed stationery" />

Email: `lillian.beaumont@example.com` · Rewards: Gold · Card: Key Rewards Visa ***6839

Lillian is a 71-year-old retired art dealer in Palm Beach who shops Mark & Graham, Williams Sonoma, and Pottery Barn the way she used to curate gallery exhibitions — with an eye for quality, presentation, and the experience of receiving something beautiful. She gifts lavishly and often. The MG monogrammed leather journal for her book club friend. The WS marble serving board for the couple who hosted her last week. The PB cashmere throw for herself, because she earned it.

She's not tech-savvy. She needs clear typography, obvious buttons, and reassurance at every step. She reads every confirmation message not because she's anxious but because she was raised to verify her receipts. She wants the checkout to feel safe — not in the cybersecurity sense, but in the "I trust that what I ordered is what I'll receive" sense. She represents the customer that MG's fontScale was built for.

Her cart spans three brands: MG monogrammed leather journal and wine carrier (gifts, both personalized), WS marble serving board and copper measuring cups, PB cashmere throw and scented candle. Gift wrap on all six items. Total around $1,200. Gold tier with the Key Rewards Visa, signed in, familiar with the flow but never rushing through it.

Tests: The 60+ luxury experience across MG/WS/PB, font readability at MG's 1.22x fontScale, form field clarity and button sizing for older users, trust signals and payment security messaging, cross-brand shopping in a single session (MG + WS + PB), gift wrap on every item, the high-trust low-tech-confidence buyer who needs the checkout to feel considered at every step. Lillian is the persona for testing whether Patina's premium promise holds for the customer who values presentation as much as the product.

She will notice if the gift wrap option is buried. She will read the order confirmation email preview. She will expect the unboxing to match the checkout experience.

---

## Business (B2B / Trade) Personas

Trade accounts get automatic discounts, tax exemptions, and cannot purchase Allstate protection plans. Sign in with `@b2b.com` emails to activate B2B mode. Patina demonstrates a real production bug: if a guest adds protection plans then signs in as B2B, the plans are silently removed with a notification banner.

---

### Alex Rivera

<img src="/patina/images/personas/alex-rivera.jpg" width="120" alt="Alex Rivera headshot" />

Email: `alex@b2b.com` · Company: Rivera Design Studio · Tier: Gold (10%) · Tax Exempt: CA, NV

Alex runs a boutique residential design studio in San Francisco's Dogpatch neighborhood. 12 employees, mostly sourcing for high-end remodels in Pacific Heights and Noe Valley. They buy 30-40 pieces per month across PB, WS, and WE — enough volume for Gold tier but not quite Diamond.

Tests: B2B Gold discount (10% auto-applied), tax exemption for CA/NV deliveries, protection plan suppression. Alex is the entry-level trade account — the experience should feel professional but not dramatically different from consumer checkout.

The bug demo: Alex loads a cart as a guest, adds protection plans to two furniture pieces, then signs in with `alex@b2b.com`. The plans are stripped and a notification banner appears: "2 protection plans were removed — trade accounts are not eligible for Allstate protection plans."

---

### Morgan Chen

<img src="/patina/images/personas/morgan-chen.jpg" width="120" alt="Morgan Chen headshot" />

Email: `morgan@b2b.com` · Company: Cascade Hospitality Group · Tier: Diamond (15%) · Tax Exempt: CA, OR, WA

Morgan is VP of Procurement at Cascade Hospitality Group, a boutique hotel chain with 8 properties across the Pacific Northwest. She's furnishing lobbies, guest rooms, and restaurant spaces — orders in the tens of thousands. Diamond tier means serious volume: 15% off everything, tax exemption in three states, and a dedicated account rep she's on a first-name basis with.

Tests: Diamond tier (15% discount), multi-state tax exemption, large order totals. Morgan's orders are big enough to trigger the concierge messaging ("For orders of this size, our Concierge team would love to give you a personalized experience..."). She tests what B2B checkout looks like at scale.

---

### Jordan West

<img src="/patina/images/personas/jordan-west.jpg" width="120" alt="Jordan West headshot" />

Email: `jordan@b2b.com` · Company: West & Associates Interiors · Tier: Platinum (20%) · Tax Exempt: CA, NY, TX, FL

Jordan runs the largest residential design firm in this persona set — 45 designers across offices in San Francisco, New York, Dallas, and Miami. West & Associates does $2M+ in annual WSI purchases. Platinum tier: 20% off everything, tax exemption in four states, and the kind of volume that gets Jordan invited to product preview events.

Tests: Platinum tier (maximum 20% discount), four-state tax exemption, the top end of the B2B experience. Jordan is the persona for testing "what does checkout look like when the customer is essentially a wholesale buyer?" The 20% auto-discount significantly changes the order summary math.

Jordan's orders frequently include White Glove delivery to multiple addresses (multi-ship). He's the persona most likely to stress-test the delivery group display with mixed delivery types across multiple destinations.

---

### Sam Patel

<img src="/patina/images/personas/sam-patel.jpg" width="120" alt="Sam Patel headshot" />

Email: `sam@b2b.com` · Company: Patel Properties LLC · Tier: Gold (10%) · Tax Exempt: TX

Sam manages a portfolio of 6 rental properties in the Dallas-Fort Worth area. He's not a designer — he's a landlord who needs to furnish units quickly and affordably. He buys the same sofa for every living room, the same bed frame for every bedroom, and the same dining set for every kitchen. Volume without variety.

Tests: B2B Gold with single-state tax exemption (TX only), repeat/bulk purchasing patterns. Sam is the no-frills B2B buyer — he doesn't care about design modes or brand switching. He wants to place the order and move on to the next property.

---

## Associate (Employee) Personas

WSI associates get a tiered employee discount: 40% off standard items, 20% off electrics, 20% off sale items. The associate discount cannot stack with promo codes — the promo field is permanently locked to "Associate Discount" with warm, appreciative messaging. Sign in with `@wsi.com` emails.

---

### Jamie Torres

<img src="/patina/images/personas/jamie-torres.jpg" width="120" alt="Jamie Torres headshot" />

Email: `jamie@wsi.com` · Employee ID: WSI-44821 · Store: Williams Sonoma — Union Square · Discount: 40% / 20% / 20%

Jamie is a sales associate at the Williams Sonoma flagship in Union Square, San Francisco. Three years on the floor, deeply knowledgeable about cookware and kitchen electrics. They use their associate discount strategically — holiday gifts for the whole family, a stand mixer they've been eyeing for months, a set of knives that a chef customer recommended.

Tests: Associate discount display (own line item in Order Summary), promo code field lockout ("Associate Discount" permanently applied), discount rate variation (40% on the knife set, 20% on the stand mixer because it's an electric, 20% on sale items). Jamie is the persona for verifying that associate pricing math is correct across item categories.

When Jamie signs in, the promo code field changes to a warm, non-editable state: "Associate Discount — Thank you for being part of the WSI family." The discount amount appears as its own line item in the Order Summary, separate from any sale prices. This is a Patina-original UX pattern — production just silently applies the discount without acknowledgment.

---

### Casey Liu

<img src="/patina/images/personas/casey-liu.jpg" width="120" alt="Casey Liu headshot" />

Email: `casey@wsi.com` · Employee ID: WSI-31290 · Store: Pottery Barn — Corte Madera · Discount: 40% / 20% / 20%

Casey is a visual merchandiser at the Pottery Barn in Corte Madera, responsible for floor displays and seasonal setups. She has an almost supernatural sense for how furniture looks in a room — and the associate discount means she can actually afford the pieces she stages every day. Her apartment looks like a PB catalog shoot, which is either a perk or an occupational hazard.

Tests: Same associate discount mechanics as Jamie, but Casey tends to shop Pottery Barn specifically — furniture, textiles, decor. She's the persona for testing associate pricing on high-ticket furniture items where the 40% discount creates dramatic savings. A $2,400 sofa at $1,440 — that's the kind of line item that makes the Order Summary interesting.

Casey's orders often include monogrammed items (she does personalized gifts for friends using her discount). Testing associate discount + personalization surcharge interaction: the 40% applies to the base price, not the monogram fee.

---

### Marcus Williams

<img src="/patina/images/personas/marcus-williams.jpg" width="120" alt="Marcus Williams headshot" />

Email: `marcus@wsi.com` · Employee ID: WSI-58234 · Location: Memphis Distribution Center · Discount: 40% / 20% / 20% · **Memphis DC Eligible**

Marcus is a 41-year-old warehouse operations lead at the Memphis DC who's been with WSI for 12 years. He started on the warehouse floor pulling orders and worked his way up to managing a team of 30. He knows every aisle, every staging area, and exactly which dock door his own orders come off. He buys something from the brands every couple of months — usually kitchen gear from WS or a gift from Mark & Graham — and always ships to the DC because he's there five days a week anyway. His wife jokes that half their kitchen came off the Memphis conveyor belt.

Tests: Memphis DC pickup checkbox visibility and behavior, shipping cost calculation to ZIP 38118, order confirmation with DC pickup messaging, cart with mixed WG + parcel items (checkbox should hide), associate discount + Memphis DC pickup combined. Marcus is the only associate persona with `memphisDcEligible: true`.

Home address: 2847 Walnut Grove Rd, Memphis, TN 38111 (shown when Memphis DC pickup is unchecked).

---

## Registrant Personas

These are the people whose registry you're shopping from — not signers-in, but the names that appear on registry items in the cart ("from Nadia & Graham's Registry"). They're randomly drawn from the `REGISTRY_NAMES` pool in `roomPresets.js` when the Gift Registry preset loads. Each has a headshot in `public/images/personas/`, a registry type, and a backstory that tells you what the buying experience should feel like from the gift-giver's side.

Most registrant personas don't have sign-in emails. **Exception: Nadia** — the "Complete the Registry" preset signs in as her automatically, because registry completion requires a signed-in registrant account. She's the only registrant who is also a sign-in persona.

---

### Nadia & Graham

<img src="/patina/images/personas/nadia-graham-couple.jpg" width="120" alt="Nadia and Graham headshot" />

Registry type: Wedding · Brand mix: PB + WE

**Sign-in email:** `nadia.graham@example.com` ← auto-applied when the "Complete the Registry" preset loads

Nadia is a pediatric occupational therapist; Graham coaches high school basketball. Getting married after four years in Atlanta. Their registry is practical and warm — they want real things they'll actually use, chosen with the kind of specificity that comes from sharing a kitchen for two years. No tchotchkes, no decorative items that require a dedicated shelf. The cashmere throw Graham added was his one unsolicited contribution.

Tests: Wedding registry display from the buyer's perspective, mid-range price points ($50–$300), mixed PB/WE registry, gift messaging for a couple the buyer knows well vs. one they've never met. Registry completion flow — Nadia shopping her own registry at 15% off.

---

### Simone & Derek

<img src="/patina/images/personas/simone-derek.jpg" width="120" alt="Simone and Derek headshot" />

Registry type: Wedding · Brand mix: WS-heavy + PB

Simone runs the pastry program at a boutique hotel in Chicago. Derek is a corporate litigator. Their registry is almost entirely WS because Simone knows exactly what professional-grade equipment she wants in a home kitchen and won't settle. Derek added one item: a cashmere throw. He is very proud of this contribution. The registry spans $40 linen napkins to a $650 stand mixer, and Simone has notes on half the items explaining why the cheaper version is wrong.

Tests: WS-dominant registry with high-ticket kitchen items, item notes/rationale visible in registry card view, wide price range for gift budget filtering, gift messaging from wedding guests who've eaten Simone's food and know the stakes.

---

### Anika & Raj

<img src="/patina/images/personas/anika-raj.jpg" width="120" alt="Anika and Raj headshot" />

Registry type: Wedding · Brand mix: PB + WE + WS

Anika is a software engineer at a fintech startup in San Jose; Raj is an architect. First-generation Indian American, both from large extended families — which means their registry has 200+ items at every price point because aunties need options. $25 votive holders. $800 sofas. A $12 spatula Anika's mom insisted on adding. The registry is the most comprehensive in the set and the best stress test for grouped display mode.

Tests: Large registry (200+ items), wide price distribution from $12 to $800+, grouped registry display with many items, registry badge mode on a densely-stocked cart, gift messaging that works for both tech-world colleagues and traditional Indian family.

---

### Valentina & Marco

<img src="/patina/images/personas/valentina-marco.jpg" width="120" alt="Valentina and Marco headshot" />

Registry type: Wedding · Brand mix: WS only

Valentina's family is from Milan. Marco's grandmother still makes pasta by hand every Sunday in New Jersey. Their registry reads like a love letter to Italian cooking and entertaining: WS copper pans, a pasta maker, linen tablecloths, hand-painted serving bowls. They registered at Williams Sonoma exclusively, which means every item is WS and every gift-giver is walking into that store or that website with purpose.

Tests: Single-brand registry (WS only), high-end kitchen and dining focus, gift messaging for a couple whose taste is a known quantity ("get them the copper bowl, they'll use it"), WS brand context throughout the registry experience.

---

### Jessica Nakamura

<img src="/patina/images/personas/jessica-nakamura.jpg" width="120" alt="Jessica Nakamura headshot" />

Registry type: Baby shower · Brand mix: PBK + WE

Jessica is a 32-year-old pediatric dentist in Portland, eight weeks from her due date. She built her baby registry the way she approaches treatment plans: researched, specific, annotated. Every item has a note. The linen crib sheets are listed as "essential — not the $12 ones." She cross-referenced three parenting subreddits, two pediatrician recommendations, and her sister's registry. The result is 60 items of pure conviction.

Tests: Baby shower registry type, PBK-heavy registry, item annotations visible in card view, gift buyers who don't have kids and are slightly intimidated by the specificity ("she said not the $12 ones so I got the $48 ones"), gift messaging for expecting parents.

---

### Amanda & Sofia Contreras

<img src="/patina/images/personas/amanda-contreras.jpg" width="120" alt="Amanda and Sofia Contreras headshot" />

Registry type: Housewarming · Brand mix: WE + RJ

Amanda and Sofia got married three years ago and just closed on their first house in Denver — a 1920s bungalow they've been renovating for six months. They've been apartment minimalists with a shared vision board for a "real home" since their second date. Now they have the space to fill it, and they know exactly what they want: warm woods, natural fibers, WE and RJ, nothing that looks like it came from a box store.

Tests: Housewarming registry type (skews furniture and home goods vs. kitchen), same-sex couple in registry context, WE/RJ dual-brand mix, gift messaging from friends celebrating the house as much as the milestone.

---

### Rohan Agarwal

<img src="/patina/images/personas/rohan-agarwal.jpg" width="120" alt="Rohan Agarwal headshot" />

Registry type: Graduation / first apartment · Brand mix: PB + WE

Rohan just finished his MBA at Wharton and is moving into his first solo apartment in New York. His family insisted on a "wish list" so they could buy him real things instead of guessing. He resisted the idea for three weeks, then got extremely into it. The registry is 40% PB, 40% WE, and 20% "I cannot believe this costs that much but it's my graduation present." He deleted anything that felt like a tchotchke.

Tests: Single-person registry (not a couple — uncommon), graduation/first apartment type, modest price range with a few splurges, gift buyers are proud parents, aunts and uncles, and college friends with very different budgets, gift messaging from family ("We are so proud of you beta").

---

### Megan & Chris

<img src="/patina/images/personas/megan-chris.jpg" width="120" alt="Megan and Chris headshot" />

Registry type: Wedding · Brand mix: PB + WS

Megan is a NICU nurse; Chris is a firefighter. They got engaged after Chris proposed at the end of his shift. Their registry is efficient and small — 25 items — because their schedules almost never overlap and they built it in one sitting during a rare shared day off. Each picked what they cared about: Megan did the bedroom and living room (PB), Chris did the kitchen (WS). No overlap, no negotiation required.

Tests: Small focused registry (25 items vs. the usual 80+), clear his/hers taste division by category, gift buyers who are mostly other nurses and firefighters with middle-of-the-road budgets, gift messaging that's warm without being florid.

---

### Camille Desmond

<img src="/patina/images/personas/camille-desmond.jpg" width="120" alt="Camille Desmond headshot" />

Registry type: 40th birthday · Brand mix: PB + RJ

Camille is a 39-year-old art director at a fashion magazine in New York who is turning 40 next month and has zero qualms about telling people what she wants. Her birthday wish list is curated like an editorial shoot: one PB velvet sofa in a color the description calls "plum fog," two RJ sconces, a WS copper mixing bowl she's been "thinking about for years." She removed anything that felt like a consolation gift.

Tests: Birthday milestone registry (not wedding or baby — less common), single female registrant, luxury price range, editorial taste profile, gift messaging from close friends who know her well enough to buy the expensive thing.

---

### Tyler Whitfield

<img src="/patina/images/personas/tyler-whitfield.jpg" width="120" alt="Tyler Whitfield headshot" />

Registry type: 16th birthday · Brand mix: WS

Tyler is 16, plays guitar, skis when his parents drive him to New Mexico, and has developed an obsession with cooking after watching competition shows he won't name publicly. His mom set up a birthday list so his grandparents would stop buying him things he doesn't want. It's almost entirely WS kitchen equipment: a carbon steel wok, a proper chef's knife, a fish spatula. He researched every item himself.

Tests: Teen registrant (youngest in the set), unexpected taste for a 16-year-old (WS kitchen gear vs. gaming gear), gift buyers are grandparents and family friends who are mildly bewildered by the request, gift messaging from people who are delighted he has a "real" hobby.

---

### Philip Calloway

<img src="/patina/images/personas/philip-calloway.jpg" width="120" alt="Philip Calloway headshot" />

Registry type: Retirement · Brand mix: WS

Philip spent 38 years as a structural engineer in Seattle and is retiring in two months. His wife suggested a gift list because their adult children kept asking what he wanted. He resisted for three weeks, sat down with a WS catalog, and found his calling: he wants to learn to cook. Properly. He registered for things he researched methodically — the same way he'd spec a beam load — and told his wife she wasn't allowed to touch them until he learned to use each one correctly.

Tests: Retirement registry type, older male registrant with a new hobby, WS-dominant and high-ticket, gift buyers are adult children and former colleagues who are thrilled he finally has something he's excited about, gift messaging from people who've known him for decades.

---

### Gloria Ashworth

<img src="/patina/images/personas/gloria-ashworth.jpg" width="120" alt="Gloria Ashworth headshot" />

Registry type: Retirement · Brand mix: PB + WS

Gloria ran a middle school in Cincinnati for 19 years. She knows every teacher's name, every parent's coffee order, and exactly how many boxes of tissues to order in September. She's retiring to spend time with her grandchildren and start a garden. Her registry is split between PB (the living room makeover she's been deferring for a decade) and WS (equipment for Sunday dinners with the whole family, which is large and will arrive hungry).

Tests: Retirement registry, female registrant in her 60s, dual-brand PB + WS mix, gift buyers are faculty, staff, and parents of former students, warm and specific gift messaging ("You changed my kid's life and I mean that").

---

### Maya Reyes

<img src="/patina/images/personas/maya-reyes.jpg" width="120" alt="Maya Reyes headshot" />

Registry type: Graduation / college move-in · Brand mix: PBT + WE

Maya is 18, from San Diego, just got into UC Davis, and is moving into the dorms in August. Her grandmother organized a "going away" registry so the extended family could contribute to her college setup. Maya knows what she likes — she's been studying interior design on YouTube for two years — and picked colors for her dorm room with precision. The registry is PBT-adjacent but aging toward WE: she's outgrown the themes but not the quality.

Tests: College move-in registry type (teen aging into young adult taste), PBT + WE dual-brand, gift buyers are tías, abuelas, and family friends across a wide age range, gift messaging in warm bilingual register ("Mija, estamos tan orgullosos de ti").

---

### Amir Khalil

<img src="/patina/images/personas/registrant-grad.jpg" width="120" alt="Amir Khalil headshot" />

Registry type: Graduation / first apartment · Brand mix: PB + WE

Amir just finished his CS degree at UT Austin and is moving to San Francisco for his first job at a startup. His parents are from Lebanon. His mom built half the registry herself — her half is PB traditional, warm tones, proper entertaining pieces. His half is WE minimal, clean lines, nothing his roommates could have mistaken for furniture. Neither of them is wrong. The registry is a document of two people who love each other and have very different ideas about what a home should look like.

Tests: Graduation/first-job registry, first apartment setup, mixed-aesthetic registry (traditional vs. minimal in the same list), gift buyers span Lebanese family friends and college friends with opposite price sensibilities, gift messaging from parents ("Habibi, we are so proud") and friends ("congrats man, go eat a real meal").

---

### Catherine & Ben

<img src="/patina/images/personas/catherine-ben.jpg" width="120" alt="Catherine and Ben headshot" />

Registry type: 25th anniversary · Brand mix: PB + WS

Catherine is a hospital administrator; Ben is a landscape architect. They married young, furnished their home on a teacher's salary, and everything is finally ready to be replaced. Their 25th anniversary registry is a quiet act of "we can afford nice things now." PB for the living room overhaul — real furniture, not the stuff they bought in a hurry — and WS for the two items Ben picked because he's become serious about his coffee.

Tests: Anniversary registry type (not wedding — same mechanics, different emotional register), established couple upgrading worn-in furniture, mid-to-high price range, gift buyers are longtime friends who've been in that house for 25 years and know exactly what needs replacing, gift messaging that's nostalgic without being corny.

---

### Nicole & Tomas

<img src="/patina/images/personas/nicole-tomas.jpg" width="120" alt="Nicole and Tomas headshot" />

Registry type: Baby shower (twins) · Brand mix: PBK + WE

Nicole is a landscape architect; Tomas is a high school history teacher. They've been together 12 years, married for 4, and are expecting twins — which explains why the registry looks the way it does: everything doubled, quantities carefully calculated, and a note at the top that says "please check the registry before buying — we have two of everything we need." PBK for the nursery soft goods, WE for the furniture they actually cared about.

Tests: Baby shower registry for multiples (quantities ×2 throughout), registry with prominent registrant instructions, PBK + WE dual-brand, gift buyers who didn't know twins were coming until the shower ("oh, that's why the registry is so long"), gift messaging for the overwhelmed-but-thrilled parents of two.

---

### Diane Okonkwo

<img src="/patina/images/personas/diane-okonkwo.jpg" width="120" alt="Diane Okonkwo headshot" />

Registry type: Retirement · Brand mix: WS + PB

Diane retired last year from the Detroit Public Schools after 31 years as a special education teacher. The registry came late — she spent her first year of retirement figuring out what she actually wanted, which turned out to be a kitchen that finally works the way she always wanted it to, and a living room that feels like hers instead of "the house." Her daughter helped her build it. Diane approved every item. WS for the kitchen overhaul; PB for the living room.

Tests: Post-retirement registry (built a year after retiring, not pre-retirement), Black woman registrant in her 60s, WS + PB dual-brand, gift buyers include former students who are now adults and feel the weight of it, gift messaging that's genuinely emotional without being manufactured.

---

### Tom Weatherby

<img src="/patina/images/personas/tom-weatherby.jpg" width="120" alt="Tom Weatherby headshot" />

Registry type: Housewarming · Brand mix: WE + PB

Tom is a 34-year-old sports journalist who just bought his first place — a condo in Denver after eight years of renting across four cities. He moved for work (Chicago, Boston, Phoenix) and finally landed somewhere he intends to stay. His registry is small and honest: things to sit on, things to eat off of, and something that makes the place feel like a home instead of a hotel room. He deleted anything that seemed performative.

Tests: Single male registrant (uncommon), housewarming type, small registry (22 items), WE + PB mix at accessible price points, gift buyers are colleagues and a handful of close friends, gift messaging that's warm without requiring the buyer to have known him for years ("Welcome home, finally").

---

### Keiko Tanaka

<img src="/patina/images/personas/keiko-tanaka.jpg" width="120" alt="Keiko Tanaka headshot" />

Registry type: Wedding · Brand mix: WE + RJ + WS

Keiko is a 29-year-old graphic designer in Los Angeles, getting married and building a registry with the same precision she brings to type hierarchy. She grew up between Tokyo and LA and it shows: WE for the furniture (clean lines, natural materials), RJ for the lighting (she has opinions about fixtures), WS for the knife set her father — a professional chef — pre-approved via video call. The registry is 35 items because she deleted anything she wasn't certain about. Certainty is the standard.

Tests: Highly curated wedding registry (35 items vs. the usual 80+), three-brand mix (WE + RJ + WS), very specific item notes, gift buyers span Japanese family members and LA creative industry friends, gift messaging that works across both ("With love from the whole family" and "congrats, your apartment is going to look insane").

---

### Frank Cerrone

<img src="/patina/images/personas/frank-cerrone.jpg" width="120" alt="Frank Cerrone headshot" />

Registry type: 85th birthday · Brand mix: PB + WS

Frank is 84 years old, a retired postal carrier from Providence who has outlived his wife, three of his brothers, and his doctor's prediction by about 12 years. His grandson set up a birthday registry because the family wanted to do something real for his 85th and Frank kept saying "I don't need anything." He's right — he doesn't need anything. But he would very much enjoy a new bathrobe, proper glassware for his evening Scotch, and a cashmere throw for the chair where he watches the Red Sox. His grandson picked all three. Frank approved.

Tests: Milestone birthday registry (oldest registrant in the set, 85th), single elderly male, small gift-appropriate registry (10 items), accessible price range, gift buyers are grandchildren and great-grandchildren who know exactly what he likes, gift messaging that's warm without being maudlin ("Happy birthday, Nonno — 85 and still the sharpest one in the room").

---

Shortcut accounts for deterministic rewards tier testing. Instead of relying on the random session persona, sign in with these emails to guarantee a specific tier.

| Email | Tier | Default Card | Tests |
|-------|------|-------------|-------|
| `gold@rewards.com` | Gold | Key Rewards Visa ***6839 | Gold badge, 5% earn rate, financing offers, CBCC free shipping (WS) |
| `silver@rewards.com` | Silver | Mastercard ***4521 | Silver badge, 2% earn rate, no financing, no CBCC perks |
| `none@rewards.com` | None | Mastercard ***4521 | No tier, no badges, no loyalty messaging — baseline checkout |

---

## The Guest

Not a named persona, but the most important one.

Anyone who hasn't signed in. No saved addresses, no saved payment methods, no rewards tier, no loyalty messaging. The guest sees inline forms instead of modals, a sign-in banner instead of "Welcome back," and a checkout gate that asks them to sign in or continue as guest.

Tests the entire guest checkout flow — inline address entry, inline payment entry, email capture, no saved data, no personalization. The guest experience is the first impression for every new customer. If it's confusing, slow, or demanding, they leave.

How to test: simply don't sign in. Or sign out (via the account icon in the masthead). Patina starts in guest mode by default.

---

## Persona Combinations Worth Testing

These aren't just individual personas — the interesting cases emerge when you combine persona type with cart state:

| Scenario | How to Set Up | What to Watch |
|----------|--------------|---------------|
| Gold + NLA | Sign in as Sarah, load NLA scenario | Does the flyout feel premium enough for a Gold customer? |
| Guest + Large Cart | Stay guest, load "New House" preset (63 items) | Guest checkout with a $15K order — is the sign-in gate persuasive enough? |
| B2B + Protection Plans | Stay guest, add furniture with plans, then sign in as `alex@b2b.com` | Plans stripped, notification banner appears — the production bug demo |
| Associate + Sale | Sign in as Jamie, load "Sale Event" preset | Associate discount on already-discounted items — 20% off sale price, not 40% |
| No Rewards + Key Card promo | Sign in as David (no tier), notice sidebar promo | Does the credit card acquisition pitch feel pushy or helpful? |
| Silver + $750 order | Sign in as James, build a $750+ cart | Silver tier doesn't get financing — but does the experience make Gold feel aspirational? |
| B2B Platinum + White Glove | Sign in as Jordan, load "Furniture Only" | 20% discount + $149 White Glove surcharges — do the savings still feel significant? |
| Guest + BOPIS | Stay guest, load "BOPIS Order" | Can a guest do in-store pickup without signing in? (Yes, but email is required) |
| Gold + Split Tender | Sign in as Sarah, load a large cart, enable split payment | Does the CBCC recognition carry across both cards? Does the split total display feel clear? |
| Any persona + MG brand | Switch to Mark & Graham | fontScale 1.22 on the `<html>` root — text is larger for MG's 60+ demographic. Does the layout hold at the bigger type size? |
| Any persona + Dark Mode | Enable dark mode (Patina mode) | Warm dark palette, brand color adaptation, WCAG contrast. Does every page feel intentional, not inverted? |
| Peggy + MG Multi-ship | Sign in as Peggy, switch to MG, build 5 personalized items | Multi-ship + personalization + gift messaging on every item. Does MG fontScale hold across all those forms? |
| Ashfords + Furniture Checkout | Sign in as Diane, build 18-item cart with WG furniture | Does furniture checkout handle 15+ items? Do protection plans stack correctly? Is the $16K total legible? |
| Zoe + PBT Guest | Stay guest, switch to PBT, build dorm cart | Guest checkout + split payment + promo code on PBT. First-purchase experience for an 18-year-old. |
| Anthony + WS CYODD | Sign in as Anthony, switch to WS, build mixed cookware + perishable cart | CYODD with multiple perishable items + Ship to Home cookware. Does the calendar filter correctly? |
| Nora + Green Row | Sign in as Nora, switch to GR, build 3-4 GR items | GR brand experience end-to-end. Does GR feel like a real brand or a stub? |
| Graham + RJ Project | Sign in as Graham, switch to RJ, build 12-item renovation order | RJ with mixed WG pendants + ship-to-home hardware. Project-scale order on a secondary brand. |
| Lillian + MG fontScale | Sign in as Lillian, switch to MG, build cross-brand cart | The 71-year-old luxury buyer on MG's 1.22x fontScale. Is every form field, button, and confirmation readable? |

---

## Quick Reference: All Sign-In Emails

| Email | Type | Name | Key Attribute |
|-------|------|------|--------------|
| `sarah.mitchell@example.com` | Consumer | Sarah Mitchell | Gold + Key Visa |
| `james.hartwell@example.com` | Consumer | James Hartwell | Silver |
| `elena.vasquez@example.com` | Consumer | Elena Vasquez | Gold + Key Visa |
| `david.thornton@example.com` | Consumer | David Thornton | No rewards |
| `priya.kapoor@example.com` | Consumer | Priya Kapoor | Silver |
| `michael.brennan@example.com` | Consumer | Michael Brennan | Gold + Key Visa |
| `olivia.chen@example.com` | Consumer | Olivia Chen | Silver |
| `marcus.reid@example.com` | Consumer | Marcus Reid | No rewards |
| `hannah.torres@example.com` | Consumer | Hannah Torres | Silver |
| `ryan.kimura@example.com` | Consumer | Ryan Kimura | No rewards |
| `peggy.caldwell@example.com` | Consumer | Peggy Caldwell | Gold + Key Visa, MG monogram |
| `nora.okafor@example.com` | Consumer | Nora Okafor | Silver, Green Row |
| `anthony.russo@example.com` | Consumer | Anthony Russo | Gold + Key Visa, WS chef |
| `zoe.nakamura@example.com` | Consumer | Zoe Nakamura-Park | No rewards, PBT guest |
| `graham.whitfield@example.com` | Consumer | Graham Whitfield | Silver, RJ project |
| `diane.ashford@example.com` | Consumer | Diane Ashford | Gold + Key Visa, large furniture |
| `lillian.beaumont@example.com` | Consumer | Lillian Beaumont | Gold + Key Visa, 60+ luxury |
| `gold@rewards.com` | Rewards Test | Sarah Mitchell | Guaranteed Gold |
| `silver@rewards.com` | Rewards Test | James Hartwell | Guaranteed Silver |
| `none@rewards.com` | Rewards Test | David Thornton | Guaranteed None |
| `alex@b2b.com` | B2B Trade | Alex Rivera | Gold 10%, CA/NV exempt |
| `morgan@b2b.com` | B2B Trade | Morgan Chen | Diamond 15%, CA/OR/WA exempt |
| `jordan@b2b.com` | B2B Trade | Jordan West | Platinum 20%, 4-state exempt |
| `sam@b2b.com` | B2B Trade | Sam Patel | Gold 10%, TX exempt |
| `jamie@wsi.com` | Associate | Jamie Torres | 40%/20% employee discount |
| `casey@wsi.com` | Associate | Casey Liu | 40%/20% employee discount |
| `marcus@wsi.com` | Associate | Marcus Williams | 40%/20% + Memphis DC pickup |

---

## Headshot Credits

All persona headshots are from [Unsplash](https://unsplash.com), downloaded and self-hosted in `public/images/personas/` as JPGs. Used under the [Unsplash License](https://unsplash.com/license) (free for commercial and non-commercial use).
