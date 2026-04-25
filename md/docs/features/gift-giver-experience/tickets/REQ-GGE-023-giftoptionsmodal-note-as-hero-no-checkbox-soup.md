# REQ-GGE-023: GiftOptionsModal: note as hero, no checkbox soup

> Created: 2026-04-13 | Feature: Gift Giver Experience

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GGE-023 |
| **Epic** | Gifting |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Epic: Occasion-Aware Registry Shopping Status: Shipped (v1.0.8.32) Version: 3.0.0 > Created: 2026-03-28 | Last updated: 2026-04-02 --- The Gift Giver Experience turns a registry cart into an occasion-aware editorial moment. When a shopper's cart contains items from someone's registry, the cart page surfaces who the gift is for, what the occasion is, a warm line of copy that pictures the moment of receiving, a progress bar showing how far along the registry is, and a CTA to write a personal note. The note experience is redesigned from scratch: the textarea is the hero, suggestions are occasion-specific and shuffled fresh on every open, and all eligible items are auto-marked as gifts — no checkbox wrangling required. What it is not: A generic "gift options" feature. The registry context drives everything — the copy, the suggestions, the scope of items affected. --- GIFT_NOTE_SUGGESTIONS (complete) Exported from copy system.js. 8 messages per occasion + default pool. Shuffled on modal open via Fisher-Yates. Tone: warm, genuine, written like a real thoughtful person — not greeting card language. ```js export const GIFT_NOTE_SUGGESTIONS = { housewarming: [ "Wishing you a home that feels exactly like you.", "May every room become exactly what you hoped it would be.", "Here's to the first of many mornings that feel exactly right.", "So happy to be part of this new chapter.", "A new hom

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GGE-023_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
