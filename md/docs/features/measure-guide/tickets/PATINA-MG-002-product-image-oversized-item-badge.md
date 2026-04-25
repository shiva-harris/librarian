# PATINA-MG-002: Product image + oversized item badge

> Created: 2026-04-13 | Feature: Make Sure It Fits

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-MG-002 |
| **Epic** | Furniture & White Glove |
| **Priority** | Medium (P2) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.7 A product-specific measurement guide that opens from cart item rows for furniture, rugs, lighting, and other large-format items. Helps customers verify their space can accommodate the item before committing to a high-value purchase — reducing returns, delivery failures, and post-purchase regret. Called "Make Sure It Fits" in Polished mode, "Measure Guide" in Today mode. Renders as either a right-panel flyout or a centered popup modal depending on the modalDisplay setting. MG-006: Oversized Item Indicator • Badge: "OVERSIZED ITEM — WHITE GLOVE DELIVERY" with Package icon • Displayed below the product name when the item is oversized • Oversized = item.attributes.whiteGlove === true OR item.attributes.delivery === 'whiteGlove' OR item.sizeClass === 'large' • Badge uses brand uiColor in light mode, warm gold #d4a574 in dark mode • Uppercase, extra-small text, semibold, wide tracking MG-005: Product Image Display • 96×96 pixel product thumbnail displayed to the left of the item name • Uses real product photo via getProductImageUrl(item.imageKey) when available • Falls back to SVG ProductImage component when no real photo exists • Image has a subtle background fill (#f3f4f6 light, #1a1714 dark)

## Acceptance Criteria

_See REQUIREMENTS.md §PATINA-MG-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
