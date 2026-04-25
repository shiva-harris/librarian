# PBK Expression — Brand Expression Patina (Pottery Barn Kids)

> Created: 2026-03-29 | v1.0.7.9

## Overview

PBK Expression is the Pottery Barn Kids brand expression patina — playful but not childish,
nurturing and warm without being saccharine. Nunito Sans throughout (heading and body)
gives it the friendly rounded letterforms that PBK uses across its brand touchpoints. The
palette is soft natural tones with a calming sky blue accent (`#7B9EB8`) that reads as
trustworthy and age-appropriate.

The voice is warm and parental — helpful without being condescending. This is the brand
that parents trust for nurseries and kids' rooms, and the checkout experience should feel
as considered as the furniture.

## Visual Identity

- **Color Palette (Light)**: Page `#fefcfa`, Card `#faf8f5`, Text `#3a3530`, Accent `#7B9EB8` (sky blue), Sale `#c4645a`, Border `#e8e2dc`, CTA `#7B9EB8` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#a8c8de`, Sale `#ff6b6b`, Border `#3a3530`, CTA `#4a90b8` bg / `#ffffff` text
- **Typography**: Heading `'Nunito Sans', 'Helvetica Neue', Arial, sans-serif` / Body `'Nunito Sans', 'Helvetica Neue', Arial, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark with blue CTA.
- **Mood**: A PBK nursery — warm, safe, thoughtfully designed

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/pbk-expression/PbkExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/pbk-expression/PbkExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/pbk-expression/PbkExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/pbk-expression/PbkExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/pbk-expression/PbkExpressionDeliveryDetailCard.jsx` |

## Copy Keys

Follows PBK-specific copy in `patinaCopy.js` key `pbkExpression`. Voice: playful but not
childish, nurturing, warm.

## Requirements

1. All surfaces must use the PBK Expression PALETTE — soft naturals with sky blue accents.
2. Nunito Sans throughout — the rounded sans-serif conveys approachability.
3. Sky blue (`#7B9EB8`) is the CTA and accent color — calming, trustworthy, age-appropriate.
4. Sale color is a warm coral (`#c4645a`), not harsh red.
5. Dark mode deepens the blue CTA to `#4a90b8` while lightening the accent to `#a8c8de`.
6. Soft natural tones (`#fefcfa` page, `#faf8f5` card) feel like a nursery — warm but clean.
7. All 5 layout slots must maintain the nurturing aesthetic.
8. WCAG 2.1 AA compliance: sky blue on near-white needs careful contrast verification.
9. Mobile (375px): Nunito Sans rounded letterforms read beautifully on small screens.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `pbkExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. Blue accent lightens to
`#a8c8de` for visibility. CTA deepens to `#4a90b8` with white text.

## Mobile Notes

At 375px, Nunito Sans is among the most readable rounded sans-serifs at narrow widths.
The warm, soft palette translates naturally to mobile without feeling cramped.

## Technical Notes

- Layout slots: `src/layouts/pbk-expression/`
- Patina tone: `{ voice: 'Playful but not childish, nurturing, warm', fontFamily: "'Nunito Sans', 'Helvetica Neue', Arial, sans-serif", casing: 'normal', warmth: 'warm', formality: 'casual' }`
- DS flag: `DS.isPbkExpression`
- Copy source: `patinaCopy.js` key `pbkExpression`
