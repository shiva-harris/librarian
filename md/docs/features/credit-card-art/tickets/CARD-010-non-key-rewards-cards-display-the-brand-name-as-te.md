# REQ-CARD-010: Non-Key-Rewards cards display the brand name as text in the

> Created: 2026-04-13 | Feature: credit-card-art

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CARD-010 |
| **Epic** | Checkout |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Brand Wordmark + Randomized Color Palette Card Art > Status: Implemented (v0.9.99+) > Source tickets: None (undocumented feature) --- Saved payment cards display with realistic credit card art: SVG-rendered cards with brand wordmarks, network logos, EMV chips, contactless indicators, and masked card numbers. Each card has a deterministic color derived from its card ID — the same card always renders with the same color. Key Rewards Visa (CBCC) cards use the active brand's primary color as the card surface, making them visually co-branded. Non-CBCC cards pull from a curated palette of 12 premium colors (deep navy, matte black, Brand Co-Branding REQ-CARD-009 — Key Rewards Visa cards display the brand's SVG wordmark logo in the bottom-left corner (white, 70% opacity, brightness-inverted to ensure visibility on colored surfaces). REQ-CARD-010 — Non-Key-Rewards cards display the brand name as text in the bottom-left ("Pottery Barn", "Williams Sonoma", etc.) in Georgia serif, 60% opacity. Display Contexts REQ-CARD-011 — Card art renders as thumbnails in the checkout payment section (signed-in users, Patina/Trendy modes only). REQ-CARD-012 — Card art renders in PaymentMethodModal card tiles with network and brand coloring. REQ-CARD-013 — Card art renders in the confirmation page payment summary. REQ-CARD-014 — Card art hidden in Today production mode (checkout payment header

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CARD-010_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
