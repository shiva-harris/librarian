# PATINA-015: Associate Discount Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-015 |
| **Title** | Associate discount engine (40/20/20 tiers) |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Implemented (v0.9.99.38) |

## Description

WSI associates (employees) receive tiered discounts: 40% on standard merchandise, 20% on
electrics (WS brand), and 20% on sale/clearance items. The discount appears as a separate
line item in the order summary. Associate discount cannot stack with promo codes.

### Source Requirements
- REQ-AUTH-009: Associate (employee) account with tiered discount (40% standard, 20% electrics/sale)

## Acceptance Criteria

- [x] Associate accounts identified on sign-in via `@wsi.com` email domain
- [x] 40% discount on regular-priced merchandise (`ASSOCIATE_DISCOUNT_RATES.standard`)
- [x] 20% discount on electrics (`ASSOCIATE_DISCOUNT_RATES.electrics`)
- [x] 20% discount on sale/clearance items (`ASSOCIATE_DISCOUNT_RATES.saleItems`)
- [x] Discount displayed as "Associate Discount" line in order summary
- [x] Promo code field locked for associate accounts (cannot stack)
- [x] Discount calculated correctly across mixed cart (regular + sale + electrics)

## Dark Mode Considerations

- Associate discount line in order summary adapts to dark mode text colors
- Associate badge/indicator uses warm accent colors suitable for dark surfaces

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) -- Email/password sign-in
- [PATINA-115](../pricingTax/PATINA-115-pricing-engine.md) -- Pricing engine

## Design Notes

- Associate discount line item in order summary, similar to B2B discount display

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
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

- Sign-in modal checks `DS.isDark` to apply warm dark palette to inputs (background #1e1b18, text #f5f0eb), buttons, and backgrounds.
- Login CTA uses `getDarkBrandColor()` for button color — maintains WCAG AA 4.5:1 contrast on dark surfaces.
- Text inputs get dark background via `.patina-dark input { background-color: #1e1b18; border-color: #3a3533; color: #f5f0eb }` CSS override.
- Error states use amber/orange (#d97706) which meets contrast requirements on both light and dark backgrounds.

## Mobile Notes

- Sign-in gate stacks vertically on mobile via `@container (max-width: 767px)` — social buttons and form fields go full-width.
- Sign-in modal renders full-screen on mobile with `slideInUp` animation from bottom; centered overlay on desktop.
- All form fields reflow to single column at 375px — no side-by-side inputs.
- Touch targets on sign-in buttons meet WCAG 2.5.5 minimum 44×44px.

## Technical Notes

- Associate data in `src/data/associateAccounts.js`
- `getAssociateAccount(email)` looks up by email (uses `@wsi.com` domain)
- `getAssociateDiscountRate(item)` determines the applicable rate based on item type
- `ASSOCIATE_DISCOUNT_RATES`: `{ standard: 0.40, electrics: 0.20, saleItems: 0.20 }`
- `ELECTRICS_TYPES` constant defines which item types qualify for the lower rate
