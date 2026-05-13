# Business Rules — How Checkout Actually Works


> Created: 2026-03-07 | Last updated: 2026-04-07 | v1.0.8.74

> **A note on accuracy.** These rules represent one person's best understanding of
> how WSI checkout works, built from direct experience, observation, and years of
> working within the system. They are not authoritative. WSI checkout is extraordinarily
> complex — hundreds of interacting systems, decades of accumulated business logic,
> and edge cases that no single person could fully catalog. Some rules here will be
> incomplete. Some will be slightly wrong. Some will be missing entirely. This document
> is a starting point that absolutely benefits from subject-matter experts filling in
> gaps, correcting details, and adding the rabbit holes that only someone who has lived
> inside a specific domain would know. If you spot something wrong, fix it. That's the
> whole point.
>
> **How to help.** We want to make this easy. Throughout this document you'll find
> open questions marked with ❓ where we know the rule exists but don't have the
> details right. If you're the person who knows the answer, a brief email reply is
> all it takes — we'll incorporate your input and credit the correction. We'd rather
> send five short emails to five different people than schedule a two-hour meeting
> where four of them sit silently. If you have expertise in a specific section,
> reach out to Shiva Harris and we'll send you targeted questions.
>
> Rules marked 🏢 are real WSI production rules (as best understood). Rules marked 🎭
> are Patina approximations for demo purposes. When you see both, now you know which
> is which.

![Checkout page where business rules govern pricing, shipping, eligibility, and payment logic](../screenshots/checkout-full-pottery-barn.png)

---

## Table of Contents

