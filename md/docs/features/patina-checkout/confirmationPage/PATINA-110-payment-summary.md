# PATINA-110: Payment Summary


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-110 |
| **Title** | Payment summary with masked card and rewards |
| **Epic / Theme** | Confirmation Page |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Payment summary on confirmation showing masked card number, card brand, and Key Rewards
earn rate/amount.

### Source Requirements
- REQ-CONF-004: Payment summary: masked card, rewards earn rate

## Status: Implemented

## Acceptance Criteria

- [x] Card brand (Visa/Mastercard/Amex) and masked number (last 4 digits)
- [x] CreditCardSVG art for each card (brand-colored or card-specific color)
- [x] Amount charged displayed per card
- [x] Split payment: both cards shown with per-card amounts (primary and secondary)
- [x] Split payment: supports both saved cards (via PAYMENT_DETAILS) and guest-entered cards
- [x] Key Rewards earn rate/amount shown (5% Gold, 2% Silver)
- [x] Financing chosen: "0% APR Financing" confirmation with monthly payment amount
- [x] Financing: "12 monthly payments of $XX.XX" with "No rewards earned" note
- [x] Gift card credit shown as separate line when applied
- [x] Swatch orders: payment section adapts accordingly

## Dependencies

- [PATINA-108](../confirmationPage/PATINA-108-confirmation-layout.md) — Confirmation layout

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitPaymentToggle` | boolean | `true` | Allow splitting payment across 2 cards. When off, the "+ Split across 2 cards" link is hidden. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |
| `confirmation.printOrder` | confirmation |
| `confirmation.viewEmail` | confirmation |
| `confirmation.orderNumberLabel` | confirmation |
| `confirmation.emailReceiptLabel` | confirmation |
| `confirmation.printButton` | confirmation |
| `confirmation.emailPreviewButton` | confirmation |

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

- `PAYMENT_DETAILS` built from `SAVED_CARDS` array (paymentCards.js) at module level
- `getEarnRate()` and `isKeyRewardsCard()` from paymentCards.js
- `calculateMonthlyPayment()` for financing breakdown
- Split payment data from `orderData.splitPayment` snapshot
