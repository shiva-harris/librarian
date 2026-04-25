# Memphis DC Pickup — Requirements


> Created: 2026-03-26 | Last updated: 2026-03-29 | v1.0.7.5

> **Status:** Planning · **Feature ID:** MEMPHIS-001 through MEMPHIS-012
> **Depends on:** Associate ordering (§18 in BUSINESS-RULES.md)

---

## Background

Williams-Sonoma operates a major distribution center in Memphis, TN — the company's
primary DC. Associates who work at or near this facility can opt to have their online
orders shipped to the DC for pickup, rather than to their home address. This is a
convenience feature: the DC is already their workplace, and shipping to a Memphis ZIP
may be cheaper than shipping to a more remote home address.

### How it works in production

1. Associate signs in to the **Associate Order Site (AOS)** — an intranet-only portal
   that applies the associate discount automatically to the session.
2. AOS requires network access (on-site or VPN). No public internet access.
3. At the shipping address step, eligible associates see a checkbox: **"Pick up at
   Memphis Distribution Center"** (exact copy TBD — waiting on production screenshot).
4. Checking the box overrides the shipping address to the DC address. Shipping is
   calculated normally for ZIP 38118 — no special rate, just whatever Memphis costs.
5. The DC address is stored as an application config in the ecommerce platform's
   database. For Patina, it's hardcoded.
6. Eligibility is determined by an LDAP lookup at sign-in time. HR configures which
   associates are Memphis-eligible based on their work location.

### Population

Estimated 3,000–5,000 eligible associates. It's a popular program among DC and
nearby office staff.

---

## Requirements

### MEMPHIS-001: Associate Account Flag

Add a `memphisDcEligible` boolean to associate account records. When `true`, the
Memphis DC pickup option appears during checkout. When `false` or absent, the
option is hidden.

**Acceptance criteria:**
- `associateAccounts.js` supports the new flag
- At least one test associate has `memphisDcEligible: true`
- Non-Memphis associates see no change to their checkout flow

### MEMPHIS-002: New Persona — Memphis Associate

Create a new associate persona who works at the Memphis DC. This persona should:
- Have a `@wsi.com` email address
- Be flagged as `memphisDcEligible: true`
- Have a backstory tied to the Memphis DC
- Be documented in `PERSONAS.md` with headshot, email, and test scenarios
- Have a Memphis-area home address in the address book

**Proposed persona:** Marcus Williams — warehouse operations lead at the Memphis DC.
See implementation notes below.

### MEMPHIS-003: Checkout UI — Pickup Checkbox

On the shipping address step in checkout, display a checkbox for eligible associates:

- **Visibility:** Only when ALL of these are true:
  - Signed-in as an associate (`@wsi.com` domain)
  - Associate account has `memphisDcEligible: true`
  - Cart contains NO White Glove delivery items
  - Memphis DC Pickup feature toggle is ON
- **Position:** **Above the shipping address card** — the first element in the
  Shipping section. This lets the associate skip the address entirely by checking
  the box. Production renders it inside a light gray card with the checkbox on the
  left and the two lines of copy on the right.
- **Behavior:** Checking the box replaces the shipping address with the DC address.
  Unchecking restores the previous address.
- **Copy (Today):** Matches production exactly:
  - Label: **"Pick up at the MEMPHIS Distribution Center"** (MEMPHIS in caps)
  - Subtitle: **"Items shipped directly from manufacturer cannot be picked up at the distribution center"**
- **Copy (Patina/Atelier):** Uses `getPatinaCopy()` with key `memphisDcPickup`

### MEMPHIS-004: DC Address

The Memphis DC address is hardcoded:

```
Williams-Sonoma Distribution Center
4637 Sonoma Cove
Memphis, TN 38118
```

This address is used whenever Memphis DC pickup is selected. It replaces the
shipping address for the entire order.

### MEMPHIS-005: Order-Level Scope

Memphis DC pickup is an **order-level** choice. When selected:
- ALL eligible items ship to the DC. No per-item splitting.
- Multi-ship is disabled (the multi-ship panel hides or is unavailable).
- The shipping address card shows the DC address for the entire order.

