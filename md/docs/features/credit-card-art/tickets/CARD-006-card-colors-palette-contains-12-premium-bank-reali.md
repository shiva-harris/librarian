# REQ-CARD-006: `CARD_COLORS` palette contains 12 premium bank-realistic colors.

> Created: 2026-04-13 | Feature: credit-card-art

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CARD-006 |
| **Epic** | Checkout |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Color System REQ-CARD-004 — Key Rewards Visa uses the active brand's primaryColor as the card surface color. This makes the card visually co-branded (PB = near-black card, WS = red card, WE = dark charcoal card, etc.). REQ-CARD-005 — Non-CBCC cards use a deterministic color from CARD_COLORS palette, hashed from the card ID. Same card ID always produces the same color. REQ-CARD-006 — CARD_COLORS palette contains 12 premium bank-realistic colors. No neons, pastels, or brand-inappropriate tones. REQ-CARD-007 — Amex overrides: Key Rewards Amex uses Amex blue (#006FCF). Non-Key-Rewards Amex uses the hashed palette color with an Amex blue gradient stop. REQ-CARD-008 — Card body has a subtle pattern overlay (ellipses at 3-5% opacity) for depth, plus a drop shadow (drop-shadow(0 4px 12px rgba(0,0,0,0.25))). Credit Card Art — Requirements > Feature: Brand Wordmark + Randomized Color Palette Card Art > Status: Implemented (v0.9.99+) > Source tickets: None (undocumented feature) ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CARD-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
