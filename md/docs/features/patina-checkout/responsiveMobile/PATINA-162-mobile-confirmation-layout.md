# PATINA-162: Mobile-Responsive Confirmation Layout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-162 |
| **Title** | Mobile-responsive confirmation layout |
| **Epic / Theme** | Responsive & Mobile |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Confirmation page renders correctly on mobile with stacked layout.

### Source Requirements
- REQ-MOBILE-001: Single-column at 375px+

## Acceptance Criteria

- [x] Single column layout for order details
- [x] Cross-sell recommendations stack below order info
- [x] Order number and details readable at 375px
- [x] No horizontal overflow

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

- Dark mode works independently of mobile layout — `isDark` and `isMobileLayout` are orthogonal properties.
- Both dark mode and mobile layout can be active simultaneously; components handle both conditions correctly.
- Dark mode CSS overrides (`.patina-dark`) apply globally regardless of viewport width.
- No mobile-specific dark palette — the warm charcoal palette works well on small screens.

## Mobile Notes

- `useMobileLayout()` hook returns `{ isMobileLayout, isTabletLayout }` — true when Device Preview is Mobile/Tablet or viewport <768px.
- `@container (max-width: 767px)` queries fire for both Device Preview (375px frame) and real mobile browsers.
- Key mobile overrides: `flex-direction: column`, `width: 100%`, `padding: 12px` (reduced from 24px), `gap: 12px` (from 16px+).
- Font sizes reduce ~1px on mobile: body goes from `text-sm` (14px) to 13px via container query.

## Technical Notes

- `ConfirmationPage.jsx` uses `useMobileLayout()` context hook (migrated from `isMobilePreview` prop in v0.9.99.67)
- Cross-sell sidebar ("You May Also Like") moves below order details on mobile
