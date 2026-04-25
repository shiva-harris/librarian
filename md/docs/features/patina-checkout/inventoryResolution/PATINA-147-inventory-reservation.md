# PATINA-147: Inventory Reservation


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-147 |
| **Title** | Inventory reservation (20-minute hold) |
| **Epic / Theme** | Inventory Resolution (NLA/XBO) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Planned (Production Only)

## Description

Items in the cart are held/reserved for 20 minutes before being released back to
available inventory. This is a production-only concept not implemented in the client-side simulator.

### Source Requirements
- REQ-INV-014: Inventory reservation: 20-minute hold

## Acceptance Criteria

- [ ] Item reserved when added to cart
- [ ] 20-minute hold timer per item
- [ ] Timer resets on cart activity
- [ ] Expired reservations: item may become unavailable (trigger NLA flow)
- [ ] Reservation status communicated to inventory system

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management
- [PATINA-139](../inventoryResolution/PATINA-139-availability-detection.md) — Availability detection

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- FlyoutContainer uses `isDark` conditional: `bg-[#1e1b18] border-[#4a4543]` in dark mode vs `bg-white`.
- Alternative product cards adapt with dark backgrounds and warm light text on dark surfaces.
- Selection button uses `adaptedCtaColor` from `getDarkBrandColor()` for dark mode consistency.
- Flyout footer disabled buttons: `isDark ? '#3a3533' : '#d1d5db'` backgrounds.

## Mobile Notes

- Flyout renders at `w-[90vw]` on mobile with `slideInUp` animation from bottom; `w-[480px]` with `slideInRight` on desktop.
- Alternative product grid single-column on mobile vs 2-column on desktop.
- Flyout height responsive: `max-height: calc(100vh - 100px)` on mobile to account for touch controls.
- Action buttons stack vertically on mobile for adequate touch target sizing.

