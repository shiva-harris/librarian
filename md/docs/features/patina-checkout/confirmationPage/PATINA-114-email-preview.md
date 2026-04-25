# PATINA-114: Email Preview Modal


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-114 |
| **Title** | Email preview modal |
| **Epic / Theme** | Confirmation Page |
| **Priority** | P3 |
| **Story Points** | _To be estimated by engineering_ |

## Description

"Preview Email" button on confirmation page that opens a modal showing a brand-styled
email mockup of the order confirmation.

### Source Requirements
- REQ-CONF-008: "Preview Email" brand-styled email mockup

## Status: Implemented

## Acceptance Criteria

- [x] "Preview Email" button on confirmation page (Patina only, not Today)
- [x] Opens `EmailPreviewModal` component
- [x] Modal shows brand-styled email confirmation mockup
- [x] Brand logo, order details, delivery info, payment summary
- [x] Email-safe formatting (table-based layout)
- [x] `no-print` class on button (hidden in print output)

## Dependencies

- [PATINA-108](../confirmationPage/PATINA-108-confirmation-layout.md) — Confirmation layout

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.email.heading` | modal |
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

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |
| `MODAL-EMAIL-PREVIEW` | Branded confirmation email preview modal |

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

- Component: `EmailPreviewModal.jsx` imported by ConfirmationPage
- State: `showEmailPreview` toggle
- Only shown in Patina modes (not in Today)
