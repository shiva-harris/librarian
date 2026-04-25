# REQ-CARD-011: Card art renders as thumbnails in the checkout payment section

> Created: 2026-04-13 | Feature: credit-card-art

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CARD-011 |
| **Epic** | Checkout |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Brand Wordmark + Randomized Color Palette Card Art > Status: Implemented (v0.9.99+) > Source tickets: None (undocumented feature) --- Saved payment cards display with realistic credit card art: SVG-rendered cards with brand wordmarks, network logos, EMV chips, contactless indicators, and masked card numbers. Each card has a deterministic color derived from its card ID — the same card always renders with the same color. Key Rewards Visa (CBCC) cards use the active brand's primary color as the card surface, making them visually co-branded. Non-CBCC cards pull from a curated palette of 12 premium colors (deep navy, matte black, Card Rendering REQ-CARD-001 — Each saved card renders as an SVG (340x214 viewBox) with: card body with gradient, EMV chip, contactless indicator, masked card number (dots + last 4), cardholder name ("VALUED MEMBER"), expiry, and network logo. REQ-CARD-002 — Network-specific artwork: - Visa: italic "VISA" text in bottom-right. - Mastercard: overlapping red/orange/yellow circles. - American Express: "AMERICAN EXPRESS" text with Amex blue (#006FCF) gradient. REQ-CARD-003 — EMV chip rendered as a gold gradient rectangle with internal circuit lines. Contactless indicator (three arcs) to the right of the chip. Display Contexts REQ-CARD-011 — Card art renders as thumbnails in the checkout payment section (signed-in users, Patina/Trendy modes only). REQ-

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CARD-011_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
