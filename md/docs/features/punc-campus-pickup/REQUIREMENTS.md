# PUNC (Pick Up Near Campus) — Requirements

## Overview
Pottery Barn Teen (PBT)-exclusive feature allowing college students to ship dorm items to a Williams-Sonoma, Inc. store near their campus for free pickup.

## Business Rules
- **PBT brand only** — no other WSI brand supports PUNC
- **Requires sign-in** — guest users see a "Sign Up" banner; clicking triggers sign-in flow first, then opens PUNC flyout after successful authentication
- **College search** — typeahead search across ~50 real US colleges (name, city, or state match)
- **Store mapping** — shows all WSI stores (any brand) within configurable radius (10/25/50 miles) of selected campus
- **Per-item choice** — student selects which items ship to campus store; digital items (eGift cards) and free swatches always ship/deliver normally
- **Pickup date required** — 3-90 days out, any day (unlike perishable CYODD which is route-restricted)
- **Pickup date adjustable in checkout** — CYODD calendar extended with `mode='punc'` to support PBT forest green styling and campus-specific copy
- **30-day hold** — store holds items for 30 days after arrival
- **Mutually exclusive** — PUNC, BOPIS, Ship to Store, White Glove, and Doorstep are mutually exclusive delivery methods per item

## Cart Page Integration
- **Sign-up banner** (not signed in): "SIGN UP TO PICK UP NEAR CAMPUS" with 3 bullet points, replaces SignInBanner for PBT
- **Enrolled banner** (signed in + college selected): "You're enrolled in **Pick Up Near Campus at [College]** / **Ship all eligible items** to your pick up location at [Store]."
- **Delivery group**: "Pick Up Near Campus" with GraduationCap icon, PBT forest green accent
- **Per-item delivery bar**: college name, store name, pickup date, "Change Campus / Store" and "Switch to Shipping" action links
- **Opt-in link**: "Pick Up Near Campus" with GraduationCap icon on regular shipping items (PBT only)

## Checkout Integration
- PUNC items grouped under "Pick Up Near Campus" delivery section
- CYODD calendar available for pickup date adjustment (mode='punc')
- Campus pickup date shown with GraduationCap icon and forest green styling

## Flyout (PuncPickerFlyout)
3-step right-sliding panel:
1. **College search** — typeahead input (2+ chars), dropdown with college name + city/state
2. **Store selection** — nearby stores sorted by distance, radius filter (10/25/50 mi), store cards with address and "Free Campus Pickup" CTA
3. **Pickup date** — calendar picker (3-90 days out), "Submit & Start Shopping" CTA

## Cart Builder Integration
- `punc` attribute in Delivery / Fulfillment section
- Eligible for PBT items only (gated by `brandId === 'pottery-barn-teen'`)
- Mutually exclusive with other delivery methods
- **Campus Move-In preset** in Events section — 13 items (11 PUNC-eligible, 1 eGift card, 1 free swatch)

## Control Panel
- Setting: `puncEnabled` (boolean, default: true) in Shopping Cart Features section
- Description: "Pick Up Near Campus — PBT-exclusive"

## Data Layer
- `colleges.js` — ~50 US colleges with lat/lng, searchColleges() typeahead, getStoresNearCampus() proximity search
- `stores.js` — getAllStores() cross-brand function, lat/lng on all stores, national stores near major campuses
- `deliveryTypes.js` — `punc` type definition with GraduationCap icon and forest green accent
