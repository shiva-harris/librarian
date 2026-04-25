# JIRA Register: Patina Checkout

> Feature: patina-checkout | Status: To Do | Tickets: 164
> Source: [REQUIREMENTS.md](REQUIREMENTS.md)
> Created: 2026-04-13 | Last updated: 2026-04-13

---

| Ticket | Title | Priority | Status |
|--------|-------|----------|--------|
| PATINA-001 | Brand theming engine: color, typography, logo, favicon per brand | P0 | Implemented (v0.9.99.38) |
| PATINA-002 | Brand feature flag system (BOPIS, WG, Gift Wrap, Monogram, Perishable) | P0 | Implemented (v0.9.99.38) |
| PATINA-003 | Site chrome adaptation: nav, footer, utility bar per brand | P0 | Implemented (v0.9.99.38) |
| PATINA-004 | Product catalog per brand with SKU resolution | P0 | Implemented (v0.9.99.38) |
| PATINA-005 | PB-specific styling exceptions (image ratio, lilac links) | P2 | Implemented (v0.9.99.38) |
| PATINA-006 | Holiday content participation rules per brand | P2 | Implemented (v0.9.99.38) |
| PATINA-007 | Guest checkout flow with inline forms | P0 | Implemented (v0.9.99.38) |
| PATINA-008 | Email/password sign-in with address book and saved payments | P0 | Implemented (v0.9.99.38) |
| PATINA-009 | Checkout sign-in gate (email lookup, sign-in, or continue as guest) | P0 | Implemented (v0.9.99.38) |
| PATINA-010 | Social sign-in integration (Google, Apple) | P1 | Implemented (v0.9.99.38) |
| PATINA-011 | Magic link / passwordless sign-in | P1 | Implemented (v0.9.99.38) |
| PATINA-012 | Forgot password flow (verification code + magic link) | P1 | Implemented (v0.9.99.38) |
| PATINA-013 | B2B account detection and tiered discount application | P1 | Implemented (v0.9.99.38) |
| PATINA-014 | B2B tax exemption by state | P2 | Implemented (v0.9.99.38) |
| PATINA-015 | Associate discount engine (40/20/20 tiers) | P1 | Implemented (v0.9.99.38) |
| PATINA-016 | Cart merge strategy (guest cart wins) | P0 | Implemented (v0.9.99.38) |
| PATINA-017 | Post-purchase account creation | P2 | Implemented (v0.9.99.38) |
| PATINA-018 | Design System token architecture (`createDS()`) | P0 | Implemented (v0.9.99.38) |
| PATINA-019 | Button token set (primary, secondary, outlined, dark, flyout) | P0 | Implemented (v0.9.99.38) |
| PATINA-020 | Card token set (base, summary, section, modal containers) | P0 | Implemented (v0.9.99.38) |
| PATINA-021 | Form token set (inline inputs, labels, selects, spacing) | P0 | Implemented (v0.9.99.38) |
| PATINA-022 | Typography token set (heading, subheading, body, label) | P0 | Implemented (v0.9.99.38) |
| PATINA-023 | Brand color integration with luminance-based text color | P0 | Implemented (v0.9.99.38) |
| PATINA-024 | Two-mode production styling engine (Today, Patina) | P1 | Implemented (v0.9.99.38) |
| PATINA-025 | Reduced motion / animation accessibility | P0 | Implemented (v0.9.99.38) |
| PATINA-026 | Cart state management (add, remove, update, quantity) | P0 | **Done** — fully implemented in `useCart` hook |
| PATINA-027 | Quantity stepper with limits (1-10) and real-time total update | P0 | **Done** — implemented in `CartItemRow.jsx` |
| PATINA-028 | Remove item with undo bar (8s auto-dismiss) | P0 | **Done** — implemented in `CartPage.jsx` + `CartItemRow.jsx` |
| PATINA-029 | Cart persistence (30-day cookie/localStorage) | P1 | **Not implemented** — requirement defined, not built |
| PATINA-030 | Gift indicator checkbox per item | P1 | **Done** — implemented in `CartItemRow.jsx` |
| PATINA-031 | Save for Later functionality | P1 | **Done** — implemented in `CartPage.jsx` + `App.jsx` |
| PATINA-032 | Cart sharing (copy link + email) | P2 | **Done** — implemented in `ShareCartModal.jsx` (v0.9.98.4) |
| PATINA-033 | Protection plan opt-in per eligible item | P1 | **Done** — implemented in `CartItemRow.jsx` |
| PATINA-034 | BOPIS store picker flyout with ZIP search | P1 | **Done** — implemented in `StorePickerFlyout.jsx` (lazy-loaded) |
| PATINA-035 | Scarcity/urgency badges (low stock, LTO, social proof) | P2 | **Done** — implemented in `CartItemRow.jsx` via item attributes |
| PATINA-036 | Order total ceiling validation ($99,999) | P1 | **Done** — implemented in `App.jsx` |
| PATINA-037 | Delivery group component with fixed display order | P0 | **Done** — implemented in `DeliveryGroup.jsx` + `deliveryTypes.js` |
| PATINA-038 | Cart item row layout (image, details, price, actions) | P0 | **Done** — implemented in `CartItemRow.jsx` |
| PATINA-039 | Delivery status bar with stock/date/social proof | P1 | **Done** — implemented as part of `CartItemRow.jsx` |
| PATINA-040 | Delivery consolidation logic (14-day window merge) | P2 | **Not implemented** — requirement defined, not built |
| PATINA-041 | Shimmer image loading placeholder | P2 | **Done** — implemented via CSS `.shimmer` class + `onLoad` fade-in |
| PATINA-042 | Item type registry with eligibility rules (40 types) | P0 | **Done** — fully defined in `itemTypes.js` + `eligibility.js` |
| PATINA-043 | eGift card item row with detail editor modal | P0 | **Done** — implemented in `CartItemRow.jsx` + `GiftCardModal.jsx` |
| PATINA-044 | Physical gift card item row | P1 | **Done** — implemented in `CartItemRow.jsx` |
| PATINA-045 | Free swatch item row and swatch-only checkout flow | P1 | **Done** — implemented in `CartItemRow.jsx` + `CartPage.jsx` |
| PATINA-046 | Donation item with custom amount | P2 | **Done** — implemented in `CartItemRow.jsx` + `CartOrderSummary.jsx` |
| PATINA-047 | Perishable food item with CYODD flag | P1 | **Done** — implemented in `itemTypes.js` + `CartItemRow.jsx` + `DeliveryDatePicker.jsx` |
| PATINA-048 | Personalized item row with monogram details display | P1 | **Done** — implemented in `CartItemRow.jsx` + `PersonalizationModal.jsx` |
| PATINA-049 | Delivery type mutual exclusivity enforcement | P0 | **Done** — implemented in `eligibility.js` |
| PATINA-050 | Order summary sidebar with real-time totals | P0 | To Do |
| PATINA-051 | Promo code input with validation and success/error states | P0 | To Do |
| PATINA-052 | 3rd-party payment provider buttons (Apple Pay, PayPal) | P1 | To Do |
| PATINA-053 | ZIP code change with shipping zone recalculation | P1 | To Do |
| PATINA-054 | Credit card promo tile (tier-aware) | P2 | To Do |
| PATINA-055 | Affirm financing banner | P2 | To Do |
| PATINA-056 | Save for Later state management (move to/from cart) | P1 | **Done** — implemented in `App.jsx` (React state) |
| PATINA-057 | SFL display component (carousel + list modes) | P2 | **Done** — implemented in `CartPage.jsx` (inline rendering) |
| PATINA-058 | SFL persistence and sign-in restore | P2 | **Done** — implemented in `App.jsx` sign-in handler |
| PATINA-059 | Empty cart layout with messaging and CTAs | P0 | **Done** — implemented in `CartPage.jsx` (empty cart branch) |
| PATINA-060 | Category grid component (brand-aware) | P1 | **Done** — implemented in `CategoryGrid.jsx` |
| PATINA-061 | Product recommendation carousels | P2 | **Done** — implemented in `ProductCarousel.jsx` |
| PATINA-062 | Empty/filled cart transition animation | P3 | **Not implemented** — instant switch, no animation |
| PATINA-063 | Checkout page two-column layout with sticky sidebar | P0 | Done (v0.9.30+) |
| PATINA-064 | Section ordering and brand theming | P0 | Done (v0.9.30+) |
| PATINA-065 | Leave checkout confirmation popover | P1 | Done (v0.9.30+) |
| PATINA-066 | Guest vs signed-in layout switching | P0 | Done (v0.9.30+) |
| PATINA-067 | Inline address form with state dropdown | P0 | Done (v0.9.30+) |
| PATINA-068 | Address book modal (100+ addresses, search, select) | P0 | Done (v0.9.30+) |
| PATINA-069 | Multi-ship per-item address assignment | P2 | Done (v0.9.50+) |
| PATINA-070 | Autocomplete address entry mode | P2 | Partial — UI shell implemented, no real geocoding |
| PATINA-071 | PO Box / AK/HI shipping restriction enforcement | P0 | Done (v0.9.50+) |
| PATINA-072 | Contextual phone collection (WG scheduling, SMS) | P1 | Done (v0.9.50+) |
| PATINA-073 | Inline payment form with card type auto-detection | P0 | Done (v0.9.30+) |
| PATINA-074 | Saved payment modal with card selection | P0 | Done (v0.9.30+) |
| PATINA-075 | Billing address same-as-shipping toggle | P0 | Done (v0.9.30+) |
| PATINA-076 | Split payment (2 cards with amount allocation) | P2 | Done (v0.9.99+) |
| PATINA-077 | Apple Pay integration | P1 | Partial — logo/button only, no native integration |
| PATINA-078 | PayPal integration | P1 | Partial — logo/button only, no PayPal SDK integration |
| PATINA-079 | Affirm BNPL integration (modal flow) | P1 | Partial — logo/button only, no Affirm SDK integration |
| PATINA-080 | $750+ financing choice card (earn vs 0% APR) | P2 | Done (v0.9.99+) |
| PATINA-081 | CBCC free shipping auto-detection (WS brand) | P2 | Done (v0.9.99+) |
| PATINA-082 | Delivery group display on checkout page | P0 | Done (v0.9.30+) |
| PATINA-083 | CYODD calendar picker (route-filtered, ZIP-dependent) | P1 | Done (v0.9.50+) |
| PATINA-084 | Shipping speed selector (Standard / Expedited / Express / Next-Day Rush) | P1 | Done (v0.9.99+) |
| PATINA-085 | Rush eligibility engine (all-or-nothing with item blockers) | P1 | Done (v0.9.99+) |
| PATINA-086 | Free swatch checkout flow (no payment, $0 order) | P1 | Done (v0.9.99+) |
| PATINA-087 | Gift options modal with per-item controls | P1 | Done (v0.9.50+) |
| PATINA-088 | Gift wrap pricing ($9.50/item) and eligibility enforcement | P1 | Done (v0.9.50+) |
| PATINA-089 | Gift message textarea with character limit | P1 | Done (v0.9.50+) |
| PATINA-090 | Gift email notification option | P2 | Done (v0.9.50+) |
| PATINA-091 | Promo code entry, validation, and display (cart + checkout) | P0 | Done (v0.9.30+) |
| PATINA-092 | Discount stacking engine (max 2 different award types) | P1 | Partial — single promo enforced, stacking rules not modeled |
| PATINA-093 | System-applied promo detection (card PAN, account status) | P1 | Done (v0.9.99+) |
| PATINA-094 | Gift card redemption (16-digit + PIN, balance application) | P1 | Done (v0.9.99+) |
| PATINA-095 | Reward certificate redemption (12-digit, no PIN) | P1 | Done (v0.9.99+) |
| PATINA-096 | Combined GC/RC limit enforcement (max 10) | P1 | Done (v0.9.99+) |
| PATINA-097 | Checkout order summary with all line items | P0 | To Do |
| PATINA-098 | Real-time summary update engine | P0 | To Do |
| PATINA-099 | Rush shipping breakout display | P1 | To Do |
| PATINA-100 | Gift card credit display (itemized + combined) | P1 | To Do |
| PATINA-101 | Associate/B2B discount line items | P1 | To Do |
| PATINA-102 | Place Order validation engine | P0 | To Do |
| PATINA-103 | Processing animation with auth simulation | P0 | To Do |
| PATINA-104 | Payment declined error flow | P0 | To Do |
| PATINA-105 | AVS mismatch error handling | P1 | To Do |
| PATINA-106 | Server error (500) recovery page | P1 | To Do |
| PATINA-107 | Swatch-only order submission flow | P1 | To Do |
| PATINA-108 | Confirmation page layout: order number, email, thank-you | P0 | To Do |
| PATINA-109 | Delivery-grouped item display with dates | P0 | To Do |
| PATINA-110 | Payment summary with masked card and rewards | P0 | To Do |
| PATINA-111 | Post-purchase account creation | P2 | To Do |
| PATINA-112 | Cross-sell recommendations | P2 | To Do |
| PATINA-113 | Print order details (print-optimized CSS) | P2 | To Do |
| PATINA-114 | Email preview modal | P3 | To Do |
| PATINA-115 | Pricing engine (effective price, discounts, line totals) | P0 | To Do |
| PATINA-116 | Price formatting rules ($.97 clearance, $.99 sale, FREE display) | P0 | To Do |
| PATINA-117 | Vertex tax integration (item-level, category-aware) | P0 | To Do |
| PATINA-118 | Cart totals calculator (subtotal, surcharges, tax, grand total) | P0 | To Do |
| PATINA-119 | Savings calculation and display | P1 | To Do |
| PATINA-120 | Personalization + gift wrap surcharge handling | P1 | To Do |
| PATINA-121 | Standard parcel tier calculation | P0 | To Do |
| PATINA-122 | White Glove flat rate by zone/threshold | P0 | To Do |
| PATINA-123 | Doorstep flat rate by zone/tier | P0 | To Do |
| PATINA-124 | ZIP-to-zone mapping engine | P0 | To Do |
| PATINA-125 | AK/HI surcharge | P1 | To Do |
| PATINA-126 | Next-day rush surcharge | P1 | To Do |
| PATINA-127 | CBCC free shipping auto-detection | P2 | To Do |
| PATINA-128 | Protection plan pricing engine (11% of effective price) | P1 | To Do |
| PATINA-129 | Protection plan eligibility by category + brand | P1 | To Do |
| PATINA-130 | Per-item opt-in checkbox in cart row | P1 | To Do |
| PATINA-131 | "What's covered" detail modal (category-specific) | P2 | To Do |
| PATINA-132 | B2B protection plan strip on sign-in | P1 | To Do |
| PATINA-133 | PersonalizationModal: 3-step editor | P1 | To Do |
| PATINA-134 | Design template system (8 fonts, character limits) | P1 | To Do |
| PATINA-135 | Brand-specific color palettes | P1 | To Do |
| PATINA-136 | Personalization details display (cart + checkout) | P1 | To Do |
| PATINA-137 | Non-returnable warning and delivery window extension | P1 | To Do |
| PATINA-138 | Flyout container: slide-in, blocking, non-dismissible | P0 | To Do |
| PATINA-139 | Availability state detection and grouping (NLA, backorder, partial) | P0 | To Do |
| PATINA-140 | Group summary screen | P0 | To Do |
| PATINA-141 | Item detail screen with alternatives | P0 | To Do |
| PATINA-142 | Resolution actions (remove, swap, keep, reserve partial) | P0 | To Do |
| PATINA-143 | Alternative product recommendation engine | P0 | To Do |
| PATINA-144 | Decision queue and atomic cart update | P0 | To Do |
| PATINA-145 | Toast confirmation system | P1 | To Do |
| PATINA-146 | Bulk actions (Remove All, Keep All) | P1 | To Do |
| PATINA-147 | Inventory reservation (20-minute hold) | P1 | To Do |
| PATINA-148 | Key Rewards tier detection and earn rate engine | P1 | To Do |
| PATINA-149 | Payment section tier badge | P2 | To Do |
| PATINA-150 | Sidebar promo tile (tier-aware messaging) | P2 | To Do |
| PATINA-151 | Silver enrollment flow (phone opt-in) | P1 | To Do |
| PATINA-152 | Confirmation page rewards summary | P2 | To Do |
| PATINA-153 | Focus trap hook (reusable) | P0 | To Do |
| PATINA-154 | Skip link + semantic landmarks | P0 | To Do |
| PATINA-155 | ARIA modal attributes on all dialogs/flyouts | P0 | To Do |
| PATINA-156 | Focus-visible outline + reduced motion CSS | P0 | To Do |
| PATINA-157 | Form accessibility audit (labels, aria-invalid, aria-required) | P1 | To Do |
| PATINA-158 | Live region audit (role=alert, role=status, aria-live) | P0 | To Do |
| PATINA-159 | Color contrast audit and hardening pass | P0 | To Do |
| PATINA-160 | Mobile-responsive cart layout (single column, stacked summary) | P0 | To Do |
| PATINA-161 | Mobile-responsive checkout layout | P0 | To Do |
| PATINA-162 | Mobile-responsive confirmation layout | P0 | To Do |
| PATINA-163 | Tablet breakpoint adjustments | P1 | To Do |
| PATINA-164 | Touch target audit (44x44px minimum) | P0 | To Do |

