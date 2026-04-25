# PATINA-101: Associate/B2B Discount Line Items


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-101 |
| **Title** | Associate/B2B discount line items |
| **Epic / Theme** | Order Summary (Checkout) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Display associate discount and B2B tier discount as separate line items in the checkout
order summary, with inline icons (Patina only).

### Source Requirements
- REQ-CHKSUM-009: Associate discount as own line item
- REQ-CHKSUM-010: B2B tier discount as own line item

## Acceptance Criteria

- [x] Associate discount: UserCheck icon + "Associate Discount ... -$XX.XX"
- [x] B2B discount: Building2 icon + "Business discount applied ... -$XX.XX"
- [x] Only one type shown (associate or B2B, never both)
- [x] Discount amount calculated correctly per account tier
- [x] Line hidden for regular/guest accounts
- [x] Icons hidden in Today mode (text-only)
- [x] Patina mode uses stone-700 text color for discount lines

## Dependencies

- [PATINA-097](../orderSummaryCheckout/PATINA-097-checkout-order-summary.md) — Checkout summary
- [PATINA-013](../identityAuth/PATINA-013-b2b-account-detection.md) — B2B detection
- [PATINA-015](../identityAuth/PATINA-015-associate-discount.md) — Associate discount

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |
| `summary.freeShipping` | summary |
| `summary.regularPrice` | summary |
| `summary.yourSavings` | summary |
| `summary.shippingProcessing` | summary |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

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

- `getTierDiscount()` from `src/data/b2bAccounts.js` for B2B discount rate
- `getAssociateDiscountRate()` from `src/data/associateAccounts.js` for associate rate
- Both computed as `subtotalAfterPromo * discountRate`
