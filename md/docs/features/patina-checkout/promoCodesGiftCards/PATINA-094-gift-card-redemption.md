# PATINA-094: Gift Card Redemption


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-094 |
| **Title** | Gift card redemption (16-digit + PIN, balance application) |
| **Epic / Theme** | Promo Codes & Gift Cards |
| **Priority** | P1 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Gift card redemption: 16-digit card number + 8-digit PIN. Entire remaining balance
applied. Auto-detection distinguishes GC (16 digits) from reward certificates (12 digits).
Cannot use GC as payment when buying a GC product.

### Source Requirements
- REQ-PROMO-009: Gift card redemption format
- REQ-PROMO-012: Entire balance applied
- REQ-PROMO-013: Cross-brand within same market
- REQ-PROMO-014: Cannot use GC to buy GC

## Acceptance Criteria

- [x] Auto-detection by digit count: 16 digits = gift card, 12 digits = reward cert
- [x] Gift card: requires 8-digit PIN (PIN field appears at 13+ digits entered)
- [x] PIN validation: must be exactly 8 digits
- [x] Balance lookup: simulated random $50-$500 balance
- [x] Full balance applied, capped at order total (`Math.min(totalCardBalance, totalBeforeGiftCard)`)
- [x] Cart containing gift card product: GC payment option blocked with error message
- [x] Auto-switch to reward cert entry when cart has GC product (`hasGiftCardProduct` flag)
- [x] GC credit shown as line item in order summary
- [x] Applied cards listed with type, last 4 digits, balance, and remove button
- [x] Combined with reward certs: max 10 total (see PATINA-096)

## Dark Mode

- GC/RC input section inherits dark mode styling from checkout promo area.

## Font Scale

- Input fields and balance displays use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-091](../promoCodesGiftCards/PATINA-091-promo-code-engine.md) — Promo engine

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

- State in CheckoutPage: `appliedCards` array of `{ id, type, lastFour, balance }`
- `giftCardInput`, `giftCardPinInput` for entry fields
- `effectiveEntryType`: auto-detected from digit count, overridden when `hasGiftCardProduct`
- `showPinField`: `effectiveEntryType === 'giftCard' && gcDigits.length >= 13`
- `handleApplyGiftCard()`: validates format, checks GC-buys-GC rule, creates card entry
- `giftCardCredit` capped at `totalBeforeGiftCard` — cannot create a negative total