If the user unchecks the Memphis DC option, multi-ship becomes available again
and the previous address is restored.

### MEMPHIS-006: Item Restrictions

The production subtitle says it clearly: **"Items shipped directly from manufacturer
cannot be picked up at the distribution center."** The restriction is about
fulfillment source, not size — items that drop-ship from a manufacturer never pass
through the Memphis DC, so they can't be picked up there.

| Delivery Type | Memphis DC Eligible? | Notes |
|--------------|---------------------|-------|
| Standard Parcel (Ship to Home) | ⚠️ Depends | Only if fulfilled from the Memphis DC — see source DC rule below |
| Perishable / Food | ⚠️ Depends | Only if fulfilled from the Memphis DC |
| Backorder | ⚠️ Depends | Only if fulfilled from the Memphis DC when available |
| White Glove | ❌ No | Manufacturer-direct / too large |
| Doorstep Delivery | ❌ No | Manufacturer-direct |
| BOPIS | N/A | Already a pickup flow |

**Source DC rule:** The true eligibility criterion is **fulfillment source**, not delivery
type. An item is only eligible for Memphis DC Pickup if it ships from the Memphis DC.
Items fulfilled from other distribution centers (e.g., Arizona DC, California DC) are
not eligible — even if they are standard parcel. The item never passes through Memphis,
so it cannot be picked up there.

**Cart-level rule:** If ANY item in the cart is manufacturer-direct (White Glove
or Doorstep delivery), the Memphis DC pickup checkbox is still visible but those
items are called out as ineligible. For Patina v1, we simplify: if the cart
contains any WG or Doorstep items, the checkbox does not appear.

> **⚠️ Known production gap:** The current production logic only checks delivery type
> (WG / Doorstep) as a proxy for eligibility. It does **not** verify which DC an item
> ships from. This allows associates to select Memphis DC Pickup for items fulfilled from
> non-Memphis DCs. Those items appear routed to Memphis but never arrive — they get "lost"
> with no notification to the associate. A per-SKU fulfillment source check is needed at
> the eligibility evaluation step. This is a high-priority fix.

### MEMPHIS-007: Shipping Cost Calculation

**Shipping is free** when Memphis DC Pickup is selected. Associates picking up at the
DC are not charged any shipping or processing fees. This applies to the entire order
(Memphis DC Pickup is order-level, so all eligible items ship free to the DC).

### MEMPHIS-008: Gift Options

Gift options (gift message, gift wrap) remain available on Memphis DC pickup orders.
An associate might buy a gift and pick it up at work — the gift treatment is for
the recipient, not the delivery location.

### MEMPHIS-009: Order Confirmation

Production shows the DC address as the shipping address with no special pickup
messaging. Patina improves on this:

- **Today:** Shows the DC address as the shipping destination (matches
  production behavior — no special callout)
- **Patina/Atelier:** Adds a "Pick up at Memphis Distribution Center" label
  above the address, plus pickup instructions (hours, dock location, what to
  bring). This is a Patina enhancement — the kind of confidence-building detail
  that production should add but hasn't yet.
- Standard delivery estimate applies (no same-day promise)
- Order tracking shows "Delivered" when the order arrives at the DC

### MEMPHIS-010: Control Panel Toggle

| Setting | Key | Default | Type |
|---------|-----|---------|------|
| Memphis DC Pickup | `memphisDcPickup` | `false` | boolean |

Default OFF because the feature only applies to a specific associate persona.
When ON and the active account is a Memphis-eligible associate, the checkout
checkbox appears.

### MEMPHIS-011: Interaction with Other Features

