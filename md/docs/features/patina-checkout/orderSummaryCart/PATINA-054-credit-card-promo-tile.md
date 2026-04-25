# PATINA-054: Credit Card Promo Tile


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-054 |
| **Title** | Credit card promo tile (tier-aware) |
| **Epic / Theme** | Order Summary (Cart) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Key Rewards credit card promotional tile in the order summary. Three variants based on
authentication state and loyalty tier, plus a Today mode variant.

### Variants

1. **Gold + Key Rewards Visa selected**: Thank-you tile with gold gradient, KeyHouseIcon,
   "5% ($X) back in Key Rewards" messaging.
2. **Gold + other card selected**: Nudge to switch to Key Rewards Visa for full 5% rate.
   Shows tilted CreditCardSVG with hover animation.
3. **Everyone else** (not signed in, Silver, non-member): Acquisition CTA showing
   "Earn 10% ($X) back in rewards" with tilted card and "See if you're pre-approved" link.
4. **Today mode**: Plain bordered box with CreditCardSVG, "You could earn up to
   $X (10% back in rewards)" text, and "LEARN MORE" link.

### Dark Mode
All tile variants use adapted gradients in dark mode (dark warm backgrounds instead of
cream/gold). Uses `adaptedBrandColor` for accent text and bottom accent bar.

### Source Requirements
- REQ-SUMMARY-007: Credit card promo tile: Key Rewards earn rate, tier-aware messaging

## Acceptance Criteria

- [x] Gold + Key Rewards Visa: thank-you tile with 5% earn rate and gold gradient
- [x] Gold + other card: nudge to switch with tilted card art (hover animation)
- [x] Non-member/Silver/guest: 10% acquisition CTA with "See if you're pre-approved"
- [x] Today: production-style bordered box with LEARN MORE
- [x] Tile suppressed when subtotal is $0 (swatch-only carts)
- [x] Uses `isKeyRewardsCard()` and `isSignedIn` + `rewardsTier` for variant selection
- [x] CreditCardSVG renders brand-colored card art
- [x] Bottom accent bar on Patina tiles (brand-colored, 3px height)
- [x] Dark mode: warm dark gradients (#2e2a27 → #352f28) and adapted brand colors

## Dependencies

- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Order summary sidebar
- [PATINA-148](../loyaltyProgram/PATINA-148-key-rewards-engine.md) — Key Rewards engine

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

- CartOrderSummary computes `adaptedBrandColor`, `adaptedCtaColor`, and `adaptedCtaTextColor` via `getDarkBrandColor()` for dark mode.
- Promo tile uses `isDark` conditional: dark backgrounds (#2e2a27) with warm borders (#3a3533) in dark mode.
- Apple Pay / PayPal buttons invert via `filter: invert(1)` in dark mode to show light logos on dark surfaces.
- Shipping icon color uses `isDark ? DS?.darkColors?.brandUi : brand?.uiColor` for brand-aware adaptation.

## Mobile Notes

- Sidebar order summary is sticky on desktop but `position: static !important` on mobile via container query.
- Padding reduces from `p-6`/`p-7` to `p-4` on mobile for tighter spacing.
- Promo code input and Apply button stack vertically on mobile; side-by-side on desktop.
- Gift card tabs use `flex-wrap` on mobile to allow labels to wrap onto second line.

## Technical Notes

- `KeyHouseIcon` — custom SVG house-with-keyhole brand mark for Gold tier badge
- `CreditCardSVG` from `src/utils/productSvg.jsx` renders brand-colored card art
- `isKeyRewardsCard()`, `getEarnRate()` from `src/data/paymentCards.js`
