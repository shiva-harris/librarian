# REQ-GGE-007: 16 registrant personas

> Created: 2026-04-03 | Feature: Gift Giver Experience

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GGE-007 |
| **Epic** | Gifting |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Epic: Occasion-Aware Registry Shopping Status: Shipped (v1.0.8.32) Version: 3.0.0 > Created: 2026-03-28 | Last updated: 2026-04-02 --- The Gift Giver Experience turns a registry cart into an occasion-aware editorial moment. When a shopper's cart contains items from someone's registry, the cart page surfaces who the gift is for, what the occasion is, a warm line of copy that pictures the moment of receiving, a progress bar showing how far along the registry is, and a CTA to write a personal note. The note experience is redesigned from scratch: the textarea is the hero, suggestions are occasion-specific and shuffled fresh on every open, and all eligible items are auto-marked as gifts — no checkbox wrangling required. What it is not: A generic "gift options" feature. The registry context drives everything — the copy, the suggestions, the scope of items affected. --- User Experience (end-to-end) Shopper loads a cart containing registry items (items with isRegistry: true). On the cart page, above the delivery groups, a centered editorial card appears per registry. The card shows: - Registrant's name + occasion ("Rohan Agarwal's Housewarming") in brand color - Occasion copy: "They're going to love coming home to this." (singular) or "...these." (plural) - Progress bar: 3px, brand-colored fill, capped at max-w-[200px] - Progress count: "7 of 15 gifts fulfilled" - Ghost button CTA: "{occas

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GGE-007_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