| Feature | Interaction |
|---------|------------|
| Multi-ship | **Removed** when Memphis DC is selected — production hides the "Ship to multiple addresses" option entirely when the DC checkbox is checked. Not just disabled — gone. |
| BOPIS | **Independent** — BOPIS is store pickup, Memphis DC is warehouse pickup |
| Rush/Express shipping | **Available** — can rush-ship to the DC |
| Split payment | **No interaction** — works normally |
| Address verification (AVS) | **Skipped** for the DC address (it's a known-good address) |
| Address book modal | **Hidden** when Memphis DC is checked (address is locked to DC) |

**Patina enhancement opportunity:** In Today, multi-ship simply disappears
(matches production). In Patina/Atelier, we could handle this more gracefully —
perhaps a subtle disabled state with a tooltip explaining why ("Multi-ship is not
available for DC pickup orders"), or an animated transition that collapses the option
with a brief explanation. This is the kind of micro-interaction where Patina can
show what "better" looks like versus production's silent removal.

### MEMPHIS-012: Patina Copy Keys

New `patinaCopy.js` keys needed:

| Key | Default (Today) | Purpose |
|-----|-------------------------|---------|
| `memphisDcPickupLabel` | "Pick up at the MEMPHIS Distribution Center" | Checkbox label |
| `memphisDcPickupDescription` | "Items shipped directly from manufacturer cannot be picked up at the distribution center" | Subtitle/helper text |
| `memphisDcConfirmationHeading` | *(none in CD — just shows address)* | Confirmation page heading (Patina/Atelier only) |
| `memphisDcConfirmationInstructions` | *(none in CD)* | Pickup instructions (Patina/Atelier only) |

Each Atelier patina will provide its own version of these strings through
`getPatinaCopy()`.

---

## New Persona: Marcus Williams

**Name:** Marcus Williams
**Email:** `marcus@wsi.com`
**Employee ID:** WSI-58234
**Location:** Memphis Distribution Center
**Role:** Warehouse Operations Lead

**Backstory:** Marcus is a 41-year-old operations lead at the Memphis DC who's been
with WSI for 12 years. He started on the warehouse floor pulling orders and worked
his way up to managing a team of 30. He knows every aisle, every staging area, and
exactly which dock door his own orders come off. He buys something from the brands
every couple of months — usually kitchen gear from WS or a gift from Mark & Graham
— and always ships to the DC because he's there five days a week anyway. His wife
jokes that half their kitchen came off the Memphis conveyor belt.

He's the person who notices when the shipping estimate says "5-7 business days" for
an order shipping to his own warehouse. He's practical, no-nonsense, and tests the
happy path for Memphis DC pickup: associate sign-in → shop → checkout → ship to DC.

**Test scenarios:**
- Memphis DC pickup checkbox visibility and behavior
- Shipping cost calculation to ZIP 38118
- Order confirmation with DC pickup messaging
- Cart with mixed WG + parcel items (checkbox should hide)
- Associate discount + Memphis DC pickup combined

**Home address:** 2847 Walnut Grove Rd, Memphis, TN 38111
(Used when Memphis DC pickup is unchecked — his actual home address)

---

## Files to Create/Modify

| File | Change |
|------|--------|
| `src/data/associateAccounts.js` | Add `memphisDcEligible` flag, add Marcus Williams |
| `docs/ux/PERSONAS.md` | Add Marcus Williams persona |
| `src/components/checkout/CheckoutPage.jsx` | Memphis DC pickup checkbox |
| `src/components/checkout/ConfirmationPage.jsx` | DC pickup confirmation display |
| `src/furniture/FurnitureCheckoutPage.jsx` | Memphis DC pickup (if applicable) |
| `src/furniture/FurnitureConfirmationPage.jsx` | DC pickup confirmation |
| `src/data/patinaCopy.js` | New copy keys for all patinas |
| `src/utils/constants.js` | DC address constant |
| `docs/reference/BUSINESS-RULES.md` | §18 update + new §24.1 or similar |
| `CONTROL-PANEL.md` | Document new toggle |
| `USER-GUIDE.md` | Document feature |
| `CHANGELOG.md` | Version entry |

---

## Resolved Questions

1. ✅ **Production copy** — "Pick up at the MEMPHIS Distribution Center" + manufacturer subtitle
2. ✅ **Doorstep Delivery** — No. Manufacturer-direct items are excluded.
3. ✅ **Pickup instructions** — Production has none. Patina adds them as a Patina enhancement.
4. ✅ **Multiple DCs** — Memphis is the only DC with this program currently.
5. ✅ **Order tracking** — Shows "Delivered" when the order arrives at the DC.

## Open Questions

*(None remaining — all resolved.)*
