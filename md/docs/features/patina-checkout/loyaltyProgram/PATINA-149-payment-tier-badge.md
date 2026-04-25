# PATINA-149: Payment Section Tier Badge


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-149 |
| **Title** | Payment section tier badge |
| **Epic / Theme** | Loyalty Program (Key Rewards) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Tier badge in the payment section: Gold gradient, Silver gradient, or enrollment CTA
for non-members.

### Source Requirements
- REQ-LOYALTY-002: Tier badge display

## Acceptance Criteria

- [x] Gold: gradient badge with "Gold Member" label (gold gradient background, KeyhouseIcon)
- [x] Silver: gradient badge with "Silver Member" label (silver gradient background)
- [x] Non-member: credit card acquisition CTA
- [x] Badge displays in payment section on checkout page
- [x] Badge updates when payment method changes (Visa vs other affects earn rate copy)

## Dependencies

- [PATINA-148](../loyaltyProgram/PATINA-148-key-rewards-engine.md) — Key Rewards engine

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.payment.heading` | modal |
| `modal.payment.selectSecond` | modal |
| `rewards.goldBadge` | rewards |
| `rewards.silverBadge` | rewards |
| `rewards.programName` | rewards |
| `rewards.earnMessage` | rewards |
| `rewards.earningMessage` | rewards |
| `rewards.switchMessage` | rewards |
| `rewards.switchHeading` | rewards |
| `rewards.upgradeMessage` | rewards |
| `rewards.newCardMessage` | rewards |
| `rewards.freeShippingMessage` | rewards |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-PAY-DEFAULT` | Payment method selection modal |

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

- Implemented in `CheckoutPage.jsx` (payment section, ~line 2078) and `FurnitureCheckoutPage.jsx`
- Gold + Visa: 5% earn rate displayed; Gold + other card: nudge to switch to Visa
- Silver: 2% earn rate with upgrade pitch
- Dark mode: Gold color shifts from `#96700A` to `#d4a84b`
- `PaymentMethodModal.jsx`: Gold tier chip ("Gold Member - 5% Back") on Key Rewards Visa card row