---

## Summary

| Priority | Count |
|----------|-------|
| P0 | 70 |
| P1 | 64 |
| P2 | 28 |
| P3 | 2 |

| Status | Count |
|--------|-------|
| To Do | 74 |
| **Done** — fully defined in `itemTypes.js` + `eligibility.js` | 1 |
| **Done** — fully implemented in `useCart` hook | 1 |
| **Done** — implemented as part of `CartItemRow.jsx` | 1 |
| **Done** — implemented in `App.jsx` | 1 |
| **Done** — implemented in `App.jsx` (React state) | 1 |
| **Done** — implemented in `App.jsx` sign-in handler | 1 |
| **Done** — implemented in `CartItemRow.jsx` | 5 |
| **Done** — implemented in `CartItemRow.jsx` + `CartOrderSummary.jsx` | 1 |
| **Done** — implemented in `CartItemRow.jsx` + `CartPage.jsx` | 1 |
| **Done** — implemented in `CartItemRow.jsx` + `GiftCardModal.jsx` | 1 |
| **Done** — implemented in `CartItemRow.jsx` + `PersonalizationModal.jsx` | 1 |
| **Done** — implemented in `CartItemRow.jsx` via item attributes | 1 |
| **Done** — implemented in `CartPage.jsx` (empty cart branch) | 1 |
| **Done** — implemented in `CartPage.jsx` (inline rendering) | 1 |
| **Done** — implemented in `CartPage.jsx` + `App.jsx` | 1 |
| **Done** — implemented in `CartPage.jsx` + `CartItemRow.jsx` | 1 |
| **Done** — implemented in `CategoryGrid.jsx` | 1 |
| **Done** — implemented in `DeliveryGroup.jsx` + `deliveryTypes.js` | 1 |
| **Done** — implemented in `ProductCarousel.jsx` | 1 |
| **Done** — implemented in `ShareCartModal.jsx` (v0.9.98.4) | 1 |
| **Done** — implemented in `StorePickerFlyout.jsx` (lazy-loaded) | 1 |
| **Done** — implemented in `eligibility.js` | 1 |
| **Done** — implemented in `itemTypes.js` + `CartItemRow.jsx` + `DeliveryDatePicker.jsx` | 1 |
| **Done** — implemented via CSS `.shimmer` class + `onLoad` fade-in | 1 |
| **Not implemented** — instant switch, no animation | 1 |
| **Not implemented** — requirement defined, not built | 2 |
| Done (v0.9.30+) | 11 |
| Done (v0.9.50+) | 8 |
| Done (v0.9.99+) | 10 |
| Implemented (v0.9.99.38) | 25 |
| Partial — UI shell implemented, no real geocoding | 1 |
| Partial — logo/button only, no Affirm SDK integration | 1 |
| Partial — logo/button only, no PayPal SDK integration | 1 |
| Partial — logo/button only, no native integration | 1 |
| Partial — single promo enforced, stacking rules not modeled | 1 |

---

*Synced from ticket files. Run `node docs/tools/sync-jira-register.cjs --feature patina-checkout` to regenerate.*
