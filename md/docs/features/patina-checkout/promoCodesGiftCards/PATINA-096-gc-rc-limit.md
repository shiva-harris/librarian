# PATINA-096: Combined GC/RC Limit Enforcement


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-096 |
| **Title** | Combined GC/RC limit enforcement (max 10) |
| **Epic / Theme** | Promo Codes & Gift Cards |
| **Priority** | P1 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Enforce maximum of 10 combined gift cards and reward certificates per order.

### Source Requirements
- REQ-PROMO-011: Combined limit: max 10 gift cards + reward certificates per order

## Acceptance Criteria

- [x] `MAX_CARDS = 10` constant enforced in `handleApplyGiftCard()`
- [x] 11th attempt silently blocked (`appliedCards.length >= MAX_CARDS` guard)
- [x] List of applied GC/RC with individual remove buttons (`handleRemoveCard`)
- [x] Each entry shows: type icon, last 4 digits, balance amount
- [ ] Counter displayed near entry fields ("3 of 10 applied") — **not implemented** (silent cap only)
- [ ] Clear error message on 11th attempt — **not implemented** (silently blocked)

**Note:** The limit is enforced but the UX for hitting the limit could be improved with
an explicit counter and error message. Currently, the Apply button simply stops adding
entries when at 10.

## Dark Mode

- Applied card list inherits dark mode styling from checkout promo area.

## Font Scale

- Card list items use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-094](../promoCodesGiftCards/PATINA-094-gift-card-redemption.md) — GC redemption
- [PATINA-095](../promoCodesGiftCards/PATINA-095-reward-cert-redemption.md) — RC redemption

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
| `giftCard.heading` | giftCard |
| `giftCard.description` | giftCard |
| `giftCard.physical` | giftCard |
| `giftCard.egift` | giftCard |
| `giftCard.addedConfirm` | giftCard |
| `error.generic` | error |
| `error.serverCrash` | error |
| `error.serverCrashDesc` | error |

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

- `MAX_CARDS = 10` in CheckoutPage
- `appliedCards` state: array of `{ id, type, lastFour, balance }`
- `handleRemoveCard(id)`: filters out the card by id
- Total credit: `totalCardBalance = appliedCards.reduce((sum, c) => sum + c.balance, 0)`
- Credit capped at order total: `giftCardCredit = Math.min(totalCardBalance, totalBeforeGiftCard)`
