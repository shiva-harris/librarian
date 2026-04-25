# REQ-GGE-009: Warm Patina styling — no yellow, no emoji, no rounded corners

> Created: 2026-04-13 | Feature: Gift Giver Experience

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GGE-009 |
| **Epic** | Gifting |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Epic: Occasion-Aware Registry Shopping Status: Shipped (v1.0.8.32) Version: 3.0.0 > Created: 2026-03-28 | Last updated: 2026-04-02 --- The Gift Giver Experience turns a registry cart into an occasion-aware editorial moment. When a shopper's cart contains items from someone's registry, the cart page surfaces who the gift is for, what the occasion is, a warm line of copy that pictures the moment of receiving, a progress bar showing how far along the registry is, and a CTA to write a personal note. The note experience is redesigned from scratch: the textarea is the hero, suggestions are occasion-specific and shuffled fresh on every open, and all eligible items are auto-marked as gifts — no checkbox wrangling required. What it is not: A generic "gift options" feature. The registry context drives everything — the copy, the suggestions, the scope of items affected. --- copy system.js keys All keys live under the 'patina' block in COPY_REGISTRY. All fall back gracefully to hardcoded defaults when copy resolver returns null (non-Patina modes or missing keys). Registry Editorial Card Location: CartPage.jsx, inside the cart's main content area, above delivery groups. Render condition: ```js DS?.isPatina && registryGroups.length > 0 && (giftOccasionBanner || giftMessagePrompt || giftRegistryProgress) ``` All three flags must be available as props (giftOccasionBanner, giftMessagePrompt, giftR

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GGE-009_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
