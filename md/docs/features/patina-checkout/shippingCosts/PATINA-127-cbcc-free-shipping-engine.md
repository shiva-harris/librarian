# PATINA-127: CBCC Free Shipping Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-127 |
| **Title** | CBCC free shipping auto-detection |
| **Epic / Theme** | Shipping & Delivery Costs |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Auto-apply free standard parcel shipping when Key Rewards Visa is selected on WS brand.
Standard parcel only — does not apply to WG, doorstep, or rush.

### Source Requirements
- REQ-SHIP-010: CBCC free shipping (WS brand, standard parcel)

## Status: Implemented

## Acceptance Criteria

- [x] Free shipping when: `isKeyRewardsCard(cardId) && brandId === 'williams-sonoma'`
- [x] Applies to standard parcel shipping only
- [x] Does not apply to WG, doorstep, or rush surcharge
- [x] Shipping line shows strikethrough original price + reduced amount
- [x] Cardholder benefit: applies even when GC covers full order ($0 on card)
- [x] Reverts to calculated rate when CBCC card deselected
- [x] Split payment: either card being CBCC triggers the benefit

## Dependencies

- [PATINA-081](../paymentMethod/PATINA-081-cbcc-free-shipping.md) — CBCC detection
- [PATINA-121](../shippingCosts/PATINA-121-standard-parcel.md) — Standard parcel

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |

## Copy Keys

| Key | Section |
|-----|--------|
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
| `rewards.thankYouGold` | rewards |
| `rewards.financingHeading` | rewards |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Shipping method cards use `isDark` conditional: #2e2a27 background with #3a3533 borders in dark mode.
- Free shipping badge: `isDark ? 'text-emerald-400' : 'text-emerald-600'` for promotional visibility.
- Shipping icon color: `isDark ? DS?.darkColors?.brandUi : brand?.uiColor` for brand-aware adaptation.
- Cost display inherits primary text color (#f5f0eb dark, #1f2937 light) from DS tokens.

## Mobile Notes

- Shipping method cards stack vertically on mobile; multi-column grid on desktop.
- Card padding reduces from `p-4` (desktop) to `p-3` (mobile).
- Delivery time text wraps to 2–3 lines on mobile; single line on desktop.
- Cost and estimated delivery time swap from side-by-side (desktop) to stacked (mobile).

## Technical Notes

- `isCbccFreeShippingEligible(cardId, brandId)` from `src/data/paymentCards.js`
- WS-specific: only `brandId === 'williams-sonoma'`
- Split tender: checks both primary and secondary card IDs
