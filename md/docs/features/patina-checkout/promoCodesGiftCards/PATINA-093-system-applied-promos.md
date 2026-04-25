# PATINA-093: System-Applied Promo Detection


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-093 |
| **Title** | System-applied promo detection (card PAN, account status) |
| **Epic / Theme** | Promo Codes & Gift Cards |
| **Priority** | P1 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Automatically detect and apply promos based on payment card type (CBCC detection) or
account status (B2B tier, associate discount). These are invisible to the customer as
promo codes — they appear as separate discount lines in the order summary.

### Source Requirements
- REQ-PROMO-002: System-applied promos from card detection, account status

## Acceptance Criteria

- [x] CBCC detection: `isCbccFreeShippingEligible()` — free parcel shipping at WS brand
- [x] B2B tier discount: `getTierDiscount()` — auto-applied percentage based on account tier
- [x] Associate discount: `getAssociateDiscountRate()` — 40% standard, 20% electrics, 20% sale items
- [x] System promos applied automatically without customer input
- [x] No promo code pill displayed for system promos (separate line items in summary)
- [x] B2B and associate discounts are mutually exclusive personas
- [x] System promos coexist with customer-entered promo code

## Dark Mode

- Discount line items in order summary inherit dark mode text colors.

## Font Scale

- Discount amounts use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-091](../promoCodesGiftCards/PATINA-091-promo-code-engine.md) — Promo engine
- [PATINA-148](../loyaltyProgram/PATINA-148-key-rewards-engine.md) — Key Rewards

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Promo input field uses `isDark` conditional: background #1e1b18 with border #3a3533 in dark mode.
- Applied promo badges use dark background (#2e2a27) with warm text (#f5f0eb) in dark mode.
- Gift card balance display uses gold styling: `isDark ? 'text-amber-400' : 'text-amber-600'`.
- Savings text adapts for visibility on dark surfaces.

## Mobile Notes

- Promo input and Apply button stack vertically on mobile; side-by-side on desktop.
- Applied promo badges wrap to multiple rows on mobile due to narrow viewport.
- Gift card entry tabs go full-width stacked on mobile vs horizontal tabs on desktop.

## Technical Notes

- CBCC free shipping: `isCbccFreeShippingEligible()` in `src/data/paymentCards.js`
- B2B discount: `getTierDiscount()` in `src/data/b2bAccounts.js` — returns `{ discount }` rate
- Associate discount: `getAssociateDiscountRate()` in `src/data/associateAccounts.js`
- Discount order in CheckoutPage: sale prices -> promo code -> B2B tier -> associate
- `subtotalAfterPromo = subtotal - promoDiscount - b2bDiscount - associateDiscount`
