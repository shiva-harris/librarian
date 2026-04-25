# RJ Expression — Brand Expression Patina (Rejuvenation)

> Created: 2026-03-29 | v1.0.7.9

## Overview

RJ Expression is the Rejuvenation brand expression patina — craftsman heritage, honest
materials, no-nonsense. Raleway throughout (heading and body) delivers the clean, slightly
industrial aesthetic that Rejuvenation uses across its brand touchpoints. The palette is
warm stone tones with a slate blue-gray accent (`#5C6B73`) that reads as architectural
hardware — honest, functional, built to last.

The voice is direct, heritage-conscious, and craft-forward. Rejuvenation restores and
manufactures period-authentic lighting and hardware. The checkout should feel like the
brand: well-made, no pretension, confident in its materials.

## Visual Identity

- **Color Palette (Light)**: Page `#fafaf8`, Card `#f5f5f2`, Text `#2a2a28`, Accent `#5C6B73` (slate), Sale `#b85a3a`, Border `#dcdcd8`, CTA `#5C6B73` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#95aab3`, Sale `#ff6b6b`, Border `#3a3530`, CTA `#527a8a` bg / `#ffffff` text
- **Typography**: Heading `'Raleway', 'Helvetica Neue', Arial, sans-serif` / Body `'Raleway', 'Helvetica Neue', Arial, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark with slate CTA.
- **Mood**: A Rejuvenation showroom — period hardware, honest materials, craftsman pride

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/rj-expression/RjExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/rj-expression/RjExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/rj-expression/RjExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/rj-expression/RjExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/rj-expression/RjExpressionDeliveryDetailCard.jsx` |

## Copy Keys

Follows RJ-specific copy in `patinaCopy.js` key `rjExpression`. Voice: craftsman heritage,
honest, no-nonsense.

## Requirements

1. All surfaces must use the RJ Expression PALETTE — warm stone with slate blue-gray accents.
2. Raleway throughout — the geometric elegance matches RJ's architectural identity.
3. Slate blue-gray (`#5C6B73`) is the CTA and accent — honest, functional, hardware-grade.
4. Sale color is warm amber-brown (`#b85a3a`), evoking aged copper.
5. Dark mode lightens slate to `#95aab3` accent and `#527a8a` CTA.
6. Warm stone surfaces (`#fafaf8` page, `#f5f5f2` card) evoke natural materials.
7. All 5 layout slots must maintain the craftsman aesthetic.
8. WCAG 2.1 AA compliance: slate on warm stone needs careful verification.
9. Mobile (375px): Raleway geometric proportions read cleanly at narrow widths.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `rjExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. Slate accent lightens to
`#95aab3`. CTA becomes `#527a8a` with white text — the hardware-grade honesty
translates to dark surfaces.

## Mobile Notes

At 375px, Raleway is a reliable geometric sans-serif for narrow viewports. The warm stone
palette feels natural on mobile. No decorative overhead to create overflow issues.

## Technical Notes

- Layout slots: `src/layouts/rj-expression/`
- Patina tone: `{ voice: 'Craftsman heritage, honest, no-nonsense', fontFamily: "'Raleway', 'Helvetica Neue', Arial, sans-serif", casing: 'normal', warmth: 'neutral', formality: 'neutral' }`
- DS flag: `DS.isRjExpression`
- Copy source: `patinaCopy.js` key `rjExpression`
