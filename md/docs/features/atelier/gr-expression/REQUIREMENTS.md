# GR Expression — Brand Expression Patina (GreenRow)

> Created: 2026-03-29 | v1.0.7.9

## Overview

GR Expression is the GreenRow brand expression patina — sustainable mission, natural
materials, community-minded. Libre Franklin throughout (heading and body) delivers the
clean, modern, slightly editorial voice that sustainability brands use to feel trustworthy
without being preachy. The palette is warm natural tones with a neutral charcoal accent
(`#454545`) — earth-toned, unbleached, honestly made.

The voice is warm, natural, and community-focused. GreenRow is WSI's sustainability-forward
brand, and the checkout experience should feel as thoughtful about its environmental footprint
as the products it sells. No greenwashing — just honest, considered design.

## Visual Identity

- **Color Palette (Light)**: Page `#fafaf5`, Card `#f5f5ef`, Text `#2a2a25`, Accent `#454545` (charcoal), Sale `#b85a3a`, Border `#ddddd5`, CTA `#454545` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#a09484`, Sale `#ff6b6b`, Border `#3a3530`, CTA `#7d6d5c` bg / `#ffffff` text
- **Typography**: Heading `'Libre Franklin', 'Helvetica Neue', Arial, sans-serif` / Body `'Libre Franklin', 'Helvetica Neue', Arial, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark with earth-toned CTA.
- **Mood**: An unbleached linen bag from a farmers' market — honest, natural, community-made

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/gr-expression/GrExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/gr-expression/GrExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/gr-expression/GrExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/gr-expression/GrExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/gr-expression/GrExpressionDeliveryDetailCard.jsx` |

## Copy Keys

Follows GR-specific copy in `patinaCopy.js` key `grExpression`. Voice: sustainable mission,
natural, community-minded.

## Requirements

1. All surfaces must use the GR Expression PALETTE — natural tones with charcoal accent.
2. Libre Franklin throughout — clean, modern, editorial sans-serif.
3. Charcoal (`#454545`) is the CTA and accent — neutral, honest, no bright colors.
4. Note: The palette intentionally avoids green despite being a sustainability brand. The "No Green" rule applies, and the brand speaks through natural earth tones instead.
5. Sale color is warm amber-brown (`#b85a3a`), consistent with the earth-tone palette.
6. Dark mode CTA shifts to warm brown (`#7d6d5c`), keeping the natural material feel.
7. Warm natural surfaces (`#fafaf5` page, `#f5f5ef` card) evoke unfinished natural materials.
8. All 5 layout slots must maintain the sustainable, honest aesthetic.
9. WCAG 2.1 AA compliance: charcoal on warm natural backgrounds passes easily.
10. Mobile (375px): Libre Franklin reads well at narrow widths. Natural palette stays warm.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `grExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. Accent warms to `#a09484`
(sandy). CTA becomes earth-toned brown (`#7d6d5c`) with white text. The natural
material feel persists in the dark.

## Mobile Notes

At 375px, Libre Franklin is a strong editorial sans-serif for narrow viewports. The
earth-tone palette feels warm and natural on small screens. No decorative overhead.

## Technical Notes

- Layout slots: `src/layouts/gr-expression/`
- Patina tone: `{ voice: 'Sustainable mission, natural, community-minded', fontFamily: "'Libre Franklin', 'Helvetica Neue', Arial, sans-serif", casing: 'normal', warmth: 'warm', formality: 'neutral' }`
- DS flag: `DS.isGrExpression`
- Copy source: `patinaCopy.js` key `grExpression`
