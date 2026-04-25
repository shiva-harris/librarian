# PATINA-111: Post-Purchase Account Creation


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-111 |
| **Title** | Post-purchase account creation |
| **Epic / Theme** | Confirmation Page |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Account creation section on confirmation page for guest orders. Email pre-filled,
password entry with requirements, auto-collapse on success.

### Source Requirements
- REQ-CONF-007: Post-purchase account creation

## Status: Implemented

## Acceptance Criteria

- [x] Section appears for guest orders only (`orderData.isGuestOrder`)
- [x] Email pre-filled from checkout order snapshot
- [x] Password field with requirements display
- [x] "Create Account" CTA button (brand-colored)
- [x] Success: shows confirmation with "Account Created" state
- [x] Animated entrance (fade-slide-up in Patina)

## Dependencies

- [PATINA-108](../confirmationPage/PATINA-108-confirmation-layout.md) — Confirmation layout

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |
| `confirmation.printOrder` | confirmation |
| `confirmation.viewEmail` | confirmation |
| `confirmation.orderNumberLabel` | confirmation |
| `confirmation.emailReceiptLabel` | confirmation |
| `confirmation.printButton` | confirmation |
| `confirmation.emailPreviewButton` | confirmation |
| `confirmation.conciergeHeading` | confirmation |
| `confirmation.conciergeMessage` | confirmation |
| `confirmation.shippingDetailsHeading` | confirmation |
| `confirmation.noOrderData` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- ConfirmationPage uses `isDark` and `getDarkBrandColor()` for all dark styling throughout the page.
- Checkmark animation adapts: white (#f5f0eb) check on dark background (#242120) with warm ring animation.
- Order detail cards use `DS.card.base` + `isDark` conditional backgrounds (#2e2a27 dark, white light).
- Order number and key info use `isDark ? 'text-[#f5f0eb]' : 'text-gray-900'` for text hierarchy.

## Mobile Notes

- ConfirmationPage uses `useMobileLayout()` to adjust layout and hide desktop-only elements.
- Checkmark animation hidden on mobile (saves vertical space); shown on desktop only via `isMobileLayout` conditional.
- Order items list stacks full-width on mobile: `width: 100% !important`, `flex: none !important`.
- Item details shift from 3-column to stacked layout on mobile via container query overrides.

