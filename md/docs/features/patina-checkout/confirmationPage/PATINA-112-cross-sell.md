# PATINA-112: Cross-Sell Recommendations


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-112 |
| **Title** | Cross-sell recommendations |
| **Epic / Theme** | Confirmation Page |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

"You May Also Like" product recommendations sidebar on the confirmation page showing
products from the active brand's catalog.

### Source Requirements
- REQ-CONF-006: "You May Also Like" cross-sell recommendations

## Status: Implemented

## Acceptance Criteria

- [x] "You May Also Like" sidebar (right column on desktop, below on mobile)
- [x] Products from active brand's catalog via `getRandomProduct(brandId)`
- [x] Product cards with ProductImage, name, price
- [x] `no-print` class on sidebar section (hidden in print output)

## Dependencies

- [PATINA-108](../confirmationPage/PATINA-108-confirmation-layout.md) — Confirmation layout
- [PATINA-004](../brandArchitecture/PATINA-004-product-catalog-per-brand.md) — Product catalog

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

## Technical Notes

- `getRandomProduct()` from `src/data/products/index.js` provides brand-specific products
- Sidebar is `md:w-[220px] md:flex-shrink-0` on desktop
