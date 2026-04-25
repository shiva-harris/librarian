# PERSONAS.md — Patina User Personas

> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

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

## Rewards Test Accounts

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

Persona headshots are from [Unsplash](https://unsplash.com) (used under the [Unsplash License](https://unsplash.com/license)) and curated stock photography. All images are used for internal presentation purposes only.
