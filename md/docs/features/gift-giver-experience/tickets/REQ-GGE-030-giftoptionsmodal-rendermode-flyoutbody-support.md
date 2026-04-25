# REQ-GGE-030: `GiftOptionsModal` `renderMode="flyoutBody"` support

> Created: 2026-04-13 | Feature: Gift Giver Experience

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GGE-030 |
| **Epic** | Gifting |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Epic: Occasion-Aware Registry Shopping Status: Shipped (v1.0.8.32) Version: 3.0.0 > Created: 2026-03-28 | Last updated: 2026-04-02 --- The Gift Giver Experience turns a registry cart into an occasion-aware editorial moment. When a shopper's cart contains items from someone's registry, the cart page surfaces who the gift is for, what the occasion is, a warm line of copy that pictures the moment of receiving, a progress bar showing how far along the registry is, and a CTA to write a personal note. The note experience is redesigned from scratch: the textarea is the hero, suggestions are occasion-specific and shuffled fresh on every open, and all eligible items are auto-marked as gifts — no checkbox wrangling required. What it is not: A generic "gift options" feature. The registry context drives everything — the copy, the suggestions, the scope of items affected. --- GiftOptionsModal File: src/components/checkout/GiftOptionsModal.jsx Props: | Prop | Type | Default | Description | |------|------|---------|-------------| | cartItems | array | [] | All cart items (the modal filters by registryName) | | brand | object | — | Brand object from brands.js | | occasion | string | null | Occasion ID: 'wedding', 'housewarming', etc. | | registryName | string | null | Full registry name; scopes modal to that registry's items | | renderMode | string | 'popup' | 'popup' or 'flyoutBody' | | onTog

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GGE-030_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
