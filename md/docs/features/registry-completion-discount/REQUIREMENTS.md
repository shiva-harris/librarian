# Requirements: Registry Completion Discount

**Feature:** Post-Event Registry Completion Discount
**Status:** Implemented
> Created: 2026-03-29 | Last updated: 2026-04-04 | v1.0.8.52

---

## Overview

After a registry event passes (wedding, baby shower, graduation, etc.), the registrant
can activate a 15% completion discount to buy remaining unfulfilled items at a reduced
price. This is a real WSI feature — the discount is facilitated by a system-applied promo
code (`_REGCOMP15`) that is invisible to the customer but tracked in the data layer for
analytics attribution.

In production, the registrant must log into their registry list and click "Activate" to
turn on the discount. In Patina, we simulate the "already activated" state.

---

## Business Rules

### Discount
- **15% off** unfulfilled registry items — uniform across all registry brands
- Does not stack with sale, clearance, or outlet pricing (lowest precedence)
- Applied as a system-applied promo code (`_REGCOMP15`)

### Eligibility
- Registrant must be **signed in** (not a gift giver)
- **Registry brands only:** PB, PBK, PBT, WS, WE (not MG, RJ, GR, DM)

### Eligibility Window
- **PBK:** 60 days before event through 180 days after event
- **All other brands:** Event date through 180 days after event

### Guardrails (Anti-Fraud)
1. **Minimum gift-giver spend:** At least $100 must have been purchased off the registry
   by gift givers before the registrant can activate the discount
2. **Minimum registry age:** Registry must have been created at least 30 days ago
   (prevents creating a registry and immediately qualifying for 15% off)

### Item Exclusions (shipped)
Standard WSI discount exclusions — the 15% discount does **not** apply to:
- Lighting and lamps
- Kitchen electrics (stand mixers, espresso machines, etc.)
- Perishable foods
- Clearance items
- Gift cards

These items are stamped with `completionExcluded: true` by `buildPresetCart` and shown in a dedicated footnote in the RegistryCompletionBanner: "N item(s) ship at standard pricing." An info popover explains the exclusion policy by category. The exclusions surface at the cart — before the customer enters a credit card number.

### Backorder Carry-Through
If a completion item is backordered, the 15% discount applies when the item eventually ships — not just at the time of order. The banner says: "Ships around [Month Year] when restocked. Your 15% discount applies when it ships." This reassurance is explicit because the registrant has no other way to know whether the discount locks in at order time or expires.

**60-day gate:** CartItemRow only shows the amber ◷ "Backordered" indicator if the restock date is 60+ days out (`backorderDaysOut >= BACKORDER_THRESHOLD_DAYS`). Items restocking sooner are treated as in-stock with a later delivery window. Items without a `backorderDate` default to `backorderDaysOut = 0` and are not flagged.

### UI Behavior by Mode
- **Patina mode:** `RegistryCompletionBanner` at the top of the cart: occasion-aware section header ("YOUR WEDDING REGISTRY"), discount confirmation ("15% registry discount applied"), expiry date, per-item NLA/backorder/excluded rows. Discount visible in Order Summary on both cart and checkout pages. `SignInBanner` shows completion-aware greeting when signed in.
- **Today mode:** Nothing in the cart (production parity). Discount appears only in the Order Summary at checkout.

### Expired State
When `registryCompletion === 'expired'`:
- RegistryCompletionBanner shows: "Your completion discount window has closed. Items are available at regular prices."
- SignInBanner shows the expired greeting only within 30 days of `completionWindowEnd`. After 30 days, the registrant is treated as a regular signed-in customer — no expired message.

---

## Data Model

### Persona Fields (added to REGISTRY_PERSONAS)
| Field | Type | Example |
|-------|------|---------|
| `eventDate` | ISO date string | `'2026-02-15'` |
| `registryCreatedDate` | ISO date string | `'2025-08-10'` |
| `giftsPurchased` | number (dollars) | `1840` |

### Cart Item Fields (stamped by buildPresetCart)
| Field | Type | Example |
|-------|------|---------|
| `completionDiscount` | number (percent) | `15` |
| `completionWindowEnd` | ISO date string | `'2026-08-14T...'` |
| `completionEligibility` | object | `{ eligible: true, discount: 15, windowEnd: Date }` |

### Constants
| Constant | Value | Purpose |
|----------|-------|---------|
| `REGISTRY_COMPLETION_DISCOUNT` | `15` | Discount percentage |
| `MIN_REGISTRY_GIFT_SPEND` | `100` | $100 minimum gift-giver spend |
| `MIN_REGISTRY_AGE_DAYS` | `30` | 30-day minimum registry age |
| `REGISTRY_BRANDS` | PB, PBK, PBT, WS, WE | Brands that support registry |
| `COMPLETION_WINDOW` | see code | Per-brand before/after day counts |

---

## Control Panel

| Setting | Values | Default | Description |
|---------|--------|---------|-------------|
| `registryCompletion` | `off`, `eligible`, `expired` | `off` | Registry completion discount state |

---

## Files Modified
- `src/data/roomPresets.js` — REGISTRY_PERSONAS, isCompletionEligible(), buildPresetCart, `registrant` field on completion preset
- `src/data/promoCodes.js` — SYSTEM_APPLIED_PROMOS (documentation)
- `src/utils/pricing.js` — calculateItemPrice + calculateCartTotals
- `src/utils/formatting.js` — `formatBackorderDate(isoDate)` export (v1.0.8.48)
- `src/components/cart-page/CartOrderSummary.jsx` — discount line item
- `src/components/cart-page/CartPage.jsx` — normalizeItem, passes banner props
- `src/components/cart-page/RegistryCompletionBanner.jsx` — full rewrite (v1.0.8.48): registrant-perspective copy, per-item NLA/backorder/excluded rows
- `src/components/cart-page/CartItemRow.jsx` — NLA/backorder visual indicators in delivery bar, 60-day gate (v1.0.8.48)
- `src/components/layout/SignInBanner.jsx` — completion-aware greeting, 30-day expiry gate (v1.0.8.50)
- `src/components/controls/ControlPanel.jsx` — registryCompletion setting
- `src/App.jsx` — auto sign-in for preset `registrant` field (3 entry paths) (v1.0.8.49)
