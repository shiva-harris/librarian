# PATINA-095: Reward Certificate Redemption


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-095 |
| **Title** | Reward certificate redemption (12-digit, no PIN) |
| **Epic / Theme** | Promo Codes & Gift Cards |
| **Priority** | P1 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Reward certificate redemption using 12-digit number (no PIN). Applied as credit against
order total. Shares the same input field as gift cards — auto-detected by digit count.

### Source Requirements
- REQ-PROMO-010: Reward certificate redemption format

## Acceptance Criteria

- [x] 12-digit number input (auto-detected: <= 12 digits = reward cert)
- [x] No PIN field for reward certificates
- [x] Certificate value applied as credit (simulated $50-$500 balance)
- [x] Credit shown in order summary
- [x] Reward certs always allowed — not blocked by GC-buys-GC rule
- [x] Combined with gift cards: max 10 total GC+RC (see PATINA-096)
- [x] Applied entries show type='rewardCert', last 4 digits, balance

## Dark Mode

- Inherits dark mode styling from the shared GC/RC input section.

## Font Scale

- Uses `rem` — scales with `brand.fontScale`.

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

- Same input field as gift cards in CheckoutPage — `giftCardInput`
- Detection: `gcDigits.length <= 12` -> rewardCert, `gcDigits.length === 16` -> giftCard
- `effectiveEntryType` auto-forced to 'rewardCert' when `hasGiftCardProduct`
- Validation: rejects if not exactly 12 or 16 digits
