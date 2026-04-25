# PATINA-092: Discount Stacking Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-092 |
| **Title** | Discount stacking engine (max 2 different award types) |
| **Epic / Theme** | Promo Codes & Gift Cards |
| **Priority** | P1 |
| **Status** | Partial — single promo enforced, stacking rules not modeled |
| **Story Points** | _To be estimated by engineering_ |

## Description

Engine to evaluate discount stacking rules: different award types can combine (max 2),
but the same award type cannot stack.

### Source Requirements
- REQ-PROMO-004: Different award types combine (max 2), same type cannot stack

## Acceptance Criteria

- [x] One customer-entered promo code per order (enforced: applying a new code replaces the old one)
- [ ] Percentage off + free shipping: allowed — **not modeled** (single code limit)
- [ ] Dollar off + free shipping: allowed — **not modeled**
- [ ] Two percentage off: blocked — **not modeled** (only 1 code allowed)
- [ ] Two dollar off: blocked — **not modeled**
- [ ] Maximum 2 combined promos — **not modeled**

**Note:** Patina enforces a simpler rule: exactly 1 customer promo code per order.
The multi-promo stacking engine described in the requirements is not implemented.
System-applied promos (B2B tier, associate discount) coexist with the customer code but
are independent discount lines, not "stacked promos" in the traditional sense.

## Dark Mode

- N/A (logic-only, no dedicated UI).

## Dependencies

- [PATINA-091](../promoCodesGiftCards/PATINA-091-promo-code-engine.md) — Promo code engine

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

