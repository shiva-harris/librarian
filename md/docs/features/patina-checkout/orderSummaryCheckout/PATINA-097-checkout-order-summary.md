# PATINA-097: Checkout Order Summary


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-097 |
| **Title** | Checkout order summary with all line items |
| **Epic / Theme** | Order Summary (Checkout) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Sticky checkout sidebar with: items count, discounts, promo discount, B2B/associate
discount, shipping & processing, rush surcharge, AK/HI surcharge, tax (with B2B
exemption), gift card/reward cert credits, grand total, split payment breakdown,
savings, round-up donation nudge, and "PLACE YOUR ORDER" CTA.

### Dark Mode
Trust micro-badges (Secure / Protected / Privacy) use muted warm text in dark mode.
Round-up donation heart icon uses `adaptedBrandColor`. Help text uses warm gray.

### Source Requirements
- REQ-CHKSUM-001: Sticky sidebar with full financial breakdown
- REQ-CHKSUM-002: "Place Your Order" CTA

## Acceptance Criteria

- [x] Sticky sidebar (`md:sticky md:top-20`) with all line items
- [x] Items count, full-price total, discounts (red), promo discount
- [x] B2B business discount and associate discount as separate lines
- [x] Shipping & processing (with CBCC free shipping strikethrough)
- [x] Rush surcharge as sub-line in amber when next-day selected
- [x] AK/HI surcharge as separate line ($25.00)
- [x] Tax with B2B exemption option (clickable "Apply tax exemption" button)
- [x] Gift card / reward certificate credits (itemized or combined, masked numbers)
- [x] Grand total (`font-bold text-lg`, `border-top` separator)
- [x] Split payment card breakdown below total (two card lines with amounts)
- [x] Savings line (red, shown when > $0)
- [x] Round-up donation nudge with "Add $X.XX" / "No thanks" buttons
- [x] "PLACE YOUR ORDER" primary CTA (brand ctaColor, uppercase)
- [x] Trust micro-badges: Secure / Protected / Privacy (Patina only)
- [x] Express checkout buttons (Apple Pay, PayPal) — toggle via `expressCheckout` setting
- [x] Today: collapsible "Your Order (X items)" thumbnail list
- [x] Credit card promo tile below sidebar (tier-aware, 3 variants)
- [x] Help text: "Need help with your order? Call 877-812-4235"
- [x] Legal text at top: Privacy Policy and Terms of Use links

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout
- [PATINA-118](../pricingTax/PATINA-118-cart-totals-calculator.md) — Cart totals calculator

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `expressCheckout` | boolean | `false` | Show Apple Pay and PayPal third-party payment buttons in the order summary sidebar. |
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `modal.legal.terms` | modal |
| `modal.legal.privacy` | modal |
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `MODAL-LEGAL-TERMS` | Terms & Conditions legal modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Order summary sidebar inherits dark mode from CheckoutPage — `isDark` flag gates all color adaptations.
- Summary cards use `DS.card.base` → #242120 background in dark mode.
- Subtotal, shipping, and tax lines use `isDark` conditional text: #f5f0eb (dark) vs #1f2937 (light).
- Order total box uses `adaptedCtaColor` background with warm borders (#3a3533) in dark mode.

## Mobile Notes

- Order summary moves from right sidebar to below main content on mobile via container `order:` property.
- Width changes from `flex-1` / `300px` (desktop) to `100% !important` (mobile).
- Sticky position removed on mobile: `position: static !important`.
- Padding reduces from `p-6`/`p-7` to `p-4` on mobile.

## Technical Notes

- Rendered inline in `CheckoutPage.jsx` (right column)
- Split payment breakdown uses `getCard()` for saved cards, guest card type for inline forms
- Gift card credit proportionally allocated between GC and RC when mixed
