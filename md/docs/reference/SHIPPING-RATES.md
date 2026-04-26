# Shipping Rates Reference

> Created: 2026-04-25 | v1.0.8.97

> The single-page rate sheet. What does it cost to ship X to Y? Look here.
> For policy (who's eligible, what's excluded, when surcharges apply), see
> [BUSINESS-RULES.md §19](BUSINESS-RULES.md#19-shipping--delivery-costs).
> For the implementation, see [shippingRates.js](../../src/data/shippingRates.js)
> and [calculateShipping() in pricing.js](../../src/utils/pricing.js).

> All rates source from
> [williams-sonoma.com/customer-service/shipping-info](https://www.williams-sonoma.com/customer-service/shipping-info.html)
> and apply uniformly across WSI brands (WS, PB, WE, PBK, PBT, MG, RJ, GR, DM).

---

## Quick Reference

| Delivery type | Rate model | Order-level fee? |
|---------------|-----------|:----------------:|
| **Standard parcel** (Ship to Home, Perishable, Backorder, Ship to Store) | Tiered by parcel-items subtotal | No — one rate per parcel order |
| **White Glove** | Flat rate by zone × order-total threshold | Yes — one fee covers all WG items |
| **Doorstep** | Flat rate by zone × order-total threshold | Yes — one fee covers all doorstep items |
| **BOPIS / Digital / Free Swatch** | Free | n/a |
| **Gift card (physical)** | Free standard, $12 next-day | Per-card |
| **Next-day surcharge** | +$27.50 (parcel only) | Per order |
| **AK / HI / US Territories** | +$20 long-distance surcharge | Per order |

**Default zone:** `metro` (assumes warehouse in SF Bay Area).

---

## Standard Parcel

Rate is computed from the **combined subtotal of all parcel-type items in the order** — not per item. Orders over $300 pay 10% of merchandise total instead of a fixed fee.

| Parcel subtotal | Base rate |
|-----------------|----------:|
| $0 – $15 | $6 |
| $15.01 – $25 | $9 |
| $25.01 – $45 | $11 |
| $45.01 – $65 | $15 |
| $65.01 – $90 | $18 |
| $90.01 – $125 | $20 |
| $125.01 – $200 | $25 |
| $200.01 – $300 | $30 |
| $300.01+ | 10% of subtotal |

**Parcel delivery types:** `shipToHome`, `perishable`, `backorder`, `shipToStore`. Source: `PARCEL_DELIVERY_TYPES`.

### Speed tiers

Speed multiplies the base parcel rate. Only standard parcel supports speed upgrades — White Glove and Doorstep have fixed delivery windows.

| Tier | ID | Window | Multiplier |
|------|----|--------|:----------:|
| Standard | `standard` | 3–5 business days | 1.0× |
| Expedited | `expedited` | 3–5 business days | 1.75× |
| Express | `express` | 1–2 business days | 3.0× |

**Note:** Real WSI offers only Standard + Next-Day (flat $27.50 surcharge). Patina adds Expedited as a multiplier-based intermediate tier for demo flexibility.

### Worked example

A cart with one $130 lamp and three $30 throw pillows = **$220 parcel subtotal** (in the $200.01–$300 tier) → **$30** standard shipping. Bumping to expedited multiplies by 1.75 → **$52.50**.

---

## White Glove

One flat fee covers **every White Glove item** in the order. Rate is determined by (1) distance zone from the warehouse and (2) whether the WG subtotal crosses $999.

| Zone | Distance | WG subtotal ≤ $999 | WG subtotal > $999 |
|------|----------|-------------------:|-------------------:|
| Local | 0–50 mi | $179 | $279 |
| Metro | 51–99 mi | $199 | $299 |
| Regional | 100–199 mi | $229 | $379 |
| National | 200+ mi | $309 | $429 |

White Glove includes room-of-choice delivery, unpacking, and full assembly. Items eligible for WG are listed in [BUSINESS-RULES.md §5](BUSINESS-RULES.md#5-item-type-eligibility).

> ⚠️ **Mixed-cart rule.** Non-White-Glove items in the same order (throw pillows, candles, tabletop) are **not** covered by the WG flat fee. They ship via standard parcel and incur their own separate charges. Customers pay both. Banner copy must never imply WG covers "all items" — only the furniture gets that treatment. See [BUSINESS-RULES.md §5](BUSINESS-RULES.md#5-item-type-eligibility) for the full policy.

### Worked example

A Metro-zone cart with a $1,800 sofa, a $700 dining table, and four $80 dining chairs:

- WG subtotal = $1,800 + $700 + (4 × $80) = **$2,820** (>$999) → Metro `over999` rate = **$299**.
- One flat fee, regardless of how many WG items.
- If the cart also has $150 of throw pillows, those add **$25** standard parcel shipping on top → total shipping **$324**.

---

## Doorstep

Like White Glove, one flat fee covers all Doorstep items. Three order-total tiers per zone.

| Zone | Distance | DS subtotal ≤ $499 | $500 – $999 | > $999 |
|------|----------|-------------------:|------------:|-------:|
| Local | 0–50 mi | $59 | $79 | $179 |
| Metro | 51–99 mi | $69 | $99 | $199 |
| Regional | 100–199 mi | $99 | $129 | $279 |
| National | 200+ mi | $159 | $209 | $309 |

Customer is responsible for bringing items inside. No assembly. Available on WG-default items (accent chairs, bookcases, coffee tables, consoles, etc.) — never on WG-required items (sofas, dining tables, beds, dressers).

> White Glove and Doorstep are **mutually exclusive** at the order level. A cart routes one way or the other for furniture. See [BUSINESS-RULES.md §5](BUSINESS-RULES.md#5-item-type-eligibility) for the gating logic.

### Worked example

A Local-zone cart with a $400 accent chair and a $250 bookcase chosen for Doorstep:

- DS subtotal = $650 → Local `upTo999` rate = **$79**.

---

## Free delivery types

| Type | ID | Why free |
|------|-----|----------|
| BOPIS | `bopis` | Customer picks up at store |
| Digital (eGift) | `digital` | No physical fulfillment |
| Free swatch | `freeSwatch` | Marketing program — small flat fabric samples |

Source: `FREE_DELIVERY_TYPES`.

> **Ship to Store is not free.** Standard parcel rates apply. The store notifies the customer when items arrive (typically 5–10 business days). Pickup window is 7 days. Reason this trips people up: BOPIS = "buy at this store, pick up at this store" (already in stock), Ship to Store = "buy online, route to your store" (still gets shipped, you still pay shipping).

---

## Shipping zones

Zones are computed from the destination ZIP code's 3-digit prefix. Patina assumes the warehouse is in the SF Bay Area, so distances are measured from there.

| Zone | Distance from SF | Default rate scaling |
|------|------------------|:--------------------:|
| `local` | 0–50 mi | Cheapest |
| `metro` | 51–99 mi | Default |
| `regional` | 100–199 mi | +Mid |
| `national` | 200+ mi | Most expensive |

### ZIP prefix → zone

Unknown prefixes fall back to `national`. The map is CA-focused for demo purposes; production would have a full nationwide table.

| Prefix | Zone | Area |
|--------|------|------|
| `940` | local | South SF / Daly City |
| `941` | local | San Francisco |
| `943` | local | Palo Alto / Mountain View |
| `944` | local | San Leandro / Hayward |
| `945` | local | Oakland |
| `946` | local | Oakland Hills |
| `947` | local | Berkeley |
| `948` | metro | Richmond / Concord |
| `949` | metro | San Rafael / Marin |
| `950` | metro | San Jose |
| `951` | metro | San Jose South |
| `953` | metro | Santa Cruz |
| `954` | metro | Santa Rosa |
| `900` | regional | Los Angeles |
| `902` | regional | Inglewood |
| `906` | regional | Whittier |
| `917` | regional | Industry |
| `920` | regional | San Diego |
| `921` | regional | San Diego |
| `930` | regional | Ventura / Oxnard |
| `934` | regional | Santa Barbara |
| `937` | regional | Fresno |
| `952` | regional | Stockton |
| `956` | regional | Sacramento area |
| `958` | regional | Sacramento |
| anything else | national | (fallback) |

Source: `ZIP_ZONE_MAP` and `getZoneForZip(zip)` in [shippingRates.js](../../src/data/shippingRates.js).

---

## Surcharges

### Next-Day shipping

| Rule | Detail |
|------|--------|
| Surcharge | **+$27.50** on top of standard parcel rate |
| Cutoff | Order placed before **4:00 PM Pacific** Mon–Fri |
| Weekend orders | Friday after 6pm through Sunday → arrive **Tuesday** |
| Eligible | Standard parcel only |
| Not eligible | White Glove, Doorstep, perishables, personalized/monogrammed items, drop-ship from manufacturer |
| Geographic limit | Contiguous 48 states only — not AK / HI / US Territories |

### Long-distance (AK / HI / US Territories)

| Destination | Surcharge | Delivery window | Next-Day |
|-------------|-----------|-----------------|:--------:|
| Alaska | +$20 | 5 business days | No |
| Hawaii | +$20 | 5 business days | No |
| US Territories | +$20 | 10–15 business days | No |
| APO / FPO | +$10 | 4–6 weeks | No |

### Personalized items

Add **2 business days** to the standard window. Personalized items are **not** eligible for next-day. Source: [`getNextDayEligibility()` in eligibility.js](../../src/utils/eligibility.js).

### Heavy/bulky surcharge

Some heavy or bulky items shipped via standard parcel carry a per-product `deliverySurcharge` (set per SKU). White Glove items don't get this — the WG flat rate already accounts for size. Surcharges are additive on top of the parcel rate.

---

## Gift card shipping

Physical gift cards have their own rate table — different from any other product.

| Rule | Detail |
|------|--------|
| Standard | **Free** via USPS, 5–7 business days |
| Next-Day | **$12** (not the standard $27.50) |
| Next-Day cutoff | **9:00 AM PT** Mon–Fri (earlier than the standard 4pm cutoff) |
| Weekend orders | Next-day after 9am Friday through Sunday → arrive Tuesday |

Source: `GIFT_CARD_SHIPPING`.

---

## Free shipping (when does it actually happen?)

**There is no automatic "free shipping over $X" threshold.** This surprises people. Free shipping at WSI is always promo-driven:

| Source | Detail |
|--------|--------|
| Promo code | e.g., `SHIP4FREE` overrides shipping to $0. See [paymentCards.js / promoCodes.js](../../src/data/promoCodes.js). |
| CBCC card benefit | Co-branded credit card holders get automatic free shipping at specific brands (e.g., Williams Sonoma associates with the Key Rewards Visa). See `isCbccFreeShippingEligible()` in [pricing.js](../../src/utils/pricing.js). |
| System-applied promo | Loyalty events, holiday campaigns, etc. |

Never automatic.

---

## How `calculateShipping()` consumes these tables

The integration point lives in [src/utils/pricing.js](../../src/utils/pricing.js). Signature:

```js
calculateShipping(items, { zone = 'metro', shippingSpeed = 'standard' })
  → {
      parcelShipping,      // Number — sum of standard parcel + speed multiplier
      whiteGloveShipping,  // Number — flat WG fee, one per order
      doorstepShipping,    // Number — flat doorstep fee, one per order
      itemSurcharges,      // Number — sum of per-item attributes.deliverySurcharge
      totalShipping,       // Number — all of the above combined
      isFreeShipping,      // Boolean — true iff totalShipping === 0
    }
```

Internal flow (one pass over items):

1. **Bucket each item** by `deliveryGroupType` into parcel / white-glove / doorstep totals. Skip donations and anything in `FREE_DELIVERY_TYPES`. Accumulate `attributes.deliverySurcharge` separately.
2. **Parcel subtotal → tier lookup.** If subtotal ≤ $300, look up the tier in `STANDARD_PARCEL_TIERS`. Otherwise compute 10% of subtotal. Multiply by the speed tier's multiplier from `SHIPPING_SPEEDS`.
3. **WG subtotal → flat fee.** Look up `WHITE_GLOVE_RATES[zone]`. Pick `over999` if subtotal > $999, else `upTo999`.
4. **Doorstep subtotal → flat fee.** Look up `DOORSTEP_RATES[zone]`. Pick `over999`, `upTo999`, or `upTo499` based on subtotal.
5. **Sum** parcel + WG + doorstep + per-item surcharges → `totalShipping`.

Promo-driven free shipping (`SHIP4FREE`, CBCC) is applied **outside** `calculateShipping` — the cart page and checkout page check the promo state and override the displayed shipping line. See [CartOrderSummary.jsx](../../src/components/cart-page/CartOrderSummary.jsx) and [CheckoutPage.jsx](../../src/components/checkout/CheckoutPage.jsx).

---

## Worked example: mixed cart

Metro-zone cart at SF Bay Area, signed-in non-rewards customer, no promo:

| Item | Type | Price | Qty | Line total |
|------|------|------:|:---:|-----------:|
| Turner Square Arm Sofa | White Glove | $1,800 | 1 | $1,800 |
| Wells Tufted Armchair | White Glove | $900 | 1 | $900 |
| Belgian Flax Linen Pillow Cover | Ship to Home | $30 | 4 | $120 |
| Signature Homescent Candle | Ship to Home | $40 | 2 | $80 |

Buckets:
- WG subtotal: $1,800 + $900 = **$2,700** → Metro `over999` = **$299**
- Parcel subtotal: $120 + $80 = **$200** → tier $125.01–$200 = **$25**

`calculateShipping` returns:

```js
{ parcelShipping: 25, whiteGloveShipping: 299, doorstepShipping: 0,
  itemSurcharges: 0, totalShipping: 324, isFreeShipping: false }
```

Customer pays **$324** in shipping.

---

## Source of truth

| Asset | Where |
|-------|-------|
| Rate constants | [src/data/shippingRates.js](../../src/data/shippingRates.js) |
| Calculation function | [`calculateShipping()` in src/utils/pricing.js](../../src/utils/pricing.js) |
| Eligibility (next-day, personalized) | [src/utils/eligibility.js](../../src/utils/eligibility.js) `getNextDayEligibility()` |
| Per-item delivery group classification | [src/data/itemTypes.js](../../src/data/itemTypes.js) |
| Item-level delivery surcharges | Per-product `attributes.deliverySurcharge` |
| Real-world rates | [williams-sonoma.com/customer-service/shipping-info](https://www.williams-sonoma.com/customer-service/shipping-info.html) |
| Policy & exceptions (the *why*) | [BUSINESS-RULES.md §19](BUSINESS-RULES.md#19-shipping--delivery-costs) |
