# MG Expression — Brand Expression Patina (Mark and Graham)

> Created: 2026-03-29 | v1.0.7.9

## Overview

MG Expression is the Mark and Graham brand expression patina — monogrammed luxury,
personalization-forward, with the refined warmth of a hand-engraved gift. Playfair Display
headings bring editorial weight; Jost body text provides clean modern readability. The
palette layers warm cream surfaces with MG's signature deep purple (`#2C1654`) and gold
accents (`#c5a55a`).

The voice is warm, formal, and personalization-focused. This is the brand where every item
can be made uniquely yours — and the checkout experience should feel as considered as the
monogram.

## Visual Identity

- **Color Palette (Light)**: Page `#fffdf8`, Card `#faf7f0`, Text `#2C1654` (MG purple), Muted `#5a4a72`, Accent `#c5a55a` (gold), Sale `#b44a3a`, Border `#e8e0d5`, CTA `#2C1654` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#c5a55a`, Sale `#ff6b6b`, Border `#3a3530`, CTA `#7c4fbf` bg / `#ffffff` text
- **Typography**: Heading `'Playfair Display', Georgia, serif` / Body `'Jost', 'Futura', 'Helvetica Neue', sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark with purple CTA.
- **Mood**: A hand-engraved monogram on premium leather — personal, luxurious, considered

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/mg-expression/MgExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/mg-expression/MgExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/mg-expression/MgExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/mg-expression/MgExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/mg-expression/MgExpressionDeliveryDetailCard.jsx` |

## Copy Keys

Follows MG-specific copy in `patinaCopy.js` key `mgExpression`. Voice: monogrammed
luxury, personalization-forward, warm and formal.

## Requirements

1. All surfaces must use the MG Expression PALETTE — warm cream with deep purple and gold.
2. Playfair Display headings paired with Jost body — the serif/sans-serif contrast is intentional.
3. Deep purple (`#2C1654`) is both the primary text and CTA color in light mode.
4. Gold (`#c5a55a`) is the decorative accent — used for dividers, highlights, and secondary elements.
5. Dark mode CTA shifts to brighter purple (`#7c4fbf`) for contrast on dark surfaces.
6. Sale color is a warm terracotta (`#b44a3a`), not harsh red.
7. The brand uses `fontScale: 1.22` — all rem-based sizing automatically scales larger for MG's older demographic.
8. All 5 layout slots must maintain the personalization-luxury aesthetic.
9. WCAG 2.1 AA compliance: deep purple on cream must pass 4.5:1. Extra attention at fontScale 1.22x.
10. Mobile (375px): Playfair + Jost pairing reads well at narrow widths, fontScale applies proportionally.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `mgExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. Purple CTA brightens to
`#7c4fbf` for contrast. Gold accent remains at `#c5a55a` in both modes.

## Mobile Notes

At 375px, the fontScale (1.22x) makes text slightly larger than other brands — this is
intentional for MG's older target demographic. Playfair Display and Jost both handle this
scaling gracefully.

## Technical Notes

- Layout slots: `src/layouts/mg-expression/`
- Patina tone: `{ voice: 'Monogrammed luxury, personalization-forward', fontFamily: "'Playfair Display', Georgia, serif", casing: 'normal', warmth: 'warm', formality: 'formal' }`
- DS flag: `DS.isMgExpression`
- Copy source: `patinaCopy.js` key `mgExpression`
- Brand fontScale: MG uses `fontScale: 1.22` in `brands.js`, scaling all rem-based text
