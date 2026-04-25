# Registry Completion Checkout
## Feature Requirements

> Last updated: v1.0.8.52 (reflects shipped implementation)

---

## Overview

After a registry event passes, registrants become eligible to purchase their remaining unfulfilled items at a 15% discount — the Registry Completion Discount. This feature makes that flow demable in Patina as a distinct, persona-driven checkout experience.

The registrant is not a special customer class. They are a regular WSI customer who also has a registry. The checkout is standard; what changes is the context, the cart contents, a pre-checkout availability review step, a named discount line item, and confirmation copy that acknowledges the registry milestone.

---

## Personas

All 20 registrant personas are eligible. Primary demo persona: **Nadia & Graham** (wedding, PB, `nadia.graham@example.com`). Secondary: **Philip Calloway** (retirement, WS), **Nicole & Tomas** (baby shower twins, PBK).

The persona is signed in as a regular customer. The registry context is layered on top — it does not replace their identity or their account history.

**Auto sign-in:** The `registryCompletion` preset carries a `registrant` field (`{ email, firstName, lastName }`). When the preset loads — via the Cart Builder, the URL param `?preset=registryCompletion`, or the dev API — App.jsx reads the `registrant` field and signs in automatically. Registry completion only works for a signed-in registrant; a demo that loads this cart in guest mode is demonstrating a broken feature.

**Co-registrant access:** Either the primary registrant or the co-registrant can sign in and be eligible for the completion discount. Both share a single registry — whichever email is used, if the registry is tied to that account, the discount applies. There is no "primary only" gate.

---

## Entry Conditions

The completion discount activates when all of the following are true (per `isCompletionEligible()` in `roomPresets.js`):

- The brand is registry-eligible: PB, PBK, PBT, WS, WE
- The registrant's event date has passed (or is within the PBK pre-event window of 60 days)
- The registry is at least 30 days old (anti-fraud)
- Gift-givers have purchased at least $100 from the registry
- The current date falls within the 180-day post-event eligibility window

The discount can be used as many times as the registrant wants during the eligibility window — it is not a one-time use. Each transaction that qualifies gets the 15% applied.

---

## Pre-Checkout: Registry Availability Review (Shipped as RegistryCompletionBanner)

The availability review step was implemented as `RegistryCompletionBanner.jsx` — a dedicated component that renders in Patina mode above the cart items when `registryCompletion === 'eligible'`.

**Trigger:** `DS.isPatina && registryCompletion === 'eligible' && registryItems.length > 0`

**Behavior (shipped):**
- The banner opens with the section header "YOUR WEDDING REGISTRY" (or the appropriate occasion word from `registryOccasion`), the discount confirmation "15% registry discount applied," and the expiry date.
- Each item that is NLA or backordered (60+ day gate — see below) is listed by name with a 48px product thumbnail.
  - NLA: "No longer available — this item won't ship with your order."
  - Backorder with date: "Ships around [Month Year] when restocked. Your 15% discount applies when it ships."
  - Backorder without date: "Backordered — ships when restocked. Your 15% discount applies when it ships."
- Items excluded from the discount (lighting, kitchen electrics, perishables, clearance, gift cards) are counted and shown as a footnote: "N item(s) ship at standard pricing." A "What's excluded?" info button opens an inline tooltip with the full exclusion list.
- If no items are affected (no NLA, no backorder, no excluded), the banner still renders — it still confirms the discount and the expiry date. The availability section is simply omitted.

**Backorder 60-day gate:** CartItemRow only surfaces the amber "Backordered" status in the delivery bar if `backorderDaysOut >= 60` (based on `attributes.backorderDate`). Items restocking sooner are treated as in-stock with a later delivery window — no special status shown. This same gate applies to the banner's backorder row: if `backorderDate` is missing, `backorderDaysOut` defaults to 0 and the item is not shown as backorder.

**Excluded item filtering:** `i.attributes?.completionExcluded && !i.attributes?.nla` — NLA items are excluded from the excluded-items count because they are already surfaced by the NLA row. An item cannot logically be both NLA and excluded-from-discount in the same UI moment.

**NLA visual status in CartItemRow:** Completion items that are NLA get a red ✕ indicator in the delivery bar (alongside the item name in the row), making the unavailability visible at a glance without requiring the registrant to read the banner first.

**Why this approach:** By the time a registrant lands on their cart, inventory state is already known. Surfacing unavailability at the cart — with no time pressure — is meaningfully better than surfacing it mid-checkout via the NLA flyout. The flyout remains as a fallback for anything that changes between cart and checkout.

---

## Cart Behavior

