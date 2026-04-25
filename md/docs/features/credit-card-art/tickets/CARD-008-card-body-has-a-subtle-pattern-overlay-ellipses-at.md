# REQ-CARD-008: Card body has a subtle pattern overlay (ellipses at 3-5% opacity)

> Created: 2026-04-13 | Feature: credit-card-art

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CARD-008 |
| **Epic** | Checkout |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Brand Wordmark + Randomized Color Palette Card Art > Status: Implemented (v0.9.99+) > Source tickets: None (undocumented feature) --- Saved payment cards display with realistic credit card art: SVG-rendered cards with brand wordmarks, network logos, EMV chips, contactless indicators, and masked card numbers. Each card has a deterministic color derived from its card ID — the same card always renders with the same color. Key Rewards Visa (CBCC) cards use the active brand's primary color as the card surface, making them visually co-branded. Non-CBCC cards pull from a curated palette of 12 premium colors (deep navy, matte black, Color System REQ-CARD-004 — Key Rewards Visa uses the active brand's primaryColor as the card surface color. This makes the card visually co-branded (PB = near-black card, WS = red card, WE = dark charcoal card, etc.). REQ-CARD-005 — Non-CBCC cards use a deterministic color from CARD_COLORS palette, hashed from the card ID. Same card ID always produces the same color. REQ-CARD-006 — CARD_COLORS palette contains 12 premium bank-realistic colors. No neons, pastels, or brand-inappropriate tones. REQ-CARD-007 — Amex overrides: Key Rewards Amex uses Amex blue (#006FCF). Non-Key-Rewards Amex uses the hashed palette color with an Amex blue gradient stop. REQ-CARD-008 — Card body has a subtle pattern overlay (ellipses at 3-5% opacity) for depth, plus a d

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CARD-008_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
