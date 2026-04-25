# REQ-EMPTY-005: Product recommendation carousels via `ProductCarousel`:

> Created: 2026-04-13 | Feature: Empty Cart State

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-EMPTY-005 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Source tickets: PATINA-059, PATINA-060, PATINA-061, PATINA-062 When the cart has zero active items, the page transforms into a shopping discovery experience: empty cart messaging with a "Start Shopping" CTA, a sign-in banner, a brand-specific category grid ("Shop by Category"), product recommendation carousels ("Recently Viewed" and "Trending Now"), and the Save for Later section (when SFL items exist). The empty cart is wrapped in full site chrome (UtilityBar, Masthead, PrimaryNav, CategoryNav, SiteFooter) so it functions as a soft landing page. The transition between empty and filled states is currently an instant conditional render -- no crossfade or animation. This is a documented P3 nice-to-have (PATINA-062). Description When the cart has zero active items, the page transforms into a shopping discovery experience: empty cart messaging with a "Start Shopping" CTA, a sign-in banner, a brand-specific category grid ("Shop by Category"), product recommendation carousels ("Recently Viewed" and "Trending Now"), and the Save for Later section (when SFL items exist). The empty cart is wrapped in full site chrome (UtilityBar, Masthead, PrimaryNav, CategoryNav, SiteFooter) so it functions as a soft landing page. The transition between empty and filled states is currently an instant conditional render -- no crossfade or animation. This is a documented P3 nice-to-have (PATINA-062). R

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-EMPTY-005_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
