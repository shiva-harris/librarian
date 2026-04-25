# PATINA-108: Confirmation Page Layout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-108 |
| **Title** | Confirmation page layout: order number, email, thank-you |
| **Epic / Theme** | Confirmation Page |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Order confirmation page showing order number, order date/time, thank-you message,
email confirmation address, "Continue Shopping" CTA, and full site chrome wrapper.

Two-column layout: left column has success message + order details + account creation,
right sidebar has "You May Also Like" recommendations. Below both: "Continue Shopping"
CTA, then sidebar product cards on narrow viewports.

### Dark Mode
Uses `getDarkBrandColor()` for adapted brand colors. SiteChrome wraps with `.patina-dark`.

### Source Requirements
- REQ-CONF-001: Order number, date/time, thank-you
- REQ-CONF-002: Email confirmation address
- REQ-CONF-005: "Continue Shopping" CTA

## Acceptance Criteria

- [x] Randomly generated order number (7-digit, prefixed by brand-dependent digit)
- [x] Order date and time displayed
- [x] Thank-you message with checkmark icon (Patina: animated fade-slide-up)
- [x] Email confirmation address from order snapshot
- [x] "Continue Shopping" CTA (brand-colored, uppercase `tracking-wider`)
- [x] Guest orders show "Guest" badge next to order number (uppercase, `gray-400`)
- [x] Full SiteChrome wrapper (nav bar with brand links at top)
- [x] Print and Preview Email buttons below order details
- [x] `no-print` class on interactive elements for print CSS

## Dependencies

- [PATINA-103](../placeOrder/PATINA-103-processing-animation.md) — Processing animation
- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) — Brand theming

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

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

- Component: `ConfirmationPage.jsx` (lazy-loaded)
- Receives frozen `orderData` snapshot from App.jsx (cart cleared after snapshot)
- Imports `getDarkBrandColor` from `src/utils/ds.js` for dark mode adaptation
