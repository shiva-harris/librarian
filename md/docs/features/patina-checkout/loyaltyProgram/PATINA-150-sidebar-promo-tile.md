# PATINA-150: Sidebar Promo Tile


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-150 |
| **Title** | Sidebar promo tile (tier-aware messaging) |
| **Epic / Theme** | Loyalty Program (Key Rewards) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Sidebar promotional tile with tier-aware messaging: thank-you for Gold, upgrade nudge
for Silver, acquisition CTA for non-members.

### Source Requirements
- REQ-LOYALTY-003: Sidebar promo tile with tier-aware messaging

## Acceptance Criteria

- [x] Gold + Visa: thank-you with 5% earn rate
- [x] Gold + other card: nudge to switch to Visa for higher earn rate
- [x] Silver/Non-member/Not signed in: credit card acquisition CTA with KeyHouseIcon
- [x] Tile in order summary sidebar (cart page and checkout page)
- [x] Updates based on signed-in user's tier and selected payment card

## Dependencies

- [PATINA-148](../loyaltyProgram/PATINA-148-key-rewards-engine.md) — Key Rewards engine
- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Cart summary
- [PATINA-054](../orderSummaryCart/PATINA-054-credit-card-promo-tile.md) — Credit card promo tile (same component)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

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
| `rewards.goldBadge` | rewards |
| `rewards.silverBadge` | rewards |
| `rewards.programName` | rewards |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (Worst Case scenario) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Key Rewards Gold tier color adapts: `isDark ? '#F5E1A0' : '#96700A'` for warm gold on dark.
- Rewards enrollment section uses dark card background (#2e2a27) in dark mode.
- Points earned text: `isDark ? 'text-emerald-400' : 'text-emerald-600'` for positive reinforcement.
- Key Rewards Visa card art inverts via `filter: invert(1)` in dark mode to maintain legibility.

## Mobile Notes

- Key Rewards enrollment section goes full-width on mobile; constrained column width on desktop.
- Tier badge and points display stack vertically on mobile; horizontal on desktop.
- Rewards section accordion expands full-width within the mobile content area.

## Technical Notes

- Cart sidebar: `CartOrderSummary.jsx` (~line 365) — 3 variants (Gold+Visa, Gold+other, everyone else)
- Checkout sidebar: `CheckoutPage.jsx` (~line 3469) — same 3 variants with dark mode support
- Also in `FurnitureCheckoutPage.jsx` (~line 1193)
- 4 visual variants total including Today flat style
- Dark mode: gold gradient shifts, `#F5D060` for Gold Member text
