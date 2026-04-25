# FUR-018: Shared modal support: AddressBook, Payment, Gift Options, SMS, Legal

> Created: 2026-04-13 | Feature: Furniture Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | FUR-018 |
| **Epic** | Furniture & White Glove |
| **Priority** | High (P1) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Furniture & White Glove Status: Implemented > Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29 --- Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200 sofa needs a different emotional register. The Furniture Checkout is a confidence-first flow that gives buyers more information, more control, and more breathing room for high-consideration, high-price orders — without adding steps or slowing them down. This is an inline checkout variant within the same SPA. It shares all modals, state management, and pricing logic with the standard checkout but reorganizes the page FUR-018 — Shared Modal Support User Story: As a buyer, I want all the same modal capabilities (address book, payment selection, gift options, SMS, legal) available in furniture checkout as in standard checkout. Requirements: The following modals are wired via props from App.jsx: - AddressBookModal (onOpenAddressModal) - PaymentMethodModal (onOpenPaymentModal) - GiftOptionsModal (onOpenGiftModal) - SMSSettingsPanel (onOpenSmsSettings) - LegalModal (onShowLegal) - AllstateModal (onShowProtectionDetails, modal mode only) - ExternalLinkModal (local state, for credit card promo links) All modals inherit the active patina's visual identity (dark mode, typography, copy). Acceptance Criteria: • Every modal opens and functions correctly from furniture checkout. • Modal styling ma

## Acceptance Criteria

_See REQUIREMENTS.md §FUR-018_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