### Part I — THE BUSINESS
1. [Brand Architecture & Rules](#1-brand-architecture--rules)
2. [Product Architecture](#2-product-architecture)

### Part II — THE SHOPPING CART
3. [Cart Operations & Limits](#3-cart-operations--limits)
4. [Inventory & Availability](#4-inventory--availability)
5. [Item Type Eligibility](#5-item-type-eligibility)
6. [Special Item Types](#6-special-item-types)
7. [Protection Plans (Allstate)](#7-protection-plans-allstate)

### Part III — PRODUCT FEATURES
8. [Gift Indicator & Gift Options](#8-gift-indicator--gift-options)
9. [Personalization / Monogramming](#9-personalization--monogramming)
10. [Gift Registry](#10-gift-registry)
11. [Urgency Badges & Social Proof](#11-urgency-badges--social-proof)
12. [Promo & Seasonal Modes](#12-promo--seasonal-modes)

### Part IV — PRICING & PROMOTIONS
13. [Pricing & Discounts](#13-pricing--discounts)
14. [Tax](#14-tax)
15. [Promo Codes & Discount Stacking](#15-promo-codes--discount-stacking)
16. [Key Rewards Loyalty Program](#16-key-rewards-loyalty-program)
17. [Credit Cards & Financing](#17-credit-cards--financing)
18. [Associate & Trade Ordering](#18-associate--trade-ordering)

### Part V — SHIPPING & DELIVERY
19. [Shipping & Delivery Costs](#19-shipping--delivery-costs)
20. [Delivery Types & Routing](#20-delivery-types--routing)
21. [BOPIS (Buy Online, Pickup In Store)](#21-bopis-buy-online-pickup-in-store)
22. [CYODD (Choose Your Own Delivery Date)](#22-cyodd-choose-your-own-delivery-date)
23. [Rush Shipping (Next-Day)](#23-rush-shipping-next-day)
24. [Fulfillment & Distribution](#24-fulfillment--distribution)

### Part VI — THE CHECKOUT FLOW
25. [Accounts & Authentication](#25-accounts--authentication)
26. [Checkout & Payment](#26-checkout--payment)
27. [Orders & Sub-Orders](#27-orders--sub-orders)
28. [Order Confirmation](#28-order-confirmation)
29. [Checkout Error States](#29-checkout-error-states)
30. [Fraud & Security](#30-fraud--security)

### Part VII — POST-PURCHASE
31. [Returns & Exchanges](#31-returns--exchanges)

### Part VIII — PATINA CONVENTIONS
32. [Site Experience](#32-site-experience)
33. [Page Transitions](#33-page-transitions)
34. [Color Restrictions](#34-color-restrictions)

### Part IX — NEW FEATURES
35. [Shipment Consolidation](#35-shipment-consolidation)
36. [B2B Selective Checkout](#36-b2b-selective-checkout)
37. [Key Rewards Phone Enrollment](#37-key-rewards-phone-enrollment)
38. [Gift Giver Persona](#38-gift-giver-persona)
39. [Concierge Inventory Resolution](#39-concierge-inventory-resolution)
40. [Registry Completion Discount](#40-registry-completion-discount)
41. [PUNC (Pick Up Near Campus)](#41-punc-pick-up-near-campus)
42. [Furniture Item Taxonomy: Made-to-Order vs Quick Ship vs Casegoods](#42-furniture-item-taxonomy-made-to-order-vs-quick-ship-vs-casegoods)

---

## 1. Brand Architecture & Rules

The first thing to understand: WSI is nine separate stores that share plumbing.

### Separate Brand Architecture 🏢

| Rule | Detail |
|------|--------|
| Cart isolation | Each brand has its own cart — **no cross-brand carts** (e.g., cannot mix WS cookware + PB pillows in one checkout) |
| Separate sites | Each brand operates as a separate e-commerce site with its own checkout |
| Country separation | US and Canada have separate sites per brand (e.g., williams-sonoma.com vs williams-sonoma.ca) |
| Currency | Both US and Canadian sites display prices with a bare `$` sign — no currency code label. US prices are in USD, Canadian prices are in CAD, but neither site shows "USD" or "CAD" because `$` is unambiguous to the local audience. |
| Future direction | Unified cross-brand carts come up in every strategy meeting. They're a long-term aspiration, not currently planned. The hard question: if carts are shared, why have separate sites? There are good reasons on both sides. |

### Nine WSI Brands

| Brand | Abbr | Primary Color | Charity Partner |
|-------|------|--------------|-----------------|
| Pottery Barn | `pb` | `#000000` (black) | Habitat for Humanity |
| Williams Sonoma | `ws` | `#111827` (near-black) | No Kid Hungry |
| West Elm | `we` | `#212121` (dark gray) | One Tree Planted |
| Pottery Barn Kids | `pbk` | `#7B9EB8` (slate blue) | St. Jude |
| Pottery Barn Teen | `pbt` | `#2d4a2d` (forest green) | DoSomething.org |
| Mark & Graham | `mg` | `#2C1654` (deep purple) | Dress for Success |
| Rejuvenation | `rj` | `#5C6B73` (slate gray) | Rebuilding Together |
| Green Row | `gr` | `#454545` (medium gray) | World Wildlife Fund |
| Dormify | `dm` | `#FF6B6B` (coral) | Thrive Scholars |

> Note: The "Abbr" column shows the short abbreviation used in UI labels and documentation.
> Actual system brand IDs are kebab-case: `pottery-barn`, `williams-sonoma`, `west-elm`,
> `pottery-barn-kids`, `pottery-barn-teen`, `mark-and-graham`, `rejuvenation`, `green-row`, `dormify`.

### Brand Feature Flags

| Feature | PB | WS | WE | PBK | PBT | MG | RJ | GR | DM |
|---------|:--:|:--:|:--:|:---:|:---:|:--:|:--:|:--:|:--:|
| BOPIS | Y | Y | Y | Y | Y | - | Y | - | - |
| Ship to Store | Y | Y | Y | Y | Y | - | Y | - | - |
| White Glove | Y | Y | Y | Y | Y | - | Y | Y | - |
| Gift Wrap | Y | Y | Y | Y | Y | Y | - | Y | Y |
| Monogram / Personalization | Y | Y | Y | Y | Y | Y | - | - | Y |
| Perishable Foods | - | Y | - | - | - | - | - | - | - |

### Holiday vs Sale Participation 🏢

**People confuse these constantly.** Holiday-themed content and company-wide sale events are two different things.

| Type | What it means | Who participates |
|------|---------------|-----------------|
| **Holiday-themed content** | Seasonal banners, holiday urgency prompts, holiday delivery deadlines, holiday cart builder presets (Easter, Christmas, etc.) | Brands whose assortment fits the holiday — **assortment-driven, not calendar-driven** |
| **Company-wide sale events** | Premiere Day, Black Friday, Presidents Day sale, etc. | **All brands** — including RJ |

| Rule | Detail |
|------|--------|
| RJ and holidays | RJ is excluded from holiday-themed content (banners, delivery urgency, holiday presets) because RJ doesn't carry holiday-specific merchandise. **RJ fully participates in company-wide sale events.** |
| Examples | WS does St. Patrick's Day (food/entertaining). PBK does Easter (kids' baskets, bunny items). MG might do "fall colors" for Halloween but wouldn't do jack-o-lanterns. |
| No formal matrix | There is no top-down brand × holiday participation chart — it follows from the assortment |

### Pottery Barn Styling Exceptions

- Product images: 250 x 225 (landscape aspect ratio; all other brands use 250 x 250 square)
- Action links: optional lilac `#9B7EB4` (Patina-originated, not production PB — chosen to complement PB's palette; hover: `#7B5E9E`)
- `uiColor` override separate from `primaryColor`

### Brand fontScale (Mark & Graham) 🎭

| Rule | Detail |
|------|--------|
| What it does | Mark & Graham uses a `fontScale` of **1.22**, increasing all text sizes by 22% |
| Mechanism | Applied at the `<html>` root element via `document.documentElement.style.fontSize`, which causes **all rem-based Tailwind classes** to scale proportionally |
| Rationale | MG's core demographic skews older (60+) and benefits from larger, more legible text |
| Hard constraint | **Fixed pixel font sizes are prohibited** — `text-[Xpx]` and `fontSize: 'Xpx'` bypass fontScale and create inconsistent sizing. All font sizes must use rem-based Tailwind classes or rem-based arbitrary values. See §34 for the full no-fixed-pixel-fonts rule |
| Conversion reference | 10px = `0.625rem`, 11px = `0.6875rem`, 13px = `0.8125rem`, 15px = `0.9375rem` |
| Other brands | Currently only MG defines a non-default fontScale; all other brands use the browser default (1.0) |

**Source:** `src/data/brands.js` (`fontScale` property), `src/App.jsx` (root font-size application)

### Dark Mode Color Adaptation (Patina Only) 🎭

| Rule | Detail |
|------|--------|
| When it applies | **Patina mode only** — dark mode is a Patina-exclusive feature |
| Problem | Brand colors that are too dark for dark backgrounds (PB near-black `#000000`, WE dark gray `#212121`, MG deep purple `#2C1654`) become invisible or unreadable against dark surfaces |
| Solution | `getDarkBrandColor(brandId)` replaces problematic brand colors with warm complementary alternatives |
| Two color channels | Each brand defines separate dark-mode colors: **`ui`** (borders, radio fills, decorative elements) and **`cta`** (buttons — needs white text contrast) |
| MG example | `ui: '#a78bca'` (wisteria — lighter purple for decorative use), `cta: '#7c4fbf'` (amethyst — saturated enough for button backgrounds with white text) |
| PB example | Near-black replaced with warm taupe/stone tones that read as PB-authentic on dark surfaces |
| Non-dark brands | Brands whose colors already have sufficient contrast on dark backgrounds (e.g., WS red, PBK slate blue) may use their standard colors unchanged |

**Source:** `src/utils/ds.js` (`getDarkBrandColor()`), `src/App.jsx` (dark mode state)

### Donation Amounts (All Brands)

Pre-set options: $1, $5, $10, $25, $100

**Source:** `src/data/brands.js`, `src/data/charities.js`

---

## 2. Product Architecture 🏢

### Product Information Pages (PIPs)

| Rule | Detail |
|------|--------|
| WSI terminology | Product detail pages are called **PIPs** (Product Information Pages), not PDPs |
| Reviews | Only **WS brand** supports reviews, and only on **commodity products** (blenders, mixers, KitchenAids, etc.) — not on made-to-order furniture |
| Cross-sell | PIPs include "You May Also Like" product recommendations |

### SKU Structure

| Rule | Detail |
|------|--------|
| Current state | Each brand starts with a unique number prefix, but SKU numbers have **very little to do** with the item they represent |
| Problem | Brands are running out of SKU numbers and needing to retire/repurpose them |
| Future: Product Configurator | A different team is building a **Product Configurator** that creates custom SKUs on the fly when an item is configured and added to cart |
| Encoded SKUs | New format encodes attributes: e.g., `PB-UPLI363-BN-2C` = PB + Upholstered + Linen 363 fabric + Bench cushions + Nailhead arms |
| Variant relationship | Currently variants (color, size) are separate SKUs; the Configurator will make this more structured |

### Cross-Sell & Upsell 🏢

| Rule | Detail |
|------|--------|
| Current in-cart | **None** today — but the NLA/XBO alternative suggestions are a flavor of this ("replace, don't remove!") |
| Planned | Additional cross-sell and upsell features coming to the cart page later in the year |
| Product Rec carousels | Already exist below the cart page, on the order confirmation page, and on PIPs |
| Patina | Cart page and confirmation page both have recommendation carousels 🎭 |

---

## 3. Cart Operations & Limits

The cart is simpler than checkout but has its own quirks.

### Quantity & Size Limits

| Rule | Detail | Source |
|------|--------|--------|
| Quantity per SKU | Min **1**, max **99** (stepper disables at limits) | `CartItemRow.jsx` |
| Per-SKU quantity limit | **99** — system-wide maximum quantity per SKU in cart 🏢 | Business rule |
| Unique SKUs per cart | Max **99** 🏢 | Business rule |
| Order total ceiling | Max **$99,999** — exceeding triggers an error at cart-to-checkout transition 🏢 | Business rule |
| Ceiling error behavior | Customer is kicked back to cart with a message to call customer service | Business rule |
| Free swatch qty | Static display, no stepper | `CartItemRow.jsx` |

### Cart Persistence 🏢

| Rule | Detail |
|------|--------|
| Duration | Items stay in the cart for **30 days** |
| Reset | Visiting the cart **resets the 30-day timer** (cookie-based) |
| Expiration | If the customer does not visit the cart within 30 days, the cart is emptied |
| Storage | Cookie-based persistence |
| Known limitation | 30 days is fine for a candle. Not great for a $6,000 sectional where the shopping cycle is 6-8 weeks. This bites furniture customers. |

### Cart Merge on Sign-In 🏢

| Rule | Detail |
|------|--------|
| Strategy | **Guest cart wins** — signing in does NOT merge saved/account items into the active cart |
| Rationale | Without this rule, a shopper with 1 item signs in and suddenly sees 10 items totaling $5,000. That's not a feature — it's a jump scare. |
| Patina behavior | SignInModal from the cart banner restores 2–3 saved items as a demo, but CheckoutSignInGate explicitly does NOT restore items (prevents surprise at point of purchase) 🎭 |

### Cart Sharing 🏢

| Rule | Detail |
|------|--------|
| Mechanism | Share link creates a **copy** of the cart for the recipient |
| Not synchronized | Original cart is unchanged — recipient gets an independent duplicate |
| Use cases | Spousal approval, interior design consultations, registry planning |

### Sort & Display

| Rule | Detail | Source |
|------|--------|--------|
| Sort modes | "Added order" (insertion order) or "Delivery type" (by estimated arrival date) | `CartPage.jsx` |
| Sort within group | By delivery start date (`month*100 + day`). Items without parseable dates sort to end. | `CartPage.jsx` |
| Group display order | Fixed per `DELIVERY_GROUP_ORDER`, not affected by sort setting | `deliveryTypes.js` |
| Donation handling | Tracked separately: no discounts, no surcharges, no product count, no savings | `src/utils/pricing.js` `calculateCartTotals()` |
| Save for Later | Moves item to `savedItems` array; available when `removeAction='saveForLater'` | `useCart.js`, `CartPage.jsx` |

### Sets vs Eaches 🏢

| Rule | Detail |
|------|--------|
| Set | Single SKU, single price for the collection (e.g., 4-piece dinnerware set) |
| Each | Individual piece with its own SKU and price |
| Same product, two forms | Many products are sold both as a set and as individual eaches |
| Registry pain point | If someone buys 2 eaches from a 4-piece set, reconciling partial fulfillment against the set registry entry is complex |

---

## 4. Inventory & Availability

This is where checkout gets hard. Everything else is forms and math — inventory
is where the customer's expectations collide with reality.

![NLA flyout showing inventory resolution flow with remove and swap options](../screenshots/flyout-nla-group.png)

### Availability States 🏢

| State | Meaning | Purchase Order (PO) | Resolutions |
|-------|---------|:-------------------:|-------------|
| `available` | In stock at full qty | Has inventory | (no action needed) |
| `nla` | **No Longer Available** — not in stock and no current PO to replenish | No PO | Remove, Swap |
| `backorder` | On backorder — PO exists but delivery is delayed | Has PO | Remove, Keep & Wait, Swap |
| `partial` | Only some qty available | Partial inventory | Accept reduced qty, Remove, Swap |

### Key Definitions 🏢

| Term | What it actually means |
|------|----------------------|
| **NLA** | No Longer Available — gone, no purchase order to bring it back. Not "Not Locally Available" — people get this wrong all the time. |
| **Backorder / XBO** | There's a purchase order, but delivery is way out. **XBO (Extreme Backorder)** = 60+ days past the original estimate. The threshold is configurable. |
| **Typical backorder** | ~45 days for most items; furniture from offshore sources can be 12+ weeks |

### Partial Availability 🏢

| Rule | Detail |
|------|--------|
| Behavior | WSI **automatically adjusts the quantity** to what is available |
| No split shipment | Available units are reserved and shipped; remainder is NOT backordered |
| Customer responsibility | If they want the rest, they place a new order. The system won't backorder the shortfall. |

### Inventory Visibility 🏢

| Rule | Detail |
|------|--------|
| Customer-facing | Customers do **not** see actual stock quantities today |
| Availability display | Binary approximation: in stock / out of stock / backordered |
| Inventory cache | Positions are cached and updated regularly throughout the day |
| Force refresh | If selling velocity of an item increases dramatically, the inventory cache may **force-update** |
| Future direction | When a customer requests qty X and only Y is available, give them the option to take Y — this is the NLA/XBO/Partial Availability feature Patina demonstrates |

### Inventory Reservation 🏢

| Rule | Detail |
|------|--------|
| Cart reservation | Items in cart are held for **20 minutes** before being released back to available inventory |
| BOPIS reservation | Inventory reserved **immediately** on order placement |
| Peak traffic | Race conditions possible during very busy periods (two orders hit the same last unit) |
| Countdown timers | The capability exists — it was used during COVID when inventory pressure was real. Purely cosmetic though; the actual timer is the 20-minute reservation. Not currently active. |

### Order Difficulty 🎭

| Rule | Detail |
|------|--------|
| Definition | An **Order Difficulty** is any event where something goes wrong during the normal flow of an order — an item becomes NLA, enters extreme backorder, is partially available, or a system/inventory error occurs. Not the customer's fault. |
| Probability | In Patina, ~1 in 100 checkout transitions randomly triggers an order difficulty on non-scenario carts |
| Scope | 1–3 cart items are randomly assigned NLA, backorder, or partial availability |
| Weighting | Single-type difficulties (NLA, backorder, or partial alone) are ~85% of cases; combo scenarios (multiple types at once) are ~15% |
| Guards | Never fires on scenario carts (which have their own flyout triggers), carts with fewer than 2 items, or donation line items. At least 1 item always remains available. |
| Trigger point | Fires at the cart→checkout transition (after sign-in or guest checkout selection) |
| Resolution | The inventory flyout opens automatically; customer resolves items using the standard NLA/backorder/partial flows |

### Alternative Product Selection 🏢

| Criteria | Detail |
|----------|--------|
| Same category | Must be the same item type as the unavailable item |
| In stock | Must be currently available |
| Same quantity | Must be able to fulfill the customer's originally requested quantity |
| Same or earlier delivery | Must deliver within the same window or sooner |
| No price constraint | Alternatives can be higher or lower priced |
| No collection matching | Not required to be from the same collection/family |

### Backorder Copy Rules 🎭

The word "backordered" is **never** used in customer-facing copy. It's warehouse language — customers don't know what a purchase order is and don't care.

| Surface | Use instead |
|---------|-------------|
| Inline cart / registry banner | "Ships around [Month Year] when restocked." |
| Flyout heading | "Revised Delivery Estimate" |
| Flyout badge | "REVISED ESTIMATE" |
| Flyout body | "Good news — this one's still available, just with a longer lead time." |
| Flyout title bar | "These Need a Little More Time" / "This One's Coming — Just Not as Fast" |

The `backorderTone: 'positive'` Control Panel setting is the **default and the standard**. The `'standard'` tone (which surfaces "backordered" language) exists only as a demo toggle to show the contrast — not a production option. Internal identifiers (`availability: 'backorder'`, `isBackorder`, `backorderDate`) use the technical term freely; this rule governs copy only.

### Patina Implementation 🎭

- Static alternatives keyed by `itemNum` in `src/data/alternatives.js`
- Fallback: generate 3 brand-specific random products of same type
- Display modes: carousel, stacked, or grid (configurable)

**Source:** `src/hooks/useFlyoutLogic.js`, `src/hooks/useFlyoutState.js`, `src/components/flyout/`

### Flyout Flow

1. User loads a scenario (NLA, Backorder, Partial, or Worst Case)
2. User clicks "Trigger Flyout"
3. `triggerFlyout()` snapshots unavailable items, groups by type
4. Groups processed in order: all NLA -> all partial -> all backorder
5. Within each group, items are processed individually
6. User resolves each item (remove / swap / keep / accept partial)
7. Decisions queued in `pendingDecisionsRef`, applied atomically on flyout close
8. Confirmation toasts auto-dismiss after 5 seconds

### Four Scenario Presets

| Scenario | Composition |
|----------|-------------|
| NLA | 3 available + 1 NLA item |
| Backorder (XBO) | 3 available + 1 backorder item |
| Partial | 3 available + 1 partial item |
| Worst Case | 4 available + 4 NLA + 2 partial + 3 backorder (13 items) |

Templates use generic `itemTypeId` references, resolved to brand-specific products at runtime
via `getRandomProduct()`. Items missing from a brand's catalog are silently dropped.

**Source:** `src/data/scenarios.js`

### Back-in-Stock Notifications 🏢

| Rule | Detail |
|------|--------|
| Status | **Not offered.** WSI does not currently provide back-in-stock alerts. |
| History | Comes up every year. Never gets built. |

---

## 5. Item Type Eligibility

### Delivery Eligibility by Category

| Category | White Glove | Doorstep | BOPIS | Ship to Store |
|----------|:-----------:|:--------:|:-----:|:-------------:|
| **Sofa** | Required | No | No | No |
| **Dining Table** | Required | No | No | No |
| **Bed Frame** | Required | No | No | No |
| **Dresser** | Required | No | No | No |
| **Accent Chair** | Default | Optional | Yes | Yes |
| **Bookcase** | Default | Optional | Yes | Yes |
| **Coffee Table** | Default | Optional | Yes | Yes |
| **Console** | Default | Optional | Yes | Yes |
| **Mattress** | Default | Optional | No | No |
| **Armoire** | Default | Optional | No | No |
| **Sideboard** | Default | Optional | No | No |
| **Lamp** | No | Default | Yes | Yes |
| **Chandelier** | No | Default | Yes | Yes |
| **Rug** | No | Default | Yes | Yes |
| **Candle, Vase, Pillow, etc.** | No | No | Yes | Yes |
| **Gift Card (eGift)** | No | No | No | No |
| **Perishable Food** | No | No | No | No |

Key distinction: **White Glove "Required"** items (sofa, dining table, bed frame, dresser) cannot
be downgraded to doorstep delivery. **White Glove "Default"** items can optionally use doorstep
instead.

**Source:** `src/data/itemTypes.js` (40 item types, each with `whiteGlove`, `doorstep`,
`bopisEligible`, `shipToStoreEligible` fields)

### Order-Level Delivery Selection (Furniture Checkout)

🎭 **Patina simulation** — In production, the WG/Doorstep choice would be stored on the
product record per-SKU. Patina simulates this with a deterministic per-item heuristic.

**The core rule: no mixing delivery types in a single order.**

White Glove and Doorstep are mutually exclusive at the order level. A customer cannot have
some items delivered White Glove and others Doorstep in the same order. The entire order
ships one way. This simplifies scheduling, pricing, and the customer's mental model.

**How the gate works:**

| Condition | Result | UI |
|-----------|--------|----|
| **Any item is WG-only** (made-to-order, type-locked, or probabilistically selected) | All **furniture** items lock to White Glove | Confirmation banner: "White Glove Delivery — included for your furniture" |
| **All items are doorstep-eligible** | Customer chooses | Two radio cards: White Glove (recommended) vs. Doorstep (save ~$100/item) |

There is no partial state among furniture delivery types. One WG-only item in an order locks all furniture to White Glove.

**Mixed-cart shipping (the painful truth):** Non-furniture items in the same order (throw pillows, candles, tabletop, etc.) are **not** covered by White Glove. They ship via standard parcel with their own separate shipping charges — on top of the White Glove flat rate. Customers pay both. This is company policy. The banner copy must never imply WG covers "all items" — only the furniture gets that treatment.

**Per-item doorstep eligibility (`isDoorstepEligible()`):**

Three-tier decision tree, evaluated per item:

1. **Made-to-order items → always WG.** Custom fabric, long lead time, always needs setup.
2. **Item type doesn't include doorstep → WG only.** Sofas, dining tables are type-locked.
3. **Item type supports both → seeded-random selection.** A deterministic hash (DJB2) of
   the item number produces a 0–1 value compared against a per-category probability. Same
   item always gets the same result across renders.

**Doorstep probability by category:**

| Category | Probability | Rationale |
|----------|:-----------:|-----------|
| Sofa | 0% | Never — too large, always needs room placement |
| Dining Table | 10% | Rarely — most need assembly |
| Chandelier | 15% | Fragile, prefers professional install |
| Bed Frame | 30% | Panel beds can flatpack; upholstered don't |
| Accent Chair | 35% | Depends on construction |
| Dresser | 55% | Casegoods are often flatpackable |
| Desk Chair | 65% | Usually shipped boxed |
| Lamp | 70% | Usually boxed, no assembly |
| Desk | 75% | Majority flatpack |
| Bookcase | 80% | Classic flatpack |
| File Cabinet | 85% | Small, ships in a box |
| Rug | 95% | Rolled, essentially always doorstep |

**Why seeded-random?** In production, this would be a boolean on the product record —
a buyer or merchandiser marks each SKU as doorstep-eligible or not. Patina doesn't have
real product records, so the hash gives us a stable, realistic distribution: some beds
offer doorstep, others don't, and the mix feels natural rather than all-or-nothing.

**Pricing difference:**

| Delivery Type | Surcharge | Window |
|---------------|:---------:|--------|
| White Glove | $149/item | 14–28 days |
| Doorstep | $49/item | 7–14 days |

The ~$100 savings per item is surfaced on the Doorstep radio card as a motivator.

**Source:** `src/utils/eligibility.js` (`isDoorstepEligible`, `DOORSTEP_PROBABILITY`,
`seededRandom`), `src/furniture/FurnitureCheckoutPage.jsx` (`orderAllDoorstepEligible`
gate), `src/data/deliveryTypes.js` (surcharges and windows)

---

## 6. Special Item Types

### eGift Cards (`giftCard`)
- Delivery: Digital (instant)
- No protection plan, no Save for Later
- Qty stepper available (buy multiple at different amounts)
- Editable details: To, From, Email, Message, Delivery Date (via GiftCardModal)

### Physical Gift Cards (`physicalGiftCard`)
- Delivery: Ship to Home
- Ships like regular product — **set SKUs with fixed dollar amounts** ($25, $50, etc.) 🏢
- Editable details via GiftCardModal

### Gift Card Business Rules 🏢

| Rule | Detail |
|------|--------|
| Physical denominations | Fixed SKUs: $25, $50, $75, $100, $150, $200, $250, $500 (set amounts, not custom) |
| eGift card range | System supports $0–$2,000, but business rule enforces **$25 minimum, $500 maximum** across all brands |
| Max may change | $500 cap is a business decision, not a system limit — may increase (especially for RJ where $500 doesn't go far) |
| Purchase channels | Available on site and in-store (physical) |
| Cross-brand tender | Gift cards are accepted **cross-brand within the same market** — a WS gift card works at PB, WE, etc., both online and in stores. US-issued cards work on any US brand; CA-issued cards work on any CA brand. **Cross-market redemption is not allowed** (no US card on a CA brand, no CA card on a US brand). 🏢 |
| Cannot buy with gift card | If a gift card is in the cart, **gift card cannot be used as payment** on that order — even if other non-gift-card items are also in the cart |
| Redemption limit | Maximum **10 combined** gift cards + reward certificates per order 🏢 |
| Gift card format | **16-digit** card number + **8-digit PIN** 🏢 |
| Reward cert format | **12-digit** certificate number, **no PIN** 🏢 |
| Balance behavior | When redeemed, the **entire remaining balance** is applied to the order. Remainder (if any) can be covered by credit card, PayPal, Apple Pay, or Affirm. |

### Free Swatches (`freeSwatch`)
- Price: $0 — displayed as **FREE** (zero-dollar display rule). Excluded from order totals.
- Delivery: Free Swatches group (3-5 days)
- No qty stepper (static "Quantity: X")
- No protection plan, no Save for Later

### Donations (`donation`)
- Price: custom amount chosen by user
- Delivery: Digital (no physical shipping)
- No SKU, no tax (tax-deductible)
- Tracked separately from product subtotal/savings
- Brand-specific charity partner (see Brand-Specific Rules)

### Perishable Foods (`perishableFood`)
- Delivery: Perishable group with CYODD calendar
- Williams Sonoma only (`brand.features.perishableFood`)
- Not BOPIS eligible
- **Non-returnable** 🏢
- Flags: `['perishable', 'expeditedOnly']`

### Subscriptions / Recurring Orders 🏢

| Rule | Detail |
|------|--------|
| Status | **Not offered** as a true subscription service |
| Closest equivalent | Bundled multi-delivery products like "3 Months of Cheese" — a single purchase that results in 3 separate monthly deliveries, but it is one order, not a recurring charge |
| Opportunity | The business recognizes opportunity here, but WSI's assortment doesn't lend itself to high-frequency repeat purchases across most brands. WS food/tabletop is the closest fit, but not consistent enough to justify a subscription platform. |
| Future | Comes up frequently in internal discussions but no concrete plans |

**Source:** `src/data/itemTypes.js`

---

## 7. Protection Plans (Allstate)

Protection plans are one of the most nuanced parts of the cart. The eligibility
rules are straightforward until B2B accounts enter the picture.

| Rule | Detail |
|------|--------|
| Pricing formula | ~11% of effective unit price, rounded to nearest dollar |
| Price base | Sale price if on sale, regular price otherwise. Promos do NOT affect it. |
| Payment | Full plan price charged upfront when the item ships. **Never** display per-year pricing — it is misleading. |
| Plan duration | **3-year** plans for Furniture, Lighting, Rugs, and Electrics. **5-year** plans for Mattresses. |
| Mattress protector requirement | Mattress plans are contingent on using the **mattress protector** that Allstate ships to the customer upon plan purchase. If the protector is not on the mattress at the time of a claim, the claim is likely to be **denied**. This is unique to mattress plans — no other category has a physical prerequisite. |
| Eligibility | Both **White Glove** and **Ship to Home** items in eligible categories |
| Eligible categories | Furniture (sofa, dining table, bed frame, dresser, accent chair, bookcase, coffee table, console, mattress, armoire, sideboard), Lighting (lamp, chandelier), Rugs (rug, runner) |
| WS electrics | Williams Sonoma also covers: stand mixer, blender, espresso machine, food processor |
| Display | Cosmetic only (checkbox in cart, no actual plan applied) 🎭 |

### Brand-Specific Headlines

| Brand | Headline |
|-------|----------|
| Pottery Barn | "Worth Protecting" |
| Williams Sonoma | "Safeguard Your Investment" |
| Pottery Barn Kids | "Kid-Proof It" |
| Pottery Barn Teen | "Accidents Happen" |
| West Elm | "Keep It Flawless" |
| Mark & Graham | "Protect What's Personal" |
| Rejuvenation | "Preserve the Craft" |
| Green Row | "Sustain Your Investment" |
| Dormify | "Dorm-Proof It" |

In **Today mode**, all brands display the plain label "Add:" instead of these headlines. The brand personality taglines only appear in Patina styling mode.

**Source:** `src/components/cart-page/CartItemRow.jsx` `PROTECTION_COPY`

### B2B / Trade Account Ineligibility 🏢

| Rule | Detail |
|------|--------|
| B2B accounts | Protection plans are **not available** for B2B/trade professional accounts |
| Detection | B2B status detected at sign-in via email domain |
| UI suppression | When signed in as B2B, the "Add Protection Plan" row **does not appear** on any cart item |
| Sign-in edge case | If a guest adds protection plans to cart items, then signs in as B2B, the plans must be **removed from the cart** and the customer **notified** |
| Production bug | In production today, plans are **not removed** on B2B sign-in. They silently stay in the cart. The customer thinks they have coverage. They don't. |
| Notification (new) | Cart should display a dismissible banner: "X protection plan(s) removed — not available for business accounts." This is a **net-new UX pattern** that does not exist in production today. |

See also: [§18 Associate & Trade Ordering](#18-associate--trade-ordering)

---

## 8. Gift Indicator & Gift Options

| Rule | Detail |
|------|--------|
| "This is a Gift" checkbox | Available for regular ship-to-home items only |
| Not available for | White Glove items, special items (gift cards, donations, swatches) |
| Checkbox color | Uses `brand.uiColor` when checked |
| Gift count | Passed to GiftOptionsModal via `giftItemCount` prop |

### Gift Wrapping 🏢

| Rule | Detail |
|------|--------|
| Price | **$9.50** per item |
| Availability | **All brands except Rejuvenation** offer gift wrap (`giftWrap: false` on RJ) |
| Promo discounting | Infrastructure exists for promo/system-applied free gift wrap, but hasn't been used in years |
| Premium tiers | Not currently offered — long-term goal |
| Style control | `giftWrapStyle` setting: 'selector' / 'segmented' / 'dropdown' |

### Gift Messaging 🏢

| Rule | Detail |
|------|--------|
| Character limit | **250 characters** |
| Emoji support | **No** — text only (desired future feature) |
| Content moderation | **None currently** — identified gap; should be added |

**Source:** `src/components/cart-page/CartItemRow.jsx`, `src/components/checkout/GiftOptionsModal.jsx`

---

## 9. Personalization / Monogramming

### Design Templates (8 total)

| # | Design | Max Chars | Font |
|---|--------|-----------|------|
| 1 | Classic Script | 3 (monogram) | Great Vibes |
| 2 | Block Letters | 3 (monogram) | Oswald |
| 3 | Garamond | 9 | EB Garamond |
| 4 | Nursery | 9 | Patrick Hand |
| 5 | Modern Sans | 9 | Montserrat |
| 6 | Varsity | 9 | Bungee Shade |
| 7 | Copperplate | 3 (monogram) | Cinzel |
| 8 | Whimsy | 9 | Schoolbell |

### Personalization Flow

Three-step modal: **Select Design** -> **Edit Text + Color** -> **Summary**

Personalization details (design name, text, thread color swatch, fee, non-returnable
warning) are visible on **both Cart and Checkout pages** with "Edit Design" link to
reopen the PersonalizationModal from either page.

### Brand Coverage 🏢

| Rule | Detail |
|------|--------|
| Availability | **Almost every brand** offers some level of personalization or monogramming |
| Exceptions | Green Row does not offer personalization (sustainability/recommerce model). Dormify is disabled. |
| Types | Embroidery, monogramming (type varies by brand and product) |

### Fulfillment 🏢

| Rule | Detail |
|------|--------|
| Production | Done **in-house** at WSI distribution centers (advanced personalization tech) |
| Added time | **3-5 business days** added to delivery window |
| Competitive advantage | In-house DCs with advanced tech — not outsourced to third parties |

### Eligibility

| Item Type | Brand | Required? |
|-----------|-------|-----------|
| `pbkPersonalizedBlanket` | PBK | Yes (built-in) |
| `pbkPersonalizedPillow` | PBK | Yes (built-in) |
| `pbtPersonalizedTee` | PBT | Yes (built-in) |
| `mgPersonalizedStationery` | MG | Yes (built-in) |
| `pbPersonalizedBedding` | PB | Yes (built-in) |
| Other items with `monogramEligible: true` | Any | Optional |

- Brand must have `features.monogram = true` for optional monogramming
- Each brand has its own color palette for personalization (not generic rainbow)
- Mark & Graham defaults monogram to ON

**Source:** `src/data/personalizationDesigns.js`, `src/components/checkout/PersonalizationModal.jsx`, `src/data/itemTypes.js`

---

## 10. Gift Registry

| Mode | Behavior |
|------|----------|
| **Off** | No registry display |
| **Badge** | Gift-bow ribbon icon on product image corner + registrant name below |
| **Grouped** | Section headers group items by registrant |
| **Card** | Card-style wrapper with registry info per item |

- Any of the 40 item types can be a registry item (no restriction)
- Registry display modes are cart-page only (badge/grouped/card not applied to checkout)
- Badge color: warm rose `#e8637e`
- **Auto gift options:** Registry items automatically have "This is a gift" pre-checked — people buying from a registry are sending a gift, so gift messaging is enabled by default
- **Registry address privacy (checkout):** Privacy depends on registrant preference 🏢:
  - **If registrant hides address:** Checkout shows "Delivering to [Registrant Name]"
    with a privacy banner: "Registry items ship directly to the registrant. Address
    hidden for privacy." The street address is completely hidden.
  - **If registrant allows address display:** The registrant's preferred ship-to address
    is shown. The "preferred" address depends on registry context — pre-event, post-event,
    bride's address, groom's address, etc., as configured in the registry.
  - The "Change Address" link remains visible for non-registry items or billing changes.

### Wishlist vs Registry 🏢

| List Type | Scope | Detail |
|-----------|-------|--------|
| **Save for Later** | Cart-adjacent | Items removed from cart, kept for easy re-add |
| **Favorites** | Account-level | Separate bookmarked/hearted items list |
| **Wishlist** | PT only | Forked from the Registry system — PT-specific feature |
| **Registry** | PB, PBK, etc. | Gift registry for weddings, baby, etc. |

These are four distinct systems with different origins and purposes.

**Source:** `src/components/cart-page/CartItemRow.jsx`, `src/components/checkout/CheckoutPage.jsx`

---

## 11. Urgency Badges & Social Proof

| Feature | Pattern | Source |
|---------|---------|--------|
| Low stock badges | Every 4th item (idx % 4 === 1): "Only X left — order soon" | `CartPage.jsx` normalization |
| Social proof | Every 3rd item (idx % 3 === 0): "Over X people recently added this" | `CartPage.jsx` normalization |
| Stock counts | Cycle: 2, 3, 1, 5, 4 | `CartPage.jsx` |
| Exclusions | Not applied to donations, free swatches, gift cards | `CartPage.jsx` |

- Low stock renders in red (`text-red-600 font-medium`) in delivery bar
- Social proof renders in gray (`text-gray-500`) below warnings
- Applied to both scenario and cart-builder items

**Source:** `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`

### "Only X Left" Threshold 🏢

| Rule | Detail |
|------|--------|
| Configuration | Thresholds are set **per category, per brand** via a JSON configuration object |
| Example values | `bedding: 100`, `furniture: 20` — each category has its own threshold per brand |
| Trigger | When the inventory cache shows stock at or below the category threshold, the "Only X left" message begins to display |
| Variation | Thresholds differ across brands because sell-through rates and stock depth vary by category — bedding might show the badge at 100 units while furniture shows it at 20 |

---

## 12. Promo & Seasonal Modes

| Mode | Behavior |
|------|----------|
| **Sale Mode** | Site-wide promotional banner; items can have `onSale` discount attribute |
| **Holiday Mode** | Shipping deadline urgency copy on delivery lines (e.g., "Order by Dec. 15") |

Both are toggled via Control Panel settings. They can also be activated by cart builder
preset overrides (Sale Event, Holiday Event) and are **automatically reset** when the
cart is cleared.

![Annotated Sale Mode showing promotional banner and sale price treatments](../screenshots/annotated/annotated-sale-mode.png)

*Sale Mode activates site-wide promotional banners and enables sale price display on eligible items.*

### Sale Events 🏢

| Rule | Detail |
|------|--------|
| Coordination | **Company-wide** — sales are coordinated across all brands, **including RJ** |
| Participation | **All brands** participate in company-wide sale events (unlike holiday-themed content, which is assortment-driven) |
| Timing | Mostly aligned with holidays (Memorial Day, July 4th, Labor Day, Black Friday, etc.) |
| Premiere Events | Special curated collection/launch sales, run periodically outside the holiday calendar |

![Annotated Holiday Mode showing shipping deadline urgency copy on delivery lines](../screenshots/annotated/annotated-holiday-mode.png)

*Holiday Mode adds shipping deadline urgency copy to delivery lines and enables holiday-themed content.*

### Holiday Event System

| Rule | Detail |
|------|--------|
| Holiday calendar | 11 US retail holidays from New Year's through Christmas |
| Dynamic theming | Cart builder "Holiday Event" preset auto-detects the next upcoming holiday |
| Item pools | Each holiday has a curated pool of item types (e.g., Easter = dinnerware, glassware, planters, candles, vases, bath towels) |
| Preset behavior | Generates 4-7 random items from the holiday pool with ~40% on sale |
| Settings override | Activates `holidayMode: true` when loaded; reverted on cart reset |

**Source:** Control Panel toggles, `src/data/roomPresets.js`

---

## 13. Pricing & Discounts

Pricing looks simple until you account for sale types, promo codes, associate discounts,
and protection plan calculations all interacting. Here's how it actually works.

![Annotated pricing breakdown showing subtotal, shipping, tax, and order total callouts](../screenshots/annotated/annotated-pricing-breakdown.png)

*Order summary pricing breakdown: subtotal, shipping fees, estimated tax, and total are calculated per the rules below.*

| Rule | Detail | Source |
|------|--------|--------|
| Effective unit price | `basePrice * (1 - discount% / 100)` | `src/utils/pricing.js` `calculateItemPrice()` |
| Discount priority | Only ONE sale type can be active: `onSale` > `clearance` > `outlet` (mutually exclusive) | `src/utils/pricing.js` `calculateItemPrice()` |
| Promo eligibility | Separate from sale status: `promoEligible` vs `promoIneligible`. Promos do not affect the effective price used for protection plan pricing. | `src/utils/eligibility.js` |
| Personalization surcharge | **$17** per item for monogram/personalization 🏢 | `PersonalizationModal.jsx`, `CartItemRow.jsx` |
| Gift wrap fee | **$9.50** per item 🏢 — offered across all brands; can be waived by promo/system-applied free gift wrap | `GiftOptionsModal.jsx` |
| Delivery surcharge | `deliverySurcharge * quantity` (per-item, additive on top of group shipping fees) | `src/utils/pricing.js` `calculateSurcharge()` |
| Line total | `effectiveUnitPrice * quantity`, rounded to nearest cent | `src/utils/pricing.js` `calculateLineTotal()` |
| Savings calculation | `(basePrice * qty) - (effectivePrice * qty)` per item, summed across cart | `src/utils/pricing.js` `calculateCartTotals()` |
| Rounding | All money amounts rounded to nearest cent: `Math.round(x * 100) / 100` | `src/utils/pricing.js` throughout |

### Cart Price Updates 🏢

| Rule | Detail |
|------|--------|
| Price changes | Cart **always reflects the current selling price** — prices update immediately when they change |
| Price lock | **None.** There is no price-lock on items in the cart. |
| Implication | A customer who adds an item at $99 might come back and see it at $119. Or $79. The cart always reflects the current price. |

### Price Endings Convention 🏢

| Price Type | Ending | Example | Meaning |
|------------|--------|---------|---------|
| **Regular price** | Round dollar (`.00`) | $149, $299 | Full retail — `regularPrice === sellingPrice` |
| **On sale** | `.99` | $119.99, $249.99 | Temporary/limited-time markdown — `sellingPrice < regularPrice` |
| **Final sale / clearance** | `.97` | $49.97, $129.97 | Permanent markdown, no returns — `sellingPrice < regularPrice` |

- `regularPrice` is the normal retail price for an item.
- `sellingPrice` is what the customer actually pays. When on sale or clearance, `sellingPrice < regularPrice`; otherwise they are equal.

### Price Display Formatting

| Rule | Detail |
|------|--------|
| Round dollars | Strip `.00` — display **$149**, not $149.00 |
| Sale prices | Show cents — display **$119.99** |
| Clearance prices | Show cents — display **$49.97** |
| Zero-dollar items | Display **FREE** instead of $0. Applies to free swatches and any other $0 item. |
| Principle | Only `.00` endings are trimmed; `.99` and `.97` always display their cents |

### Clearance Pricing 🏢

| Rule | Detail |
|------|--------|
| Price convention | Clearance prices **always end in $.97** (e.g., $49.97, $129.97) |
| Sale status | Clearance = **final sale** — no returns, no cancellations |
| Distinction from sale | Sale = percentage off, temporary/limited time, normal return policy. Clearance = permanent markdown, $.97 price, final sale. |

### Discount Stacking 🏢

| Rule | Detail |
|------|--------|
| Stacking principle | Promos of **different award types** can combine, but only **up to 2 types** |
| System-applied promos | Auto-detected from card PAN range, session context, account status — invisible to customer |
| Example combos | Free shipping + merchandise discount ✅, Free gift wrap + free shipping ✅ |
| Cannot stack | Two promos of the same award type ❌ |
| No free shipping threshold | Free shipping is **always** facilitated by a promo code or system-applied promo — there is no automatic free shipping above a dollar threshold 🏢 |

### Award Types 🏢

| Award Type | Description |
|------------|-------------|
| Free Shipping | $0 shipping (often system-applied via CBCC/PLCC detection) |
| Merchandise Discount | Percentage or flat dollar off product subtotal |
| Free Gift Wrap | Waives the $9.50 gift wrap fee |
| Free Monogramming | Waives the personalization surcharge |
| B2B Pricing | Trade professional discount tier |
| Registry Completion | Post-registry discount for items not received as gifts |
| Single-Use | One-off codes for appeasements or special events |

**Source:** `src/utils/pricing.js`, `src/components/checkout/CheckoutPage.jsx`

### Price Matching 🏢

| Rule | Detail |
|------|--------|
| Competitor price match | **Limited** — WSI will price-match competitors on commodity items that aren't sold exclusively by WSI |
| Exclusive products | **No price match** — most WSI inventory is exclusive/proprietary and not sold by other retailers, so price matching rarely applies |
| Mechanism | Handled by customer service, not an automated checkout feature |

---

## 14. Tax

### Real Tax System 🏢

| Rule | Detail |
|------|--------|
| Engine | **Vertex** — third-party tax engine managing all tax rules, tax holidays, ZIP+4 rate differences |
| Granularity | Tax calculated at the **item level** (not order level) — different product categories may have different rates |
| Integration | Vertex results are bubbled up through the **Pricing Service** into Checkout at the time inventory is reserved |
| Category differences | Some states exempt clothing, food is taxed differently, etc. — all handled by Vertex |
| Timing | Tax is calculated when inventory is reserved, not earlier |

### Patina Implementation 🎭

| Rule | Detail | Source |
|------|--------|--------|
| Tax rate | **8.75%** (0.0875) — flat rate approximation | `src/utils/constants.js` `SF_TAX_RATE`; imported into `src/utils/pricing.js` |
| Tax base | Applied to product subtotal only (after discounts) | `src/utils/pricing.js` `calculateCartTotals()` |
| Tax exclusions | Donations (tax-deductible), delivery surcharges, and shipping fees are NOT taxed | `src/utils/pricing.js` `calculateCartTotals()` |
| Grand total formula | `subtotal + surcharges + tax + donations` | `src/utils/pricing.js` `calculateCartTotals()` |

### Tax Exemption (B2B) 🏢

| Rule | Detail |
|------|--------|
| Eligibility | Trade/business customers with tax-exempt credentials |
| Scope | State-by-state — exemption only applies when shipping to a state where the customer has a valid exemption on file |
| Activation | Customer must opt in at checkout (not automatic) |
| Account detection | Credentials matched at login to identify exempt states |
| Status | Not yet implemented in Patina — future enhancement to improve the B2B checkout experience |

---

## 15. Promo Codes & Discount Stacking

### Demo Promo Codes 🎭

| Code | Type | Effect |
|------|------|--------|
| `SAVE10` | Percent | 10% off subtotal |
| `SAVE20` | Percent | 20% off subtotal |
| `WELCOME15` | Percent | 15% off subtotal |
| `SHIP4FREE` | Free Shipping | $0 shipping |
| `TAKE25` | Flat | $25 off subtotal |
| `VIP50` | Flat | $50 off subtotal |

### Promo Application Rules

| Rule | Detail |
|------|--------|
| One customer-entered promo per order | Only one manually typed promo code allowed 🎭 |
| System-applied promos | Auto-applied based on card PAN range, account status, session context — invisible to customer 🏢 |
| Stacking | Different award types can combine (**max 2**). Same award type cannot stack. 🏢 |
| Application order | Promo discount applied after sale discounts, before tax |
| Flat discount cap | Flat discounts capped at subtotal (cannot go negative) |
| Free shipping | Overrides calculated shipping to $0 |
| Display | Applied promo shows as success pill with X to remove; invalid codes show error message |

### Promo Code Usage Types 🏢

| Rule | Detail |
|------|--------|
| Multi-use (public) | Most promos are **multi-use** — the same code works for any customer (e.g., site-wide free shipping codes) |
| Single-use (unique) | Single-use codes tied to a specific customer **still exist** but WSI has largely moved away from them |
| Direction | Strong trend toward multi-use public promos over unique single-use codes |

### Promo Code Administration 🏢

| Rule | Detail |
|------|--------|
| Admin tool | **Promo Admin Gateway** — a dedicated tool for creating, scheduling, and managing promo codes |
| Brand ownership | Each brand manages its own promos independently through the gateway |
| Cross-brand codes | Promo codes are **NOT cross-brand** — a WS code does not work at PB. However, nothing stops two brands from creating the same code independently (they each must set it up) |
| System-applied promos | Auto-applied promos (B2B discounts, Registry Completion Discount, free shipping for first-time CBCC, associate discounts) are **IT-authored** — only the Prod Support / IT team can create these |
| Brand Ops promos | Brand Operations teams create customer-entered promos (regular codes) and can also set up batches of single-use codes (though single-use is increasingly rare) |
| Two categories | **IT-authored** (system-applied, invisible to customer) vs. **Brand Ops-authored** (customer-entered into a field) |

### Gift Card & Reward Certificate Redemption

| Rule | Detail |
|------|--------|
| Combined limit | Maximum **10** gift cards + reward certificates per order 🏢 |
| Balance behavior | **Entire remaining balance** is applied to the order — cannot partially use a gift card 🏢 |
| Remainder | If gift card doesn't cover the total, remainder goes to credit card, PayPal, Apple Pay, or Affirm 🏢 |
| Balance display | Shows amount **applied to the order** only — does **not** show remaining gift card balance 🏢 |
| Cross-brand | Gift cards work **across all brands within the same market** (US-to-US, CA-to-CA), online and in-store. Cross-market redemption (US ↔ CA) is **not allowed**. 🏢 |
| Cannot buy with GC | If a gift card is in the cart, gift card **cannot be used as payment** — even with mixed items 🏢 |

### Card / Certificate Formats 🏢

| Type | Number Format | PIN | Detail |
|------|--------------|-----|--------|
| Gift card | **16 digits** | **8-digit PIN** required | Physical cards have fixed denominations; eGift cards have custom amounts |
| Reward certificate | **12 digits** | **No PIN** | Issued as reward payouts in $10 increments from Key Rewards |

#### Patina Implementation 🎭
- Gift cards require exactly 16 digits + 8-digit PIN; reward certs require exactly 12 digits (no PIN)
- Toggle between "Gift Card" and "Reward Certificate" entry types
- Simulated balance: random $50–$500 (see TEST-DATA.md for specific test numbers)
- Multiple cards/certs supported (up to 10 combined)
- Credit applied to final total after tax
- Shows as itemized list + combined line in order summary

**Source:** `src/components/checkout/CheckoutPage.jsx`

### Premiere Event 🏢

WSI's quarterly promotional event ("Premiere") offers up to 40% off regular-priced items.

| Rule | Detail |
|------|--------|
| Discount mechanism | System-applied — no promo code required; discount is auto-applied at checkout |
| Scope | Regular-priced items only — already-reduced (sale, clearance, outlet) items are excluded |
| Stacking | Cannot stack with other merchandise promos during the event period |
| Frequency | Quarterly (4× per year), run independently per brand |

### Standard Promo Exclusions 🏢

Most customer-entered promo codes and percent-off events exclude the following:

| Exclusion | Notes |
|-----------|-------|
| Made-to-order furniture | Custom/configured pieces excluded from merchandise promos |
| White Glove delivery items | Large furniture and items requiring in-home setup |
| Clearance & final sale | Already maximally discounted; promos do not apply |
| Monogrammed / personalized items | Excluded once personalization is applied |
| Gift cards | Gift card purchases are always excluded from promos |
| Electrics (select brands) | WS electrics (stand mixers, espresso machines, etc.) often excluded |
| Free shipping promos | Apply to **standard parcel delivery only** — White Glove, Doorstep, and rush surcharges are never waived by a free-shipping promo |

---

## 16. Key Rewards Loyalty Program 🏢

The loyalty program is straightforward once you understand one thing: the Key Rewards
Visa IS Gold membership. There's no way to have the card and not be Gold.

Both WSI credit cards are issued by **Capital One**:
- **CBCC** (Co-Branded Credit Card) — the Key Rewards Visa. Usable anywhere Visa is accepted.
- **PLCC** (Private Label Credit Card) — the Key Rewards Card. Usable only at WSI brands.

Both earn the same rewards (5% Gold rate) and qualify for CBCC free shipping at WS.
The only difference is where you can use them. Both cards are **always black** (shiny
or matte) — this is consistent across all brands, not brand-colored.

### Tiers

| Tier | Requirement | Rewards Rate | Notes |
|------|-------------|:------------:|-------|
| **Not a member** | — | 0% | Should be encouraged to enroll |
| **Silver** | Phone number enrollment | **2%** back | Auto-enrolled at checkout; no credit card required |
| **Gold** | Key Rewards Visa (CBCC) holder | **5%** back | Must pay with the Key Rewards Visa |

### The One Rule That Matters Most

**Key Rewards Visa = Gold. Always.** You cannot hold this card and be Silver or non-member.
Card approval automatically enrolls you at Gold tier. When the Key Rewards Visa is selected
at checkout, the UI must always show Gold status — regardless of what the `rewardsTier`
setting says. The card is the source of truth, period.

### Enrollment

| Rule | Detail |
|------|--------|
| Silver enrollment | Requires only a **phone number** — auto-opt-in at checkout |
| Gold enrollment | **Automatic upon Key Rewards Visa approval** — the card = Gold membership |
| Online enrollment | **99% of enrollment** happens at checkout via auto-opt-in. One checkbox. That's the whole growth engine. |
| Opt-out | Customers can choose not to enroll or opt out later |

### Rewards Mechanics

| Rule | Detail |
|------|--------|
| Currency | **Dollars** (not points) |
| Increments | Earned in **$10 increments** (accumulate until hitting next $10 threshold) |
| Issuance | Issued as **certificate numbers** entered at checkout (like promo codes) |
| Vesting period | **30 days** between purchase and when rewards become available |
| First-time bonus | Additional **5%** bonus on first purchase after Key Rewards Visa approval (5% regular + 5% bonus = **10% total**). Previously was 20% total, reduced over time. |

### Program Scope

| Rule | Detail |
|------|--------|
| Name | **"Key Rewards"** — same name across all brands |
| Geography | **US only** (not available on Canadian sites) |

### Earning Rate Matrix

| Tier | Payment Method | Earn Rate | Notes |
|------|---------------|:---------:|-------|
| Gold | Key Rewards Visa | **5%** | Full rate — must use the co-branded card |
| Gold | Any other card | **2%** | Drops to Silver rate when not using Key Rewards Visa |
| Silver | Any card | **2%** | Same rate regardless of payment method |
| Non-member | Any card | **0%** | Sees enrollment / new card signup prompts |

### Patina Implementation 🎭

| Behavior | Detail |
|----------|--------|
| Tier randomization | Each demo session randomly selects a persona with a `rewardsTier` (`'gold'`, `'silver'`, or `null`). Distribution: 3 Gold, 3 Silver, 2 non-member. |
| Default payment | Gold personas default to Key Rewards Visa (visa6839); Silver and non-members default to Mastercard (mc4521) |
| Payment section badge | Gold → gold gradient badge with KeyHouse icon; Silver → silver gradient badge with Award icon; Non-member → "Join Key Rewards" CTA box |
| Sidebar promo tile (cart) | **Sign-in gated**: Only signed-in Gold members see their tier badge (Gold+Visa → thank-you, Gold+other → switch nudge). Everyone else (not signed in, Silver, non-member) sees the "Earn 10% back / Apply Today" acquisition promo — we can't know their tier before authentication. |
| Sidebar promo tile (checkout) | Full tier-aware display: Gold+Visa → thank-you with 5% earning; Gold+other → nudge to switch to Visa; Silver → upgrade pitch for Key Rewards Visa; Non-member → 10% new card signup |
| Confirmation page | Shows "You earned $X in Key Rewards" summary for Gold and Silver members |
| Payment modal | Key Rewards Visa card row shows Gold/Silver tier chip when applicable |
| Card data source | Centralized in `src/data/paymentCards.js` — single source of truth for all 3 saved cards |

---

## 17. Credit Cards & Financing 🏢

This is where checkout gets genuinely complex. CBCC free shipping, split payment CBCC
recognition, gift card interaction rules, financing choice trade-offs — these all interact
in ways that nobody had documented before Patina.

### Card Types

| Card | Issuer | Status | Detail |
|------|--------|--------|--------|
| **CBCC** (Co-Branded Credit Card) | Capital One | Active — the future | Key Rewards Visa. Earns 5% back. Can trigger system-applied free shipping. |
| **PLCC** (Private Label Credit Card) | Capital One | **Being phased out** | The old store cards. Being replaced by CBCC wherever possible. |

### Buy Now, Pay Later

| Provider | Status | Coverage |
|----------|--------|----------|
| **Affirm** | Active | All brands; still rolling out for RJ, RJ Canada, and Dormify |
| Afterpay | Not offered | — |
| Klarna | Not offered | — |

### Affirm Integration Flow 🏢

| Rule | Detail |
|------|--------|
| UX pattern | **Modal** — keeps the customer on-site; Affirm content renders in a window overlay |
| Redirect | Customer does **not** leave the site — the Affirm flow happens within an on-site modal |
| Order placement | Order is placed on the WSI side after Affirm approval (Affirm provides a token/authorization) |

### System-Applied Promo Codes 🏢

System-applied promos are invisible to customers — never entered manually, never shown
as a "promo code" in the UI. They follow a naming convention of starting with an
underscore (e.g., `_WSFREESHIP`). Despite being invisible, they ARE tracked in the
data layer for analytics attribution.

In production, the promo rules engine supports rich configuration: SKU inclusions/exclusions,
payment type gates, minimum cart amounts, brand restrictions, category targeting, and
stacking rules. That complexity is outside Patina's scope — we demonstrate the concept
with simplified eligibility.

| Code | Type | Trigger | Scope |
|------|------|---------|-------|
| `_WSFREESHIP` | Free shipping | Key Rewards Visa at WS brand | WS only, parcel shipping only |
| `_B2BPROMO5` | 5% off | B2B Trade Tier 1 sign-in | All items |
| `_B2BPROMO10` | 10% off | B2B Trade Tier 2 sign-in | All items |
| `_B2BPROMO15` | 15% off | B2B Trade Tier 3 sign-in | All items |
| `_B2BPROMO20` | 20% off | B2B Trade Tier 4 sign-in | All items |
| `_ASSOC40` | 40% off | Associate sign-in (`@wsi.com`) | Most items (not electrics) |
| `_ASSOC20E` | 20% off | Associate sign-in | Electrics only |
| `_ASSOC20S` | 20% off | Associate sign-in | Sale items only (cap) |
| `_REGCOMP15` | 15% off | Registry completion activated | Unfulfilled registry items only |

**Source:** `src/data/promoCodes.js` (SYSTEM_APPLIED_PROMOS)

### System-Applied Promos via Card Detection

| Rule | Detail |
|------|--------|
| Detection | Card type identified from PAN range (first 6-8 digits) |
| Common trigger | CBCC/PLCC detected → system-applied free shipping promo (brand-specific) |
| Invisible | Customer does not see a promo code — it is applied automatically |

### CBCC Free Shipping (Williams-Sonoma) 🏢

| Rule | Detail |
|------|--------|
| Eligibility | **Key Rewards Visa (CBCC/PLCC)** at the **Williams-Sonoma brand only** |
| Coverage | Free **standard (parcel/UPS) shipping** on most items |
| Exclusions | Vendor drop-ship items (often ship free already), large/heavy items with additional shipping surcharges |
| White Glove / Doorstep | **Not included** — CBCC free shipping only applies to standard parcel shipping |
| Mechanism | System-applied promo — detected from card type, applied automatically |
| Patina | Detects Key Rewards Visa + WS brand → zeros out parcel shipping, shows promotional banner 🎭 |

### Gift Card + CBCC Interaction 🏢

| Rule | Detail |
|------|--------|
| Free shipping is a cardholder benefit | CBCC free shipping applies when the card is the **selected payment method**, regardless of how much is actually charged to it. Even if a gift card covers the entire order ($0 on the CBCC), the customer keeps free shipping. Same principle applies to split tender — even $0.01 on the CBCC qualifies the order for free shipping. |
| Rewards require card-charged dollars | Rewards are earned only on the **portion of the merchandise total actually charged to the card**. Gift card credit reduces the rewards base. |
| Circular dependency resolved | Without this rule you get a paradox: gift card covers total -> $0 on CBCC -> lose free shipping -> shipping charged -> CBCC covers shipping -> should get free shipping -> loop forever. The fix is elegant: free shipping is tied to having the card *selected*, not to dollars *charged*. |
| Suppressed promo messaging | When a gift card covers the full order, the "Earn X% ($0) back" promo banner is suppressed — it is not a compelling message at $0. The payment section instead shows: "Gift card covers this order — rewards are earned on the portion charged to your card." |

### $750+ Financing Choice 🏢

| Rule | Detail |
|------|--------|
| Eligibility | Key Rewards Visa + merchandise subtotal **≥ $750** |
| Option A | **Earn rewards** (default) — 5% back in Key Rewards |
| Option B | **12-month 0% interest financing** — equal monthly payments, no interest charges |
| Trade-off | Choosing financing forfeits **all rewards** on that order (0% earned) |
| Mutual exclusion | Cannot combine with split payment — financing requires the full order on one card |
| Patina | Two-option choice card below payment section with radio selection 🎭 |

---

## 18. Associate & Trade Ordering 🏢

Two special account types that change how checkout works.

### Associate (Employee) Ordering

| Rule | Detail |
|------|--------|
| Access | Session-based — must log in from **intranet** |
| Standard discount | **40% off** most items |
| Electronics discount | **20% off** anything with a plug (the informal definition — if it plugs in, it's 20% not 40%) |
| Sale items | Capped at **20% off the sale price** |
| Promo mechanism | Loaded as **system-applied promos** when the session loads |
| Stacking | **Cannot stack** with other promos |
| One exception | Free shipping from PLCC/CBCC — and **only at the WS brand** |
| Key Rewards | Associates **do earn** Key Rewards on their purchases |

**🎭 Patina implementation:** Sign in with `jamie@wsi.com`, `casey@wsi.com`, or `marcus@wsi.com`. The promo code field is permanently locked to "Associate Discount". The discount is displayed as its own line item in the checkout Order Summary. Warm Patina-mode copy thanks the associate. Detection uses `@wsi.com` email domain via `getAssociateAccount()` in `src/data/associateAccounts.js`.

### Memphis DC Pickup 🏢

| Rule | Detail |
|------|--------|
| Eligibility | Associates flagged as Memphis-eligible via **LDAP lookup** at sign-in |
| Population | Estimated **3,000–5,000** eligible associates at/near the Memphis DC |
| Access | Via **Associate Order Site (AOS)** on the intranet (on-network or VPN) |
| UI | Checkbox at the top of the Shipping section: **"Pick up at the MEMPHIS Distribution Center"** |
| Address | **4637 Sonoma Cove, Memphis, TN 38118** (hardcoded application config) |
| Shipping cost | **Free** — no shipping charge when Memphis DC pickup is selected |
| Scope | **Order-level** — all eligible items go to the DC or none do |
| Multi-ship | **Disabled** when Memphis DC is selected |
| Restrictions | **Items must be fulfilled from the Memphis DC.** Items that ship from other distribution centers (e.g., Arizona DC) are not eligible even if they are standard parcel. White Glove and Doorstep items are always ineligible (manufacturer-direct). |
| Gift options | **Available** — associates can still add gift wrap/messages |
| Confirmation | Production shows DC address only; Patina adds pickup instructions |

> **⚠️ Known gap (production):** The current eligibility logic only checks delivery type
> (White Glove / Doorstep) as a proxy for fulfillment source. It does not verify which DC
> an item actually ships from. This means an associate can select Memphis DC Pickup for a
> standard-parcel item that is fulfilled from the Arizona DC (or another non-Memphis DC).
> The item appears to be routed to Memphis but never arrives — it effectively gets "lost"
> with no notification to the associate. This is a high-priority gap that needs a per-SKU
> fulfillment source check at the point of eligibility evaluation.

**🎭 Patina implementation (v0.9.99.96):** Sign in as `marcus@wsi.com` (Memphis-eligible associate). Enable the "Memphis DC Pickup" toggle in Control Panel → Checkout Page. Cart must not contain White Glove items. The checkbox appears above the shipping address card, matching production layout. Selecting it locks the address to the DC and hides "Ship to Multiple Addresses."

### Trade Professional Ordering

| Rule | Detail |
|------|--------|
| Discount structure | Tiered based on **rolling 12-month spend** |
| Tiers | 5% → 10% → 15% → 20% (spend thresholds vary by brand, managed in Salesforce) |
| Tax exemption | Trade members must submit a **valid resale certificate** to qualify for tax exemption (state-by-state) |
| Exemption management | Managed through a **Salesforce application**, which also handles the tier discount assignments |
| Promo mechanism | Like associate discounts, trade discounts are loaded as **system-applied promos** |
| Protection plans | Trade/B2B accounts are **not eligible** for Allstate protection plans — see [§7 Protection Plans](#7-protection-plans-allstate) |

**🎭 Furniture Checkout parity (v0.9.99.50):** B2B tier discounts and associate employee discounts now apply in the Patina Furniture Checkout using the same rules as the standard checkout. B2B accounts see a company banner, tier discount line in the order summary, and tax exemption alerts. Associate accounts see an employee banner with their tiered discount. Protection plan eligibility remains suppressed for both account types.

---

## 19. Shipping & Delivery Costs

Shipping is not one thing. It's five different pricing models depending on how
the item gets to the customer. The rate tables are below.

**All shipping rates, surcharges, and delivery windows are consistent across all
WSI brands** (WS, PB, WE, PBK, PBT, MG, RJ, GR, DM). There are no brand-specific
shipping rate overrides.

![Cart with delivery groups showing shipping estimates and order summary totals](../screenshots/cart-delivery-groups.png)

### Standard Parcel (Ship to Home, Perishable, Backorder)

Rate is based on the **order total** of all parcel-type items combined (not per item).

| Order Total | Shipping Rate |
|-------------|---------------|
| $0 - $15 | $6 |
| $15.01 - $25 | $9 |
| $25.01 - $45 | $11 |
| $45.01 - $65 | $15 |
| $65.01 - $90 | $18 |
| $90.01 - $125 | $20 |
| $125.01 - $200 | $25 |
| $200.01 - $300 | $30 |
| $300.01+ | 10% of merchandise total |

**Source:** `src/data/shippingRates.js` `STANDARD_PARCEL_TIERS`

### Next-Day Shipping 🏢

| Rule | Detail |
|------|--------|
| Upcharge | **$27.50** on top of standard shipping |
| Cutoff | Order must be placed before **4:00 PM Pacific** Mon–Fri |
| Weekend orders | Orders placed Friday after 6pm through Sunday arrive **Tuesday** |
| Eligible items | Standard parcel only — **not** White Glove, Doorstep, perishable foods, personalized/monogrammed items, or items shipped directly from manufacturer |
| Geographic limit | Contiguous 48 states only — not available for AK, HI, or US Territories |

### Shipping Speed Tiers Patina 🎭

Patina implements three shipping speed tiers for standard parcel items, selected
via the "Shipping Speed" card on the checkout page. Each tier multiplies the base parcel
rate and adjusts the delivery window.

| Tier | ID | Delivery Window | Rate Multiplier |
|------|----|----------------|-----------------|
| Standard Shipping | `standard` | 3–5 business days | 1.0× (base rate) |
| Expedited Shipping | `expedited` | 3–5 business days | 1.75× (75% surcharge) |
| Express Shipping | `express` | 1–2 business days | 3.0× base rate |

**Note:** Real-world WSI offers only two tiers: Standard (3–5 days) and Next-Day ($27.50
flat surcharge). Patina adds an intermediate "Expedited" tier with a multiplier for demo
flexibility. White Glove, Doorstep, personalized/monogrammed items, and other non-parcel
delivery types do not support speed upgrades.

**Source:** `src/data/shippingRates.js` `SHIPPING_SPEEDS`

### White Glove Delivery (Unlimited Flat Rate)

One flat fee covers ALL White Glove items in the order. Rate varies by distance zone
and order total threshold.

> ⚠️ **Mixed-cart rule:** Non-White-Glove items (standard parcel) in the same order are **not** covered by the White Glove flat rate. They incur their own separate standard parcel shipping charges on top. Customers pay both fees. This is company policy.

| Zone | Distance | Up to $999 | $1,000+ |
|------|----------|-----------|---------|
| Local | 0-50 mi | $179 | $279 |
| Metro | 51-99 mi | $199 | $299 |
| Regional | 100-199 mi | $229 | $379 |
| National | 200+ mi | $309 | $429 |

**Source:** `src/data/shippingRates.js` `WHITE_GLOVE_RATES`

### Doorstep Delivery (Reduced Flat Rate)

One flat fee covers ALL doorstep items. Three order-total tiers per zone.

| Zone | Distance | Up to $499 | $500-$999 | $1,000+ |
|------|----------|-----------|-----------|---------|
| Local | 0-50 mi | $59 | $79 | $179 |
| Metro | 51-99 mi | $69 | $99 | $199 |
| Regional | 100-199 mi | $99 | $129 | $279 |
| National | 200+ mi | $159 | $209 | $309 |

**Source:** `src/data/shippingRates.js` `DOORSTEP_RATES`

### Heavy/Bulky Item Surcharge 🏢

| Rule | Detail |
|------|--------|
| Applies to | Heavy or bulky items shipped via standard carriers (NOT White Glove) |
| Amount | **Variable per product** — set individually based on item weight/size |
| White Glove items | No additional surcharge — White Glove flat rate already accounts for size/weight |

### Free Delivery Types

BOPIS, Digital (eGift), and Free Swatches incur $0 shipping.

**Note:** Ship to Store is **not** free — standard parcel shipping fees apply.
The store notifies you by email/text when items are ready for pickup.
All orders should be picked up within **7 days** of arrival.

**Source:** `src/data/shippingRates.js` `FREE_DELIVERY_TYPES`

### Gift Card Shipping 🏢

Physical gift cards have different rates and cutoffs from other products:

| Rule | Detail |
|------|--------|
| Standard shipping | **Free** via USPS (5–7 business days) |
| Next-Day | **$12** (not the standard $27.50 surcharge) |
| Next-Day cutoff | **9:00 AM PT** Mon–Fri (earlier than the standard 4pm cutoff) |
| Weekend orders | Next-day orders placed after 9am PT Friday through Sunday arrive **Tuesday** |

**Source:** `src/data/shippingRates.js` `GIFT_CARD_SHIPPING`

### Personalized Item Shipping 🏢

| Rule | Detail |
|------|--------|
| Standard timing | Add **2 business days** to standard shipping window |
| Next-Day eligibility | **Not eligible** — personalized/monogrammed items cannot use next-day shipping |

**Source:** `src/utils/eligibility.js` `getNextDayEligibility()`

### Free Shipping Rules 🏢

| Rule | Detail |
|------|--------|
| No automatic threshold | There is NO "free shipping over $X." This surprises people. Free shipping at WSI is **always** promo-driven — a code, a system-applied promo, or a CBCC card benefit. Never automatic. |
| Promo-based | Customers must enter a promo code (e.g., `SHIP4FREE`) or have a system-applied promo |
| System-applied | Co-branded credit card (CBCC) holders can receive automatic free shipping at specific brands (e.g., WS associates) |

### ZIP Code to Zone Mapping

3-digit ZIP prefix maps to a delivery zone. CA-focused for demo (warehouse assumed in
SF Bay Area). Unknown prefixes default to `national`.

**Source:** `src/data/shippingRates.js` `getZoneForZip()`

### Alaska, Hawaii & US Territories Surcharge 🏢

| Destination | Surcharge | Delivery Window | Next-Day |
|-------------|-----------|-----------------|----------|
| Alaska | **$20** added to standard rate | 5 business days | Not available |
| Hawaii | **$20** added to standard rate | 5 business days | Not available |
| US Territories | **$20** added to standard rate | 10–15 business days | Not available |
| APO/FPO | **$10** additional charge | 4–6 weeks | Not available |

Items are delivered via USPS for AK/HI/Territories. Some heavy or oversized items cannot
be shipped outside the contiguous 48 states.

Displayed as a separate line item in the order summary ("Alaska Surcharge" or "Hawaii
Surcharge") between Shipping & Processing and Tax. Shown on both checkout and confirmation.

**Source:** `CheckoutPage.jsx` `isLongDistance`, `ConfirmationPage.jsx` `longDistanceSurcharge`, `shippingRates.js` `LONG_DISTANCE_SURCHARGE`

### Multi-Address Shipping Cost 🏢

| Rule | Detail |
|------|--------|
| Calculation | **Per destination** — shipping is calculated independently for each destination address |
| Implication | Each address gets its own shipping charge based on the items going to that address |

---

## 20. Delivery Types & Routing

![Annotated delivery types showing labeled delivery groups in the cart](../screenshots/annotated/annotated-delivery-types.png)

*Delivery groups organize cart items by fulfillment method, displayed in the fixed order defined below.*

### Delivery Group Display Order

Groups always appear in this fixed order, regardless of item insertion order. Empty
groups are silently skipped.

| # | Group | Typical Window | Surcharge |
|---|-------|----------------|-----------|
| 1 | BOPIS (Pick Up In Store) | Ready Today | Free |
| 2 | Ship to Store | 5-10 days | Parcel rate |
| 3 | Ship to Home (Standard) | 3-5 days | Parcel rate |
| 4 | Perishable (CYODD) | 1-2 weeks (customer picks) | Parcel rate |
| 5 | Doorstep (Large Parcel) | 7-14 days | See table above |
| 6 | White Glove (In-Home Assembly) | 7 days – 10 weeks | See table above |
| 7 | Digital (eGift Cards) | Instant | Free |
| 8 | Free Swatches | 3-5 days | Free |
| 9 | Backorder | 30-60 days | Parcel rate |

**Source:** `src/data/deliveryTypes.js`

### Item-to-Delivery-Group Routing (Priority)

1. Special item types: `giftCard` -> Digital, `perishableFood` -> Perishable, `freeSwatch` -> Free Swatches
2. Explicit attributes on item: `bopis`, `shipToStore`, `whiteGlove`, `doorstep`
3. Scenario legacy fields: backorder status, "White Glove Delivery" string
4. Item type defaults from `itemTypes.js`
5. Fallback: Ship to Home

**Source:** `src/components/cart-page/CartPage.jsx` delivery assignment logic

### Order-Level WG / Doorstep Selection (Furniture Checkout)

See §5 "Order-Level Delivery Selection" for the full rule set — no mixing WG and Doorstep
in a single order, the all-or-nothing eligibility gate, and the per-item `isDoorstepEligible()`
heuristic with probability tables.

### Delivery Date Calculation 🏢

| Component | Detail |
|-----------|--------|
| Inputs | DC location + carrier transit time + last-mile delivery time |
| Path 1: Direct/carrier | Standard UPS/FedEx — calculated from DC to destination ZIP |
| Path 2: In-home scheduled | White Glove — carrier contacts customer post-purchase to schedule |
| Path 3: Vendor drop-ship | Vendor ships directly (usually UPS), may have required delivery arrangements |
| Patina approach | Dates are approximated with fixed ranges per delivery type 🎭 |

### White Glove Delivery Timing 🏢

Delivery timing depends on product type and proximity to metropolitan areas:

| Product Type | Metro Areas* | Outside Metro |
|-------------|-------------|---------------|
| Non-upholstered furniture | 7–10 business days | 2–4 weeks |
| Quick-ship upholstered | 2–4 weeks | 2–4 weeks |
| Special-order upholstery | 8–10 weeks (or as indicated on product page) | 8–10 weeks |

*Metropolitan areas: San Francisco, Los Angeles, Las Vegas, Denver, Phoenix, New York City,
Baltimore, Boston, Dallas, Atlanta, Chicago, Detroit, Columbus, Cromwell CT,
Raleigh/Charlotte NC, Tampa/Ft. Myers/Orlando, Miami/Ft. Lauderdale.

Backordered items ship once back in stock at no extra charge.

**Exclusions:** Chicken coops, stoves, and select outdoor grills are not eligible for
White Glove Delivery.

### White Glove Scheduling 🏢

| Rule | Detail |
|------|--------|
| When scheduled | **Post-purchase** — not at checkout |
| Trigger | Item reaches the **last-mile hub** → carrier calls customer to schedule a delivery window |
| How | WSI's in-house / in-network delivery service contacts customer via phone or email |
| Appointment days | **Tuesday–Saturday** in most major metropolitan areas; Monday available in some areas |
| Appointment window | Typically a **4-hour window** |
| Service limits | Outlying areas may have restricted service based on geographic location |
| Checkout display | Shows estimated delivery window only — no date picker for White Glove |

### Delivery Consolidation (2-Week Rule)

Ship to Home items and White Glove items are each consolidated independently. Within each
group, items whose delivery start dates fall within **14 days** of each other are merged into
a single consolidated delivery showing the **widest window** (earliest start, latest end).

**Example:**
- Item A (Ship to Home): Mar. 10 - Mar. 15
- Item B (Ship to Home): Mar. 12 - Mar. 18
- Item C (Ship to Home): Apr. 5 - Apr. 10

> Items A + B consolidate to "Mar. 10 - Mar. 18" (starts within 14 days)
> Item C stays separate (start is 24 days from Item A's start)

**Applies to:** `shipToHome`, `whiteGlove` groups only. Other delivery types (BOPIS, digital,
doorstep, backorder, etc.) are unaffected.

**Source:** `consolidateDeliveryWindows()` in CartPage.jsx, CheckoutPage.jsx, ConfirmationPage.jsx

### Furniture Checkout Routing 🎭

| Rule | Detail |
|------|--------|
| Trigger | When a cart contains **only furniture items** (loaded via the "Furniture Only" preset, `activePresetId === 'furnitureOnly'`), clicking "Proceed to Checkout" redirects to `/patina/furniture/` — the standalone furniture checkout sandbox |
| State isolation | The furniture checkout has its own App root (`FurnitureApp.jsx`), its own state management, and a confidence-first UX designed for high-value purchases. This is an intentional isolation boundary — no shared state with the main checkout |
| Why separate | High-value furniture purchases have fundamentally different UX needs: White Glove scheduling confidence, protection plan prominence, delivery detail cards, and a calmer, less dense layout. Mixing these with standard parcel checkout would dilute both experiences |

**Source:** `src/App.jsx` (routing logic), `src/furniture/FurnitureApp.jsx` (standalone root)

### Holiday Shipping Deadlines 🏢

| Rule | Detail |
|------|--------|
| Who sets them | Supply chain team — dates can change rapidly, even within a single day |
| Christmas auto-upgrade | As the delivery cutoff approaches for Christmas **only**, WSI automatically upgrades the shipping service level behind the scenes to meet promised delivery dates |
| Other holidays | No auto-upgrade — if the standard shipping window misses the holiday, it misses |
| Patina | Shows urgency copy ("Order by [date]") with approximate deadlines 🎭 |

---

## 21. BOPIS (Buy Online, Pickup In Store)

| Rule | Detail |
|------|--------|
| Eligible items | Smaller furniture, decor, tabletop, lighting, personalized items, kitchen |
| Not eligible | Large furniture (sofas, dining tables, bed frames), perishable foods |
| Brand requirement | `brand.features.bopis` must be `true` |
| Store list | SF Bay Area WSI brand stores 🎭 |

### Ready Time SLA 🏢

| Condition | SLA | Typical Actual |
|-----------|-----|---------------|
| Non-holiday | Up to **2 hours** | ~30 minutes |
| Holiday season | Up to **3 hours** | ~30 minutes |

### Pickup Window 🏢

| Rule | Detail |
|------|--------|
| Time limit | Customer has **72 hours** after "ready for pickup" notification |
| After expiry | Order is cancelled, items return to shelf |

### Inventory 🏢

| Rule | Detail |
|------|--------|
| Reservation | Inventory reserved **immediately** on order placement |
| Accuracy | Generally reliable; race conditions possible during peak traffic |
| Out-of-stock on arrival | Rare but can happen during very busy times — store will try to appease |

### Other Store Operations 🏢

| Feature | Status |
|---------|--------|
| Curbside pickup | **Retired** — was offered, no longer available |
| Ship-from-store | Exists as behind-the-scenes supply chain optimization — **invisible to customer**, automatic, rare |
| Store-to-store transfer | Possible but rare, **not same-day** |

**Source:** `src/data/itemTypes.js` (`bopisEligible` field), `src/data/stores.js`, `src/data/scenarios.js`

---

## 22. CYODD (Choose Your Own Delivery Date)

| Rule | Detail |
|------|--------|
| Available for | Perishable food items (Williams Sonoma only) |
| Date range | 2-14 days from order date |
| Route filtering | Filtered by ZIP code (expedited/standard routes) |
| Display | Inline calendar picker in the perishable delivery group |

**Source:** `src/data/deliveryTypes.js`, `src/data/itemTypes.js`

---

## 23. Rush Shipping (Next-Day)

### Real-World Rule 🏢

| Rule | Detail |
|------|--------|
| Surcharge | **$27.50** on top of standard shipping (see §19) |
| Cutoff | Order must be placed before **4:00 PM Pacific** Mon–Fri |
| Weekend orders | Orders placed Friday after 6pm through Sunday arrive **Tuesday** |
| Eligible items | Standard parcel only — White Glove, Doorstep, perishable foods, personalized/monogrammed items, oversize items, and manufacturer-shipped items are all excluded |
| Geographic limit | Contiguous 48 states only |

### Patina Implementation 🎭

| Rule | Detail | Source |
|------|--------|--------|
| Surcharge | **$27.50** flat fee applies to next-day (matches real WS); Patina also uses multiplier-based speed tiers for expedited | `src/data/shippingRates.js` `NEXT_DAY_SURCHARGE`, `SHIPPING_SPEEDS` |
| UI location | "Shipping Speed" card on the checkout page between the address and payment sections | `CheckoutPage.jsx` |
| Selection | Radio buttons: Standard (3–5 days, 1×), Expedited (3–5 days, 1.75×), Express (1–2 days, 3×) | `CheckoutPage.jsx` |
| Eligibility scope | **Order-level, all-or-nothing** — if any single item is ineligible, rush is disabled for the entire order | `src/utils/eligibility.js` `getNextDayEligibility()` |
| Ineligible types | White Glove, Doorstep, perishable, digital, free swatch, BOPIS, Ship to Store, backorder, **personalized/monogrammed** | `src/utils/eligibility.js` `RUSH_INELIGIBLE_TYPES` + personalization check |
| Blocker callouts | When ineligible, the rush radio is grayed out and up to 3 item-level callouts explain which items block it | `CheckoutPage.jsx` |
| Order summary | Shows a breakout note below the shipping line when rush is active | `CheckoutPage.jsx` |
| Auto-reset | If cart changes make next-day ineligible, the selection silently resets to standard | `CheckoutPage.jsx` |
| Confirmation page | Displays rush label and surcharge in shipping totals | `ConfirmationPage.jsx` |
| Copy tone | Tone-aware: Patina mode shows warm copy, Today shows functional copy | `CheckoutPage.jsx` |
| Cutoff display | When rush is selected, a **4:00 PM PT cutoff** note appears conditionally in the UI — only shown when rush is active and eligible | `CheckoutPage.jsx` |
| State | `shippingSpeed` in App.jsx, passed to CheckoutPage as props, snapshotted in orderData | `App.jsx` |

### Shipping Speed Section Visibility 🎭

| Rule | Detail |
|------|--------|
| Conditional display | The "Shipping Speed" section on checkout is **only shown when rush shipping is eligible**. If all items in the cart block rush (White Glove, Doorstep, perishable, digital, freeSwatch, BOPIS, shipToStore, backorder), the section is hidden entirely — there is no point showing a single option with no choice to make. |
| Rationale | A radio group with one disabled option is visual noise. Hiding the section reduces cognitive load and keeps checkout clean. |
| Surcharge | **$27.50** flat surcharge on top of standard shipping |

**Source:** `src/components/checkout/CheckoutPage.jsx`

### Cross-Suborder Limitation 🏢

Rush shipping applies at the order level, not per sub-order. In real WSI checkout, orders
with mixed delivery types (e.g., parcel + White Glove) are split into sub-orders at
fulfillment. Because rush eligibility requires all items to be standard-parcel-eligible,
orders that would produce non-parcel sub-orders are simply ineligible for rush.

### Patina Furniture Checkout Behavior 🎭 (Simulation Assumption)

In the Patina Furniture Checkout, when the cart contains any White Glove delivery items,
the Shipping Speed section is **hidden entirely** — no Standard/Rush radio cards, no
disabled options, no per-item blocker callouts. Instead, a brief contextual note appears:

> "Your order includes White Glove delivery items, which ship on their own scheduled
> timeline. Next-Day Rush is not available for these orders."
>
> "Need non-furniture items sooner? They can be ordered separately with Next-Day
> Rush shipping."

**Why this approach:** Production WSI checkout shows a long yellow warning on every
ineligible item telling the customer to "purchase this item separately or contact
Customer Care." This is poor UX — it surfaces a system limitation as the customer's
problem. Patina communicates the same constraint honestly but warmly, in one place,
without making the customer feel like they did something wrong.

**Simulation note:** This is a deliberate simplification. In production, the rush
eligibility check, sub-order splitting, and per-item warnings are all handled
server-side. Patina simulates the business outcome (rush unavailable for mixed
WG orders) without replicating the verbose per-item messaging.

If the cart contains NO White Glove items (e.g., all parcel), the full Standard/Rush
radio choice is shown as normal.

---

## 24. Fulfillment & Distribution 🏢

### Distribution Centers

| Rule | Detail |
|------|--------|
| Shared infrastructure | Several large shared warehouses across brands |
| Coverage varies | Larger brands (WS, PB, WE) have **broader DC coverage**; smaller brands (MG, RJ, GR) may have fewer fulfillment points |
| Delivery impact | DC coverage **slightly influences** delivery availability and speed |
| Expanding | Network is growing to encompass more area |

### Three Fulfillment Paths

| Path | Carrier | Scheduling |
|------|---------|------------|
| **Direct / standard carrier** | UPS, FedEx | Automatic — ships from DC |
| **In-home delivery** | WSI in-house / in-network service | Post-purchase — carrier contacts customer to schedule |
| **Vendor drop-ship** | Vendor ships directly (usually UPS) | May have required delivery arrangements |

### Billing & Authorization 🏢

| Rule | Detail |
|------|--------|
| Charge timing | Customers are charged **when the order ships** — not when placed |
| Authorization hold | An auth hold is placed on the payment method at order placement |
| Auth renewal | For long-lead items (made-to-order furniture, extended backorders), the auth hold is **renewed periodically** since holds expire (typically 7–30 days depending on card network) |
| Multiple sub-orders | Each sub-order may ship (and charge) at different times |

### Made-to-Order vs Backorder 🏢

| Attribute | Made-to-Order (MTO) | Backorder |
|-----------|---------------------|-----------|
| Definition | Custom-built per customer (e.g., custom upholstery) | Existing product awaiting replenishment |
| PO status | Production order created for the customer | Purchase order exists for standard replenishment |
| Timeline | Weeks to months depending on complexity | ~45 days typical; offshore furniture 12+ weeks |
| Compounding | An MTO item can itself go on **backorder** (e.g., the requested fabric is backordered, delaying manufacturing) |
| Returns | **Non-returnable** (custom production) | Standard return policy applies |

### Delivery Date Promises 🏢

| Rule | Detail |
|------|--------|
| Confidence | ~**95%** accuracy — "estimated" delivery dates, not firm commitments |
| Exceptions | Weather, natural disasters, supply chain disruptions |
| Customer expectation | No specific dates are promised — language uses "estimated" |
| Missed promises | Handled by customer service on a case-by-case basis |

### White Glove Scheduling Details 🏢

| Rule | Detail |
|------|--------|
| First contact | WSI's delivery service initiates contact via **phone or email** |
| Scheduling | Customer **calls back** to schedule a delivery window |
| Self-service | No self-service scheduling portal currently available |
| Lead time | Typically only a **few days** after the item arrives at the local delivery hub, depending on route scheduling |

### Ship-from-Store

| Rule | Detail |
|------|--------|
| Exists | Yes — stores can fulfill and ship orders |
| Visibility | **Invisible to customer** — purely a supply chain optimization |
| Frequency | Rare — happens automatically based on sourcing rules |
| Customer choice | Customers **cannot** select ship-from-store |

### International 🏢

| Rule | Detail |
|------|--------|
| Primary markets | **US and Canada** — full e-commerce operations |
| Secondary markets | **UK, Australia, Mexico** — smaller, separate e-commerce operations |
| Third-party international | **Ended** — WSI previously used a third-party service for international shipping but discontinued it |
| Implementation | Separate e-commerce sites per country per brand |
| Cross-border | No cross-border checkout — each country site is independent |

---

## 25. Accounts & Authentication 🏢

Four account types, each with different checkout behavior. For test personas with
sign-in emails and backstories, see [PERSONAS.md](../ux/PERSONAS.md).

### Account Types

| Type | Detail |
|------|--------|
| Guest | No account required — can complete full checkout |
| Unverified account | Account created but email not yet confirmed |
| Verified account | Email confirmed via link — required to save credit cards |

### Saved Addresses

| Rule | Detail |
|------|--------|
| Limit | **No limit.** Some B2B users have hundreds. The CEO has hundreds. This is a real scaling problem. |
| Cross-brand | Addresses are shared **across brands** within the same market |
| Cross-market | Addresses are **NOT shared** across markets — no Canada addresses in US address book and vice versa |
| Performance problem | Large address books cause **performance degradation** — an active problem being addressed |
| Navigation problem | Hard to find an address in the middle of a large address book |
| Solution direction | **Search** + **smart sorting** (most recently shipped-to addresses front-loaded and potentially separated) |
| Patina | 100 pre-populated addresses for selection 🎭 |

### Saved Payment Methods

| Rule | Detail |
|------|--------|
| Requirement | Must be **signed in** with a **verified account** (email confirmed) to save cards |
| Limit | **No limit** on number of saved cards |
| Default | Only **one** card can be default at a time |
| Cross-brand | Cards can be shared across brands, but **imperfectly** — setting a default on one brand may not reflect on another |
| Expired cards | **Hidden** from available payment options at checkout (not deleted) |
| Expired card visibility | If the customer visits their profile → saved payment methods, a message indicates the card is expired — but this is not very discoverable |
| Card vault | Uses a sophisticated **tokenization system** — the real card number is never stored |
| Update constraint | Tokenization **prevents updating** an existing card's expiry — the card must be removed and re-added. This isn't a design choice; it's a hard technical constraint of the token vault. |

---

## 26. Checkout & Payment

The most complex page on the site. Everything converges here: identity, inventory,
pricing, shipping, payment, and loyalty — all interacting at once.

### Session Timeout 🏢

| Rule | Detail |
|------|--------|
| Timeout | Approximately **2 hours** (unconfirmed — needs verification) |
| Behavior | Session expires and customer is kicked back, requiring re-authentication |

### Inventory Cache & Reservation 🏢

| Rule | Detail |
|------|--------|
| Cart inventory | Based on an **inventory cache** that updates regularly, and also updates on triggers like faster-than-usual selling velocity or when a purchase causes an item to go NLA |
| Reservation timing | Inventory is actually **reserved in Checkout** once the system has a real shipping address — not at cart add or page load |
| Reservation concern | Many customers reserve inventory in checkout but never buy. They're blocking stock for other buyers — phantom holds are a real problem. |
| Under discussion | Two alternatives: **(1)** don't reserve at all (if delivery estimates are accurate enough without reservation) or **(2)** move reservation to Place Order. Both reduce phantom holds but make delivery dates an estimate rather than a guarantee. Neither option is great. |

### Inventory Reservation Timer (UI) 🏢

| Rule | Detail |
|------|--------|
| Visible timer | A countdown timer appears **above the Order Summary** showing how long the reservation lasts |
| Holiday/sale emphasis | Timer is more prevalent and prominent during **holiday events or sales** when inventory moves fast |
| Expiration | When the timer expires, items may become unavailable — triggers NLA/XBO resolution flow |
| Patina status | Not yet implemented — planned as a Control Panel toggle, more prominent during Holiday Mode 🎭 |

### Order Value Limits 🏢

| Rule | Detail |
|------|--------|
| Minimum | **None** — $0 orders are valid (e.g., Free Swatch Ordering) |
| Maximum | **$99,999.99** — inclusive of tax and shipping |
| Over-limit at checkout | Customer gets an error and is sent back to the cart page |
| Over-limit at cart | If cart already exceeds the limit when customer initiates checkout, error is shown on the cart page |
| UX consideration | Currently reactive (error on checkout attempt) — arguably should be proactive notification when the cart exceeds the limit |

### Address
- Shipping address required for all items EXCEPT digital (eGift) and BOPIS (pickup)
- **Name field:** WSI uses a single **Full Name** field (system constraint — the backend stores one combined name string) 🏢. Patina defaults to Full Name; a **Split Name** toggle in the control panel switches to separate First/Last fields for comparison 🎭
- Address book: 100 pre-populated addresses for selection 🎭 (real system has no limit — see §25)
- Addresses shared cross-brand within same market, NOT cross-market 🏢
- Multi-ship: per-item address assignment (different address per item).
  The "Ship to Multiple Addresses" link is only visible on the checkout page when
  **Holiday Mode** is on. When Holiday Mode is off, the link lives inside the Change
  Address modal footer — always accessible but not cluttering the default view.
- **A/B Address Book test** (Today only): when the `abAddressBook` setting is ON and the user is signed in, the inline address carousel is replaced by a single default-address card with "Change >" and "Select Existing Address >" links that open the AddressBookModal. An "Other Shipping Options" section provides access to multi-ship. This variant is being evaluated as a simpler address selection experience for signed-in customers 🎭

### Address Validation (AVS) 🏢

| Rule | Detail |
|------|--------|
| Validation engine | **Trillium** — third-party AVS provider |
| Autocomplete | **Bing Maps** — type-ahead address suggestions as the customer types |
| Validation timing | AVS runs **after address is submitted** (not real-time during typing) — Bing Maps autocomplete and Trillium validation are separate systems |
| Behavior | If a correction is available, suggest the corrected address |
| Override | Customer can **always override** and use their entered address |
| Pain point | Incorrect addresses cause **tax jurisdiction errors** — wrong address = wrong tax rate |

### Payment Methods

#### Saved Cards 🏢

| Rule | Detail |
|------|--------|
| Limit | **No limit** on number of saved cards |
| Default | Only **one** card can be set as default at a time |

### Split Tender (Two Credit Cards) 🏢

| Rule | Detail |
|------|--------|
| Maximum | **2 credit cards** per order |
| Default | Full amount on Card 1 |
| Card 2 amount | Customer enters a dollar amount for Card 2 — Card 1 auto-adjusts (remainder) |
| Validation | Card 1 + Card 2 must **equal the order total** — error shown immediately if amounts don't match |
| Same card | **Cannot use the same card twice** |
| Second card source | Can pick from saved cards (excluding Card 1) **or** enter a new card |
| Guest checkout | Both cards entered manually (no saved cards) |
| Mutual exclusion | Cannot combine with $750+ financing choice |
| Auth ordering | **PLCC/CBCC card authorized last.** Auth holds are placed on both cards — if CBCC is auth'd first and the second card fails, the hold on the CBCC can't be re-used for the same transaction. Authorizing the non-CBCC card first ensures the CBCC hold only happens once the other card is confirmed |
| Two CBCC cards | If both cards are PLCC/CBCC, **authorize the lower amount first** (same hold-protection logic — minimize the locked amount if the second auth fails) |
| CBCC free shipping | If **any amount** is charged to a Key Rewards CBCC/PLCC — even $0.01 — the order qualifies for **free shipping** (WS). The benefit is triggered by the card's presence on the order, not by the amount charged to it |
| CBCC Gold status | If **either** card in a split tender is a Key Rewards CBCC/PLCC, the customer is treated as a **Gold member** for the entire order — 5% earn rate, Gold promo banner, free shipping (WS). The CBCC benefit applies to the whole order, not just the portion charged to that card |
| UX tool | Split payment UI with live validation, PaymentMethodModal in secondary mode 🎭 |

#### Demo Payment Methods 🎭

- Visa ending in 6839 (exp 08/2027)
- Mastercard ending in 4521 (exp 12/2026)
- American Express ending in 1005 (exp 03/2028)
- Display: last 4 digits + expiration (cosmetic, no real processing)

### Credit Card Authorization Timing 🏢

| Rule | Detail |
|------|--------|
| Authorization | **At order placement** — an auth hold is placed on the card when the order is submitted |
| Capture | **At shipment** — the actual charge is captured when the item ships |
| Multi-shipment | Each shipment captures its portion of the total when it ships |
| Split payment order | Non-CBCC/PLCC card is authorized **before** the CBCC/PLCC card — prevents unusable auth holds if the second authorization fails (see Split Tender rules above) |

### Express Checkout Flows 🏢

| Method | Flow | Detail |
|--------|------|--------|
| **Apple Pay** | Cart → Apple Pay Sheet → **Order Confirmation** | Skips checkout entirely — fastest possible path |
| **PayPal** | Cart → PayPal → **Checkout Page** (pre-filled) → Place Order | Pre-fills shipping, billing, and payment; customer reviews on checkout page |

### Checkout Flows 🏢

| Flow | Audience | Structure |
|------|----------|-----------|
| **Express Checkout** | Signed-in customers with saved profile data | Single page: Shipping Address → Payment Details → Delivery Info → Contact/SMS → Place Order |
| **Legacy multi-step** | All customers (including guest) | Multi-page: Shipping Address → Delivery & Gift Options → Billing Address (if different) → Payment / Contact / Place Order |

Patina implements **Express Checkout only** — assumes the customer is signed in with saved data.

### Guest Checkout Flow 🏢

**Step-by-step guest experience (legacy multi-step flow):**

| Step | What Happens |
|------|-------------|
| **1. Cart** | Guest sees sign-in prompts (sign-in banner, etc.) |
| **2. Checkout Sign-in Interstitial** | Standalone page after clicking "Checkout" — guest chooses to continue as guest, sign in, or reset password. (Being evaluated for replacement with a flyout/modal.) |
| **3. Shipping** | Guest enters their shipping address manually (no saved addresses) |
| **4. Inventory Check** | System performs **initial inventory reservation** against the shipping address. Customer is notified of any NLA/XBO changes. Delivery dates are calculated. |
| **5. DGO (Delivery & Gift Options)** | Guest selects delivery preferences: gift wrap, next-day shipping, etc. Delivery dates are displayed. |
| **6. Payment** | If shipping ≠ billing, guest enters a billing address. Then enters a credit card or selects a third-party option (PayPal, Apple Pay, Affirm). |
| **7. Loyalty Auto-Enrollment** | Guest is **auto-opted-in** to Key Rewards using their billing phone number (Silver tier, 2% back) |
| **8. Email** | Guest enters email address — currently the last field before Place Order. (A/B test in progress for email-first flow — see Email Capture below.) |
| **9. Place Order** | Order is submitted |
| **10. Order Confirmation** | Guest can **create an account** from this page. If they do, shipping and billing addresses are saved to the new profile. **Payment method is NOT saved** — saving a credit card requires account email verification first (a link sent on account creation). |

| Rule | Detail |
|------|--------|
| Order linking | The just-placed order is linked to the guest's email address. If an account is created, the order is associated with the new profile. |
| Order tracking | Guest orders can be tracked via email — no account required |
| Card saving prerequisite | To save a credit card to a profile, the customer must **verify their account** by clicking a confirmation link emailed on account creation. This can be re-triggered from My Account if missed. |
| Patina status | Guest checkout multi-step flow not yet built — Patina uses Express Checkout (assumes signed-in). Account creation from confirmation page is planned but not yet implemented. 🎭 |

### Email Capture 🏢

| Rule | Detail |
|------|--------|
| Current placement | Email is the **last field** before Place Order (for non-signed-in customers) |
| Signed-in customers | Email is pre-populated from profile |
| A/B test in progress | Testing an **email-first** flow: email as Step 1 → lookup → if recognized, encourage sign-in (with password reset option) or continue as guest; if unknown, treat as guest |
| Abandoned cart | Email captured early enables abandoned cart recovery emails |
| Patina status | Email capture step not yet built — Patina uses Express Checkout which assumes signed-in 🎭 |

### Promo Code Entry 🏢

| Rule | Detail |
|------|--------|
| Current location | **Checkout page only** — not on cart page |
| Future | Plans to allow promo entry on the **cart page** as well |
| Limit | Customer can only **enter one promo code** per order |
| System-applied | Additional promos can be system-applied on top (e.g., CBCC free shipping) — these don't use the customer's promo slot |
| Conflict handling | Invalid, expired, or conflicting promos display appropriate error messaging |

### Promo Code Placement by Mode 🎭

| Mode | Cart Page | Checkout Page | Notes |
|------|-----------|---------------|-------|
| Today | Center column (inline with items) | Center column | Matches production PB — promo field lives with the content, not the sidebar |
| Patina | Order Summary sidebar | Order Summary sidebar | Promo is part of the cost breakdown — feels natural next to subtotal/shipping |

**Cross-page consistency rule:** Wherever the promo field lives on the cart page, it must live in the same location on checkout. If promo moves into Order Summary on cart, it must also be in Order Summary on checkout — and vice versa. A promo field that jumps between center and sidebar across pages breaks the user's spatial memory and forces them to re-find it.

### Legal
- Terms & Conditions and Privacy Policy accessible via read-only modals
- Links available in cart and checkout
- **Legal text above Place Order**: The "By placing an order, you are agreeing to our Privacy Policy and Terms of Use" text must always appear directly above any PLACE YOUR ORDER button. On desktop (wider layouts), the text should be center-aligned with the button and must not wrap to a second line.

### SMS Settings
- Order notification opt-in/out toggles (cosmetic)
- Phone number masked (last 4 digits)

**Source:** `src/components/checkout/CheckoutPage.jsx`, `src/components/checkout/` modals

---

## 27. Orders & Sub-Orders 🏢

One order, potentially many sub-orders. This is where things get interesting.

### Order Structure

| Concept | Detail |
|---------|--------|
| Order | A single checkout transaction with one order number |
| Sub-order | A unique combination of **delivery address + delivery method** within an order |
| Example | Vase shipped to Mom's address + sofa White Glove to own address = 2 sub-orders under 1 order |
| Multi-ship limit | Bounded by the **99-line limit** (e.g., 1 item to 99 addresses = 99 sub-orders) |

### Order Communication

| Rule | Detail |
|------|--------|
| Confirmation | **One email** per order (not per sub-order) |
| Updates | Sub-order status changes are communicated as updates to the whole order |
| Tracking | Each sub-order may have its own tracking number as it ships separately |

### Post-Placement Modification

| Rule | Detail |
|------|--------|
| Customer self-service | **None.** Once Place Order fires, the order is placed. No cancel, no edit, no undo. |
| Customer service | Customers must **call Customer Care** for any post-placement changes. |
| CS modification rules | What CS can and can't modify is downstream — not well-documented at the checkout level. |
| Implication | This is why the "Leave checkout?" popover and the Place Order validation gate matter so much. There is no undo button. |

### Checkout Performance 🏢

| Rule | Detail |
|------|--------|
| Place Order target | Under **3 seconds** (rule of thumb, not a firm SLA) |
| Biggest bottleneck | **Inventory reservation** — real-time stock checks competing with other customers |
| Future concern | Will intensify when customers can change quantities and swap items (the NLA/XBO feature) |

### Backorder Notification 🏢

| Rule | Detail |
|------|--------|
| Channel | **Email only** — no SMS or push notifications for backorder delays |
| Content | Tells the customer their item is delayed but does **not** include a new estimated date. Just "it's delayed." That's it. |

---

## 28. Order Confirmation

| Rule | Detail |
|------|--------|
| Snapshot behavior | Order data captured at "Place Order" click; cart cleared after snapshot |
| Order number | 12-digit, auto-generated. Quick trick: QA order numbers start with **9**, production starts with **3**. Patina generates 9-prefix since it's a demo tool. 🏢 |
| Item display | Grouped by delivery type (same fixed order as cart) |
| Delivery dates | Shown as bold header at top of each item card (highest visual priority) |
| Shipping costs | Recalculated at confirmation from delivery groups + rate tables |
| Tax | 8.75% of product subtotal |
| Grand total | Includes donations |
| Recommendations | "You May Also Like" sidebar with 3-5 products from brand catalog |
| Print | "Print Order Details" button uses `brand.primaryColor` |

### Post-Purchase Account Creation 🏢

| Rule | Detail |
|------|--------|
| Trigger | Offered on the Order Confirmation page for **guest checkout** customers |
| Easy path | Enter a password for the email address used to place the order → instant account |
| Alternative | Change the email address + enter a password to create account under a different email |
| Order email immutable | Changing the account email does **not** change the email address on the already-placed order |
| Patina status | Not yet built in Patina — planned for a future release 🎭 |

### Confirmation Email 🏢

| Rule | Detail |
|------|--------|
| Quantity | **One** confirmation email per order (not per sub-order) |
| Sub-order updates | Any updates to sub-orders are communicated as updates to the whole order |

**Source:** `src/components/checkout/ConfirmationPage.jsx`

---

## 29. Checkout Error States

| Trigger | Error Type | Banner Color | Message |
|---------|-----------|--------------|---------|
| Decline-trigger card (Visa ***0002, MC ***9999) | Payment | Red (`bg-red-50`) | Payment was declined |
| Error-trigger address (1 Infinite Loop, 123 Test Street) | Address | Sky (`bg-sky-50`) | Address verification failed — "Did you mean?" suggestion |

- Place Order shows 1.5s processing spinner before result
- Payment decline: error banner with "Try a different card" + "Retry" buttons
- Address failure: "Did you mean?" modal with original vs suggested address
- Error banner appears above the bottom Place Order button
- Dismissible via X button
- Both Place Order buttons (sidebar + bottom) show spinner simultaneously
- Guest checkout: entering a card number ending in `0002` or `9999` also triggers decline

**Source:** `src/components/checkout/CheckoutPage.jsx`

---

## 30. Fraud & Security 🏢

> **Deep dive:** See [Fraud Screening & Prevention REQUIREMENTS](../features/fraud-screening/REQUIREMENTS.md)
> for the full Accertify + Ping Identity integration architecture, all 6 Accertify modules,
> and signal correlation flow.

### Fraud Detection

| Rule | Detail |
|------|--------|
| Login screening | **Ping Identity** (PingOne Protect) — risk scores every login based on device reputation, behavioral biometrics, network signals |
| Order screening | **Accertify** — real-time fraud decision at Place Order (approve / review / decline in <200ms) |
| Signal correlation | Ping login signals + Accertify order signals are correlated — e.g., medium-risk login + new account + high-value gift card order = automatic hold |
| Gift card fraud | Accertify monitors balance inquiry, purchase, and redemption — 3 dedicated modules for the highest-loss fraud category |
| Account protection | Accertify logs account creation events, device fingerprints, and velocity patterns to flag suspicious new accounts |
| Sensitive page monitoring | Ping evaluates continuous session risk when customers visit payment, address, or password pages |

### Card Security

| Rule | Detail |
|------|--------|
| Tokenization | Cards stored as tokens — WSI avoids knowing real card numbers outside of CS/fraud scenarios |
| PCI compliance | Token-based vault minimizes PCI scope |
| Card detection | PAN range (first 6–8 digits) used to identify card type for system-applied promos |

### CVV/CVN Re-Prompt Rules 🏢

CVV is collected in three distinct situations. Outside of these, saved cards do not require re-entry.

| Trigger | Rule |
|---------|------|
| **New card entry** | Customer entering a payment method for the first time must provide card number, expiration date, and CVV. All three fields required. |
| **Password reset** | Previously, a password reset caused all saved cards to be deleted from the account (forcing full re-entry). The current behavior keeps saved cards intact but requires the customer to re-enter the CVV on their next purchase — a security gate without deleting the card data. |
| **New shipping address** | Using a saved card but shipping to an address not previously associated with that card prompts for CVV re-entry. This is a fraud signal: a known card shipping to an unknown address is a common stolen-card pattern. |

---

## 31. Returns & Exchanges 🏢

### Standard Return Window

| Period | Window |
|--------|--------|
| Standard | **30 days** from delivery |
| Holiday extended | **60 days** (approximately Dec 1 through Jan 30) |

### Return Labels 🏢

| Rule | Detail |
|------|--------|
| Generation | Customer generates return label **online** via order history |
| In-box label | **Not provided** — no label is included in the shipment box |
| Cost | Return shipping cost is deducted from the refund |

### Non-Returnable Items

| Item Type | Reason |
|-----------|--------|
| Perishable food | WS only — no returns on food |
| Made-to-order | Custom production — cannot be resold |
| Clearance ($.97 prices) | Final sale — no returns, no cancellations |
| Personalized / monogrammed | Custom work — non-returnable |

### Defective Personalization 🏢

| Rule | Detail |
|------|--------|
| First resort | **Replace the item** — redo the personalization correctly |
| Last resort | Refund only if replacement is truly not possible |
| Philosophy | WSI would rather make the sale and keep the customer happy than issue a refund |

### Registry Completion Discount 🏢

| Rule | Detail |
|------|--------|
| Discount | **15%** off remaining registry items not received as gifts |
| Eligibility window | From **60 days before** the event date (PBK — babies don't wait!) or the event date (all others) through **180 days after** the event |
| Opt-in | Customer must visit their registry in their profile and opt in to receive the discount |
| Application | **System-applied** — counts as a separate award type, so it stacks with other award types |
| Participating brands | WE, WS, PBK, PB (brands that have registries) |

### Price Adjustments 🏢

| Rule | Detail |
|------|--------|
| Availability | Exists — if an item goes on sale after purchase |
| Channel | Handled through **customer service only** — not through the website |
| Not a checkout concern | No price adjustment UI in the e-commerce flow |

---

## 32. Site Experience 🏢

### Cart Icon & Counter

| Rule | Detail |
|------|--------|
| Location | Global navigation header — persistent across all pages |
| Display | Shows item count badge |
| Known bug | Cart counter can get **out of sync** — shows 0 items, but visiting the cart reveals items; leaving cart, counter still shows 0. Bug is known but not yet fixed. |

### Rich Add-to-Cart (RAC)

| Rule | Detail |
|------|--------|
| What it is | Overlay/modal that appears when a customer clicks "Add to Cart" on a PIP |
| Origin | Built ~15 years ago using **Java Rich Faces** (hence "Rich" Add-to-Cart — legacy naming) |
| Content | Confirms the item was added to cart |
| Actions | View Cart, Checkout, or Keep Shopping |

### Mini-Cart (Header Hover)

| Rule | Detail |
|------|--------|
| Trigger | **Hover** over the cart icon in the global header (desktop only) |
| Display | Dropdown showing up to **4 items** currently in cart |
| Overflow | Shows "+ X more" message if cart has more than 4 items |
| Purpose | Quick peek at cart contents without navigating away from current page |

---

## 33. Page Transitions

| Rule | Detail |
|------|--------|
| Transition type | Two-phase fade: old page fades out (150ms) -> new page fades in with 8px upward slide (250ms) |
| User-initiated navigation | Uses `navigateToPage()` with transition |
| Instant navigation (no transition) | Cart reset, empty cart auto-redirect, BOPIS scenario load |
| Device preview | Scroll position resets inside mobile/tablet frame via `deviceFrameRef` |

**Source:** `src/App.jsx` (`navigateToPage`, transition `useEffect`), `src/styles/index.css`

---

## 34. Color Restrictions

### No Green on the Site

Green (`green-*`, `emerald-*`, `lime-*`, `teal-*`) must **never** appear in any site-facing
UI — cart page, checkout page, confirmation page, flyout, modals, banners, badges, buttons,
or any customer-visible element. This is a hard WSI brand rule: green is not part of any WSI
brand palette and reads as off-brand.

**The one exception:** The "Start Here — Build a Cart" button in the Control Panel uses
`#16a34a` (green-600) because the Control Panel is a developer tool, not part of the site.

**What to use instead:**
- Success/confirmation states → warm neutrals (`bg-gray-50 text-gray-800`) or stone tones
- Informational banners → sky/blue (`sky-50`, `sky-500`) or warm amber (`amber-50`, `amber-500`)
- Promotional banners → amber/warm tones, brand `uiColor`, or neutral backgrounds
- Promo code success → neutral pill (`bg-gray-100 text-gray-700`), not green

**Source:** Global design constraint; enforced across all components.

### No Fixed Pixel Font Sizes

All font sizes must use **rem-based Tailwind classes** (`text-sm`, `text-base`, `text-lg`, etc.)
or **rem-based arbitrary values** (`text-[0.8125rem]`). Never use `text-[Xpx]` or
`fontSize: 'Xpx'` — fixed pixel sizes bypass `fontScale` (see §1, Brand fontScale) and
create inconsistent sizing when brands like Mark & Graham scale the root font size.

**Conversion reference:**

| Pixels | Rem | Tailwind class (if standard) |
|--------|-----|------------------------------|
| 10px | `0.625rem` | — |
| 11px | `0.6875rem` | — |
| 12px | `0.75rem` | `text-xs` |
| 13px | `0.8125rem` | — |
| 14px | `0.875rem` | `text-sm` |
| 15px | `0.9375rem` | — |
| 16px | `1rem` | `text-base` |
| 18px | `1.125rem` | `text-lg` |
| 20px | `1.25rem` | `text-xl` |

**Source:** Global coding constraint; enforced across all components. See also CLAUDE.md coding rules.

---

---

## 35. Shipment Consolidation

### Eligibility Rules 🎭

| Rule | Detail |
|------|--------|
| Minimum items | 2+ items in the same delivery group |
| Date proximity | Items must have distinct delivery dates (ECDDs) within **7 days** of each other |
| Same address | Items must share the same ship-to address (always true in single-ship; skipped for multi-ship) |
| Feature toggle | `shipmentConsolidation` setting must be enabled (default: off) |

### Excluded Groups

| Group | Reason |
|-------|--------|
| Digital | Instant delivery, no shipment to consolidate |
| Free Swatch | No meaningful delivery window |

### Included Groups

All other delivery types are eligible: Ship to Home, White Glove, Doorstep, BOPIS (if
multiple pickup windows exist), and Backorder (if ETAs are within threshold).

### Customer-Facing Options 🎭

| Option | Label | Behavior |
|--------|-------|----------|
| Ship together | "Ship all together" | All items held until all are ready. Display the consolidated delivery window (earliest start to latest end). Default: **not** selected. |
| Ship individually | "Ship as they're ready" | Items ship as they become available (current behavior). Default: **selected**. |

### Edge Cases 🎭

| Case | Behavior |
|------|----------|
| Cart changes (add/remove item) | Re-evaluate eligibility; remove choice silently if group no longer qualifies |
| Single item in group | No consolidation strip (nothing to consolidate) |
| All items same delivery date | No consolidation strip (already shipping together) |
| Dates >7 days apart | No consolidation strip (consolidation impractical) |
| Rush shipping selected | Rush items excluded from consolidation |
| Feature toggled off | All consolidation UI disappears; items display individual dates |

**Source:** `src/components/cart-page/DeliveryGroup.jsx`, `App.jsx`

---

## 36. B2B Selective Checkout

### Activation 🎭

| Rule | Detail |
|------|--------|
| B2B account required | `isB2B === true` — checkboxes only render for B2B users |
| Feature toggle | `b2bSelectiveCheckout` setting must be enabled (default: off) |
| Both conditions | Checkboxes appear only when the B2B account is active AND the setting is on |

### Checkbox Behavior 🎭

| Rule | Detail |
|------|--------|
| Default state | All items **checked** (selected for checkout) |
| Toggle | Click checkbox to include/exclude an item from the current checkout |
| Donation items | No checkbox — donations always follow the order |
| Protection plans | Plan follows its parent item — if the item is unchecked, its plan is excluded too |
| Gift items | Checkbox renders normally — gift flag is independent of selection |

### Bulk Controls 🎭

| Control | Behavior |
|---------|----------|
| Select All checkbox | Toggles all items selected/deselected. Label shows total count: "Select All (N items)". |
| "Move unchecked to Saved" link | Moves all unchecked items to Saved for Later. Only visible when at least 1 item is unchecked. |

### Checkout Button Behavior 🎭

| State | Button Text | Behavior |
|-------|------------|----------|
| Non-B2B | "CHECKOUT" | Normal checkout, no count |
| All selected | "CHECKOUT (N items)" | Proceeds with all items |
| Partial | "CHECKOUT (X of N items)" | Proceeds with selected items only |
| None selected | "CHECKOUT (0 items)" | **Disabled** + "Select at least one item to check out" warning |

### Edge Cases 🎭

| Case | Behavior |
|------|----------|
| Nothing checked | Checkout button disabled, warning message shown |
| Single item in cart | Checkbox still renders (B2B may want to defer it) |
| Cart mutations (add/remove) | Selection set re-initialized to include new items |
| After order placement | Unchecked items remain in cart; selection resets to include all remaining |
| Feature toggled off | All B2B-selective UI disappears immediately |
| Non-B2B user | No checkboxes, no bulk controls, no button changes regardless of setting |

**Source:** `src/components/cart-page/CartPage.jsx`, `CartItemRow.jsx`, `CartOrderSummary.jsx`, `App.jsx`

---

## 37. Key Rewards Phone Enrollment

### Business Context 🏢

| Rule | Detail |
|------|--------|
| Primary enrollment channel | **99.5% of all Key Rewards enrollments** happen through this passive checkout flow |
| Enrollment mechanism | Phone number is the **primary key** for the loyalty account — no email, no card required |
| Default opt-in | Checkbox is **pre-checked** by default. Customer must actively uncheck to decline. |
| Enrollment timing | Enrollment happens when the **order is placed**, not when the checkbox is checked |
| Phone pre-population | Billing address phone number is **pre-populated** in the enrollment field |

### Three States 🎭

| State | Display | Phone Field | Helper Text |
|-------|---------|-------------|-------------|
| **New customer** | Pre-checked checkbox: "Earn 2% back on this order" | Pre-populated with billing phone | "We'll use your phone number to set up your free rewards account." |
| **Already enrolled** | Status: "Enrolled — earning [tier]% back on this order" | Read-only enrolled number | "Your phone number is your rewards account." |
| **Declined** | Unchecked checkbox: "Earn 2% back on this order" | Hidden | "You can enroll anytime at checkout." |

### Visibility Rules 🎭

| Rule | Detail |
|------|--------|
| CBCC suppression | Enrollment section is **hidden** when a Key Rewards Visa (CBCC) is the selected payment — those users are Gold by definition |
| Split payment CBCC | If either card in a split tender is a CBCC, enrollment is hidden |
| Feature toggle | `keyRewardsEnrollment` setting (default: on). When off, enrollment UI is hidden entirely. |
| Checkout scope | Enrollment appears in both standard checkout and furniture checkout |
| Cart page | No enrollment on the cart page — checkout only |

### Phone as Primary Key 🏢

| Rule | Detail |
|------|--------|
| Account identity | Phone number **is** the rewards account — changing it creates a new account |
| "Use a different number" | Enrolled customers can enter an alternative phone, which creates a **new** loyalty account |
| Cannot change phone | An existing account's phone number cannot be changed (intentional — phone is PK) |
| Format validation | Advisory only — accepts `(415) 555-1234`, `415-555-1234`, `4155551234` |

### Confirmation Page 🎭

| Outcome | Display |
|---------|---------|
| Enrolled (new) | "You're now a Key Rewards member! Earning 2% on every purchase." + enrolled phone |
| Enrolled (existing) | "Earning [tier]% back as a Key Rewards member." |
| Declined | No mention of rewards — no guilt, no "you missed out" messaging |

**Source:** `src/components/checkout/CheckoutPage.jsx`, `FurnitureCheckoutPage.jsx`, `ConfirmationPage.jsx`, `App.jsx`

---

## 38. Gift Giver Persona

> Patina mode only. Today shows standard registry badges.
> Control Panel: Gifting → Gift Giver Persona sub-group

### Registry Brands 🏢

Only 5 of the 9 WSI brands have registry programs today:

| Has Registry | No Registry |
|---|---|
| Pottery Barn (PB) | Mark and Graham (MG) |
| Pottery Barn Kids (PBK) | Rejuvenation (RJ) |
| Pottery Barn Teen (PBT) | GreenRow (GR) |
| Williams Sonoma (WS) | Dormify (DM) |
| West Elm (WE) | |

This affects: Gift Giver Experience, Registry Completion Discount, and any
registry-specific UI. Non-registry brands should never show registry banners,
completion discounts, or registrant personas.

### Gift Giver Experience 🎭

The Gift Giver Persona makes shopping from a registry feel premium and
occasion-aware. When a cart contains registry items, the cart page renders
occasion-specific banners with warm, considered copy that reflects the type
of event the registrant is celebrating.

### Occasion Types

Seven occasion types define the copy flavor and progress messaging.

| ID | Occasion | Copy Flavor | Progress Pattern |
|----|----------|------------|-----------------|
| `wedding` | Wedding | "for their new home together" | "{count} items closer to their new home" |
| `baby` | Baby | "for their new arrival" | "{count} items ready for the nursery" |
| `housewarming` | Housewarming | "for their new space" | "{count} items to make it feel like home" |
| `birthday` | Birthday | "for their celebration" | "{count} gifts chosen with care" |
| `retirement` | Retirement | "for their next chapter" | "{count} gifts for the journey ahead" |
| `graduation` | Graduation | "for their big milestone" | "{count} gifts to start the next adventure" |
| `anniversary` | Anniversary | "for their special year" | "{count} gifts celebrating their story" |

### Registrant Personas 🎭

Sixteen named personas provide realistic registry data for demos. Each has an
occasion type and a simulated total item count for progress calculations.

| Persona | Occasion | Total Items |
|---------|----------|-------------|
| Nadia & Graham | Wedding | 24 |
| Simone & Derek | Wedding | 32 |
| Anika & Raj | Wedding | 28 |
| Valentina & Marco | Wedding | 20 |
| Jessica & Kevin Nakamura | Baby | 18 |
| Amanda & Luis Contreras | Baby | 22 |
| Rohan Agarwal | Housewarming | 15 |
| Megan & Chris | Housewarming | 12 |
| Camille Desmond | Birthday | 10 |
| Tyler Whitfield | Birthday | 8 |
| Philip Calloway | Retirement | 16 |
| Gloria Ashworth | Retirement | 14 |
| Maya Reyes | Graduation | 12 |
| Amir Khoury | Graduation | 10 |
| Catherine & Ben | Anniversary | 20 |
| Nicole & Tomas | Anniversary | 18 |

### Multi-Registry Carts 🎭

A single cart can contain items from multiple registries. Each registry group
gets its own occasion banner with the registrant name and occasion-specific
copy. Progress bars are calculated per-registry, not per-cart.

| Rule | Detail |
|------|--------|
| Banner grouping | Items grouped by registrant, each group gets its own banner |
| Progress tracking | Per-registry: (items in cart / total items) as percentage |
| Mixed occasions | A cart with wedding + baby items shows both occasion banners |
| Non-registry items | Displayed separately below registry groups, no occasion banner |
| Gift message prompt | Occasion-aware: "Add a message for Nadia & Graham's wedding" |

### Gift Giver Personas 🎭

Four gift giver personas provide sign-in context for demos:

| Persona | Relationship | Test Email |
|---------|-------------|------------|
| Karen Wilson | Mother of bride | karen.wilson@email.com |
| Tom Garcia | Best friend | tom.garcia@email.com |
| Amy Patel | Sister | amy.patel@email.com |
| Mark Stevens | College roommate | mark.stevens@email.com |

**Source:** `src/data/registrantPersonas.js`, `src/components/cart-page/CartPage.jsx`

---

## 39. Concierge Inventory Resolution

> Patina mode only. Today uses the standard flyout.

When inventory problems are detected (NLA, backorder, partial availability),
Patina mode presents a warm, conversational resolution experience via the
ConciergePanel instead of the standard clinical flyout.

### ConciergePanel vs Standard Flyout

| Aspect | Standard Flyout | ConciergePanel |
|--------|----------------|----------------|
| Language | Technical ("No longer available") | Personal ("This one got away") |
| Tone | Clinical, transactional | Warm, personal-shopper |
| NLA treatment | Red/amber status badges | Soft, muted status text |
| Alternatives | Grid of replacements | Solution-first: "We found these for you" |
| Business logic | `useFlyoutState` + `useFlyoutLogic` | Same hooks — presentation only |
| Resolution actions | Remove, Swap, Keep | Same actions, warmer labels |

### Shared Logic, Different Presentation 🎭

The ConciergePanel is a presentation-layer replacement only. It uses the same
`useFlyoutState` and `useFlyoutLogic` hooks as the standard flyout. No business
logic is duplicated. All resolution actions produce identical cart mutations.

| Rule | Detail |
|------|--------|
| Trigger | Same as standard: scenario load or random order difficulty |
| State | `useFlyoutState` (28 fields, useReducer) — shared |
| Logic | `useFlyoutLogic` (trigger, navigate, resolve) — shared |
| Rendering | ConciergePanel when `DS.isPatina` or `DS.isWarm`; Flyout otherwise |
| Actions | Remove, swap, keep, accept partial — identical outcomes |
| Toast | Warm confirmation toast instead of standard notification |

**Source:** `src/components/flyout/ConciergePanel.jsx`, `src/hooks/useFlyoutState.js`, `src/hooks/useFlyoutLogic.js`

---

## 40. Registry Completion Discount

> Registry brands only: PB, PBK, WS, WE. (PBT has Wishlist, not Registry — no completion discount.)

After a registry event passes, the registrant can activate a 15% completion
discount on remaining unfulfilled items. The discount is facilitated by a
system-applied promo code (`_REGCOMP15`) — invisible to the customer but
tracked in the data layer for analytics.

### Discount Rules

| Rule | Detail |
|------|--------|
| Discount | 15% off — uniform across all registry brands |
| Stacking | Does not stack with any other coupons, discounts, or offers |
| Eligible pricing | **PBK:** regular-price and limited-time-offer pricing, in-stock only. **WS:** regular-price, in-stock only (excludes sale items and current promotions). Other brands TBD |
| Applies to | Registry items only — non-registry cart items are unaffected |
| In-stock only | Out-of-stock / NLA items are not eligible |
| Quantities | Limited (while supplies last) |
| Transferability | Non-transferable; cannot be sold or bartered |

### Eligibility Window 🏢

| Brand | Window Start | Window End |
|-------|-------------|------------|
| PBK | 60 days before event | 180 days after event |
| PB, WS, WE | Event date | 180 days after event |
| MG, RJ, GR, DM | Not eligible (no registry) | — |

### Guardrails (Anti-Fraud) 🏢

| Guardrail | Threshold | Purpose |
|-----------|-----------|---------|
| Minimum gift-giver spend | $100 | Prevents self-serve discount without real registry activity |
| Minimum registry age | 30 days | Prevents creating a registry to immediately get 15% off |
| Registrant must be signed in | Required | Discount only applies to the registrant, not gift givers |

### Activation Flow 🏢

In production, the registrant logs into their registry list and clicks "Activate"
to turn on the completion discount. This is not automatic — it requires explicit
action. Once activated, the discount applies as a system-applied promo on all
subsequent orders containing unfulfilled registry items within the eligibility window.

### Discount Exclusions 🏢

Exclusions are **brand-specific** — each registry brand maintains its own exclusion list. Items in excluded categories appear at full price even when the discount is active.

#### Universal Exclusions (All Registry Brands)

| Excluded Category | Reason |
|------------------|--------|
| Clearance items ($0.97, $0.98, $0.99 endings) | Already discounted; no stacking |
| Gift cards | Cannot discount gift cards |
| Monogramming / gift wrap | Service charges, not product |
| Taxes, shipping, processing | Non-product charges |
| Prior purchases | Discount is forward-looking only |
| MSRP / 3rd-party vendor products | Margin-protected by vendor agreement |
| Cannot combine with other coupons/discounts/offers | No stacking with any promo |

#### PBK-Specific Exclusions

PBK has the broadest exclusion list due to Baby Gear and third-party vendor restrictions:

| Excluded Category | Examples |
|------------------|----------|
| **All Baby Gear** | Strollers, stroller accessories, car seats & adapters, travel systems, high chairs & booster seats, food prep tools & accessories, nursery pillows, travel cribs, diaper bags, baby carriers, outdoor baby gear (wagons, bicycle accessories), baby bouncers, humidifiers & air purifiers, sound machines, baby monitors, baby care & diapering essentials, infant bath & potty training essentials |
| **All Mattresses & Mattress Covers** | Crib mattresses, changing pad covers, mattress pads |
| **MSRP / 3rd-party vendor products** | Kiwi, Babyletto, Namesake, Nursery Works, Lullaby Earth, Venice Child, Halo, Happiest Baby, Maxi-Cosi, Beaba, Leesa, Foamnasium, Nuna, UPPAbaby, BabyBjorn, Doona, Stokke, Stokke YOYO, Minted (list is not exhaustive) |
| **Cross-brand registry items** | Items registered from PB, PBT, WS, WE, RJ, MG, or GR cannot use the PBK completion discount |

**PBK activation:** Customer must click "Redeem" and activate the offer before checkout for each qualified online purchase. Once activated, code shows as verified on the Payment & Review page. In-store: present barcode from Registry List View.

**PBK clearance threshold:** $0.99 or $0.97 endings only.

#### WS-Specific Exclusions

WS excludes a long list of premium/licensed vendor brands and specific product categories:

| Excluded Category | Details |
|------------------|---------|
| **All MSRP products** | Any item at manufacturer's suggested retail price |
| **Grills and stoves** | All grills, all stoves — no exceptions |
| **Wine gift purchases** | Wine-related gift items |
| **Sale items** | Any item currently on sale (in addition to clearance) |
| **Excluded vendor brands** | Alfi, Baccarat, Baratza, Bernardaud, Caskata, Cirrus, Coravin, Cup Board Pro, Design Crew Basics, Elyx, Fermob, Fine China, Fissler, Fortnum & Mason, French Bistro, GrowlerWerks, Harrods, Haviland, Joseph Joseph, Kai, Kate Spade, Kershaw, Lenox, Lynx, Michel Bras, Mottahedeh, Original Art, OXO, Paloma Contreras, Pickard, Plum Wine, Pyrex, Raynaud, Rowenta, Royal Copenhagen, Select Tableware, Schumacher, Shun, VegTrug, Vitamix, Vornado, Waterford, Waterhog, Wesco, Wedgwood, Wolf Gourmet, YETI, ZT |
| **WS-branded exclusions** | Williams Sonoma Coffee Capsules, Williams Sonoma Outdoor Umbrellas |
| **All licensing product** | Any licensed/co-branded product |

**WS activation:** After event date, discount is applied automatically to logged-in registrants after clicking "Redeem Discount to Williams Sonoma" on Registry List View. Verified on Payment & Review page.

**WS clearance threshold:** $0.97, $0.98, or $0.99 endings (broader than PBK).

**WS channel restriction:** Unlimited online or telephone purchases only.

**WS additional stacking restriction:** Cannot combine with associate discounts or mall coupon books.

#### PB, WE Exclusions

Exclusion lists for PB and WE have not yet been documented. These likely follow a similar pattern (MSRP products, brand-specific vendor exclusions, clearance) but the specific vendor lists and category exclusions differ by brand. **TODO:** Obtain and document PB and WE exclusion lists.

**Note:** PBT has Wishlist (not Registry) — built on the same system but without a completion discount.

### Backorder Display Gate 🎭

A backorder status row is only surfaced in the cart when the item's inventory reservation date is **60 or more days from today**. Items restocking sooner (< 60 days) are shown as available — the delay is short enough that it won't affect the customer's order experience meaningfully. This prevents routine short-term restock windows from creating unnecessary customer anxiety.

**Implementation:** `CartItemRow.jsx` checks `backorderDate` against `today + 60 days`. Items under the threshold render without the amber ◷ status row.

### Completion Window Expiry Banner Gate 🎭

The SignInBanner shows a soft "your completion discount window has closed" message only **within 30 days of the window close date**. After 30 days, the standard generic signed-in greeting is shown instead. The 30-day window gives the registrant one last shopping opportunity while minimizing how long the expired messaging lingers.

### Auto Sign-In for Completion Presets 🎭

The Cart Builder "Complete the Registry" preset includes a `registrant` field on cart items. When App.jsx detects this field during any cart load (manual load, URL params, or `window.__PATINA.loadPreset()`), it automatically signs in as the registrant. This is a demo convenience — in production, the registrant would sign in through the normal flow. The auto sign-in only fires for the registrant on the registry completion preset; it does not affect gift giver presets.

### UI Treatment 🎭

| Mode | Cart Page | Checkout / Order Summary |
|------|-----------|-------------------------|
| Patina | `RegistryCompletionBanner`: occasion header, 15% discount callout, window end date, per-item NLA/backorder/excluded rows | Discount line: "Registry Completion (15%): -$XX.XX" |
| Today | Nothing (production parity) | Discount line at checkout only |

**Source:** `src/data/roomPresets.js`, `src/data/promoCodes.js`, `src/utils/pricing.js`, `src/components/cart-page/CartOrderSummary.jsx`, `src/components/cart-page/RegistryCompletionBanner.jsx`

---

## 41. PUNC (Pick Up Near Campus)

PBT-exclusive campus pickup feature. Students shopping for dorm items can ship to a WSI store near their college campus rather than hauling everything there. Functionally similar to BOPIS but with campus-aware search, a pickup date calendar, and PBT-exclusive copy.

| Rule | Detail |
|------|--------|
| Eligible brand | **Pottery Barn Teen only** — no other brand has PUNC |
| Requires sign-in | Must have an account. Clicking "Sign Up" banner triggers sign-in flow first |
| College search | Typeahead search across ~50 real US colleges (name, city, or state match) |
| Store mapping | All WSI stores (any brand) within configurable radius (10/25/50 mi) of campus |
| Eligible items | Same as BOPIS — smaller furniture, decor, bedding, lighting. Not large furniture or perishable |
| Pickup date | Required, 3–90 days out, any day (not route-restricted like CYODD) |
| Hold period | Store holds items for **30 days** after arrival |
| Mutually exclusive | PUNC, BOPIS, Ship to Store, White Glove, Doorstep — only one per item |
| Setting | `puncEnabled` (boolean, default: true) in Shopping Cart Features |

### Cart Page Banner

| State | Display |
|-------|---------|
| Not signed in | "SIGN UP TO PICK UP NEAR CAMPUS" + 3 bullet points (promotional CTA) |
| Signed in + enrolled | "You're enrolled in **Pick Up Near Campus at [College]**" + "**Ship all eligible items** to your pick up location at [Store]." |
| Non-PBT brand | Standard SignInBanner shown — no PUNC |

### Delivery Group

| Field | Value |
|-------|-------|
| Label | "Pick Up Near Campus" |
| Icon | GraduationCap (Lucide) |
| Accent color | `#2d4a2d` (PBT forest green) |
| Badge text | "Campus Pickup" |

### Checkout Integration

PUNC items grouped under "Pick Up Near Campus" delivery section. CYODD calendar extended with `mode='punc'` — any-day calendar (3–90 days), forest green styling, campus-specific copy ("Adjust Your Campus Pickup Date").

### Cart Builder

- `punc` attribute in Delivery / Fulfillment section (PBT only)
- "Campus Move-In" preset in Events section (13 items: 11 PUNC-eligible, 1 eGift card, 1 free swatch)

**Source:** `src/data/colleges.js`, `src/data/stores.js`, `src/components/cart-page/PuncPickerFlyout.jsx`, `src/components/checkout/DeliveryDatePicker.jsx`

## 42. Furniture Item Taxonomy: Made-to-Order vs Quick Ship vs Casegoods 🏢

White Glove items fall into three categories that affect lead time, delivery eligibility,
checkout copy, and the customer's mental model of what they're buying.

### Upholstered / Made-to-Order

| Rule | Detail |
|------|--------|
| Item types | `sofa`, `accentChair`, `sectional` |
| Lead time | **10–16 weeks** typical. Custom leather with nailheads or uncommon fabrics can push longer |
| Why it takes longer | The piece doesn't exist until the customer orders it. Frame is built, fabric or leather is cut and upholstered per the customer's selected options |
| Fabric sourcing | Less-popular fabrics may need to be sourced or restocked before crafting begins, adding 2–4 weeks |
| Delivery eligibility | **White Glove only.** Not eligible for Front Door / doorstep delivery — too large, too valuable, too custom |
| Checkout copy | "Made to order — great things take time." |

### Quick Ship (Returned Made-to-Order)

| Rule | Detail |
|------|--------|
| What it is | A previously made-to-order upholstered item returned in perfect condition, resold as-is |
| Item types | Same as upholstered (`sofa`, `accentChair`, `sectional`) — but with `quickShip: true` attribute |
| Lead time | **2–4 weeks** — same as casegoods. The piece already exists |
| Delivery eligibility | **White Glove only.** Still a 96" sofa — still too large for doorstep |
| Exclusions | Monogrammed or personalized items are never resold as Quick Ship |
| Checkout copy | "Quick Ship — in stock and ready to go." |
| Why it matters | Quick Ship is one of the best deals in furniture — you get a custom piece at a fraction of the wait. The checkout copy should make this feel like a find, not a consolation prize |

### Casegoods / Manufactured

| Rule | Detail |
|------|--------|
| Item types | `dresser`, `diningTable`, `bedFrame`, `bookcase`, `desk`, `nightstand`, `coffeeTable`, `console`, `armoire`, `sideboard` |
| Lead time | **2–6 weeks** typical |
| Why White Glove | These items are heavy, bulky, often flatpacked. White Glove is for the delivery experience — not because they're custom |
| What happens on delivery day | Assembled in the room of your choice (or assembled in the room itself for large pieces), placed where you want it, all packaging removed and taken away |
| No haul-away | White Glove does **not** include removal of old/existing furniture. Only the new item's packaging is removed |
| Delivery eligibility | **White Glove or Front Door.** Casegoods are the only furniture items eligible for doorstep delivery (cheaper, faster, but no assembly or room placement) |
| In-stock status | Generally manufactured and warehoused. Shorter lead times reflect DC-to-customer transit + scheduling |

### Delivery Eligibility Summary

| Item class | White Glove | Front Door | Why |
|------------|:-----------:|:----------:|-----|
| Made-to-order upholstered | ✓ | ✗ | Too large, too valuable, too custom for a carrier drop |
| Quick Ship upholstered | ✓ | ✗ | Same physical dimensions — a 96" sofa is a 96" sofa |
| Casegoods | ✓ | ✓ | Heavy but boxed/flatpacked; customer can accept the trade-off |

### Copy Differentiation (Delivery Timeline)

The `DeliveryTimeline` component in `DeliveryDetailCard.jsx` uses `itemTypeId` and
`quickShip` to select copy that matches the item's reality.

| Item class | Delivery | Primary copy | Secondary copy |
|------------|----------|-------------|----------------|
| Made-to-order | White Glove | "Made to order — great things take time." | "Hand-delivered and placed in the room of your choice." |
| Quick Ship | White Glove | "Quick Ship — in stock and ready to go." | "Hand-delivered and placed in the room of your choice." |
| Casegood (≤5 days) | White Glove | "In stock and ready to ship." | "Hand-delivered, assembled, and placed in the room of your choice." |
| Casegood (>5 days) | White Glove | "In stock. A delivery specialist will call to schedule." | "Hand-delivered, assembled, and placed in the room of your choice." |
| Casegood | Front Door | "In stock and ready to ship." | "Delivered to your front door. Assembly not included." |

**Source:** `src/furniture/DeliveryDetailCard.jsx` (`UPHOLSTERED_TYPES`, `DeliveryTimeline`),
`src/furniture/FurnitureCheckoutPage.jsx` (`normalizeItem`, `generateDeliveryWindow`),
`src/data/itemTypes.js` (item type definitions)

---

*Last updated: v1.0.8.12*
