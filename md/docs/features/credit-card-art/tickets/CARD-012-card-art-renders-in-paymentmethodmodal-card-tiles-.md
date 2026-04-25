# REQ-CARD-012: Card art renders in PaymentMethodModal card tiles with network

> Created: 2026-04-13 | Feature: credit-card-art

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CARD-012 |
| **Epic** | Checkout |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Card Rendering REQ-CARD-001 — Each saved card renders as an SVG (340x214 viewBox) with: card body with gradient, EMV chip, contactless indicator, masked card number (dots + last 4), cardholder name ("VALUED MEMBER"), expiry, and network logo. REQ-CARD-002 — Network-specific artwork: - Visa: italic "VISA" text in bottom-right. - Mastercard: overlapping red/orange/yellow circles. - American Express: "AMERICAN EXPRESS" text with Amex blue (#006FCF) gradient. REQ-CARD-003 — EMV chip rendered as a gold gradient rectangle with internal circuit lines. Contactless indicator (three arcs) to the right of the chip. Credit Card Art — Requirements > Feature: Brand Wordmark + Randomized Color Palette Card Art > Status: Implemented (v0.9.99+) > Source tickets: None (undocumented feature) ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CARD-012_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
