# PATINA-152: Confirmation Page Rewards Summary


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-152 |
| **Title** | Confirmation page rewards summary |
| **Epic / Theme** | Loyalty Program (Key Rewards) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

"You earned $X in Key Rewards" summary on the confirmation page for Gold and Silver
members.

### Source Requirements
- REQ-LOYALTY-009: Confirmation page rewards summary
- REQ-CONF-012: Key Rewards earn summary

## Acceptance Criteria

- [x] Rewards earned amount calculated from order total and earn rate (gift card portion excluded)
- [x] Display: "You earned $X in Key Rewards on this order (N% back)."
- [x] Shown for any tier with earn > 0 (Gold and Silver; non-members earn 0%)
- [ ] 30-day vesting period noted — _not displayed in current implementation_
- [ ] Rewards rounded to nearest $10 increment — _uses `Math.floor(base * rate)` instead_

## Dependencies

- [PATINA-148](../loyaltyProgram/PATINA-148-key-rewards-engine.md) — Key Rewards engine
- [PATINA-108](../confirmationPage/PATINA-108-confirmation-layout.md) — Confirmation layout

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
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |
| `confirmation.printOrder` | confirmation |
| `confirmation.viewEmail` | confirmation |
| `confirmation.orderNumberLabel` | confirmation |
| `confirmation.emailReceiptLabel` | confirmation |
| `confirmation.printButton` | confirmation |
| `confirmation.emailPreviewButton` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |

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

- Component: `ConfirmationPage.jsx` (~line 924)
- Mutually exclusive with financing confirmation: if `financingChoice === 'financing'`, shows
  monthly payment instead of rewards earned
- Gold display: warm gold gradient background, `#96700A` text (dark: `#d4a84b`)
- Silver/other: neutral gray background
- Rewards base: `Math.max(0, subtotal - giftCardCredit)` — gift card portion excluded
- `isGoldDisplay` true for enrolled Gold OR anyone paying with Key Rewards Visa
- Dark mode supported with adapted gradients and border colors