- Cart is pre-loaded with the registrant's unfulfilled registry items via the `registryCompletion` preset in `roomPresets.js`
- The `RegistryCompletionBanner` (described above) replaces the old "Completing X's registry" copy — the banner speaks directly to the registrant ("YOUR WEDDING REGISTRY"), not about them
- Items are visually tagged as registry items (existing registry badge/ribbon system, `registryDisplay: 'badge'` set by the preset's `settingsOverride`)
- The 15% discount is applied to all eligible items and displayed as a named line item in the order summary: **"Registry Completion Discount (15%)"** — not a silent price reduction
- The discount applies to each eligible item individually; ineligible item types are marked with `completionExcluded: true` and shown as a separate footnote in the banner
- The `SignInBanner` shows a completion-aware greeting when the registrant is signed in and `registryCompletion === 'eligible'`: "Welcome back, Nadia — your 15% registry discount is applied and ready to go."

---

## Checkout Behavior

Standard checkout flow. The following are different:

- **Proceed to Checkout CTA:** "Complete Your Registry" instead of "Proceed to Checkout"
- **Sign-in gate:** If the registrant is not yet signed in, the gate acknowledges the context: "Sign in to apply your registry completion discount"
- **Order summary:** Discount line item persists through all checkout steps, labeled clearly
- **Promo code field:** Locked to "Registry Completion Discount — 15% applied" (same pattern as associate discount). A registrant cannot stack a promo code on top of the completion discount.

---

## Confirmation Behavior

- Confirmation heading reflects partial vs. full completion:
  - **Partial:** "Your registry is coming together." (they have items remaining)
  - **Full:** "Your registry is complete." (all items purchased across all transactions)
- A link or button takes the registrant back to their registry: "View your registry" — shown below the order summary regardless of partial vs. full state
- The eligibility end date is shown so the registrant knows their window: "Your completion discount is valid until [date]"
- The remaining unfulfilled item count is **not** shown on the confirmation page — that level of detail belongs on the registry itself, not in the confirmation context

---

## Business Rules

- **Discount rate:** 15% — uniform across all eligible brands
- **Eligible brands:** PB, PBK, PBT, WS, WE (not MG, RJ, GR, Dormify)
- **Eligibility window:** Event date through 180 days after (PBK: 60 days before event through 180 days after)
- **Minimum gift-giver spend:** $100 purchased by others before discount activates
- **Minimum registry age:** 30 days (anti-fraud)
- **Multi-use:** The discount applies to every qualifying transaction during the eligibility window — not one-time use
- **Item exclusions:** Not all items are eligible. Standard WSI discount exclusions apply — certain categories, brands, or product types may be excluded per standard promotional policy. The demo preset will include at least one excluded item to make this visible.
- **Stackability:** Cannot stack with promo codes. Can stack with sale prices (discount applies to the sale price)
- **Associate discount:** If the registrant is also a WSI associate, associate discount takes precedence (it's higher). Registry completion discount does not apply to associates.
- **Brand switching:** If the registrant switches brands mid-session, the cart empties — consistent with existing cart behavior. The completion context is brand-specific and does not transfer.

---

## Out of Scope

- Building or managing a registry (pre-checkout, different product)
- The gift-giver experience (already covered by existing registry display modes + Ryan Kimura persona)
- International registry completion
- Registry transfers or joint registries
- Returns of registry completion purchases

---

## Room Preset

**"Complete the Registry"** lives in the Events section of the Cart Builder (preset ID: `registryCompletion`). Pre-loads Nadia & Graham's 14 unfulfilled PB registry items with:
- 11 standard eligible items (get 15% `completionDiscount` stamped by `buildPresetCart`)
- 1 NLA item (demonstrates the availability review)
- 1 backorder item (demonstrates the lead-time reassurance copy)
- 1 excluded item (lamp — demonstrates the exclusions footnote)
- `settingsOverride: { registryCompletion: 'eligible', registryCompletionContext: true, registryDisplay: 'badge' }`
- `registrant: { email: 'nadia.graham@example.com', firstName: 'Nadia', lastName: 'Graham' }` — triggers auto sign-in on load

---

## Files (v1.0.8.48–v1.0.8.52)

- `src/components/cart-page/RegistryCompletionBanner.jsx` — Full rewrite: registrant-perspective copy, per-item NLA/backorder/excluded rows, occasion-aware section label
- `src/components/cart-page/CartItemRow.jsx` — NLA (red ✕) and backorder (amber ◷) status indicators in delivery bar for completion items; 60-day backorder gate
- `src/utils/formatting.js` — New `formatBackorderDate(isoDate)` export
- `src/components/layout/SignInBanner.jsx` — Completion-aware greeting; 30-day expiry gate for expired state
- `src/data/roomPresets.js` — `registrant` field on `registryCompletion` preset
- `src/App.jsx` — Auto sign-in when preset has `registrant` field (3 entry paths: Cart Builder, URL param, dev API)

---

## Resolved Design Decisions

1. **Availability review step format:** Inline cart section (RegistryCompletionBanner) — keeps the customer in context, no modal overhead.
2. **Simulating fulfilled vs. remaining items:** Hardcode the unfulfilled set in the preset. Purchased items simply aren't in the cart.
3. **Partial vs. full completion:** Control Panel toggle (`registryFullyCompleted`) switches the confirmation page between partial and full states.
4. **Co-registrant access:** Either registrant email is eligible — both share the same registry and the same discount.
5. **Item exclusions:** Standard WSI exclusions apply. The preset includes one excluded item (lamp). Exclusions are surfaced in the banner before checkout.
6. **Confirmation remaining items:** Link/button back to the registry, not an item list. Count or breakdown belongs on the registry page.
7. **Brand switching:** Cart empties. Accepted tradeoff — consistent with existing cart behavior.
8. **"Never say backordered" rule:** The word "backordered" never appears in narrative customer-facing copy. CartItemRow shows amber ◷ "Backordered" as a status indicator label (not narrative copy); the banner says "Ships around [Month] when restocked. Your 15% discount applies when it ships." See BUSINESS-RULES.md — Backorder / XBO section, "customer-facing copy" rule.
