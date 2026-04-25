# WE Expression — Brand Expression Patina (West Elm)

> Created: 2026-03-29 | v1.0.7.9

## Overview

WE Expression is the West Elm brand expression patina — mid-century modern design
translated into a checkout experience. DM Sans throughout (heading and body) delivers the
clean geometric aesthetic that defines West Elm. The palette is minimal: crisp white
surfaces, near-black text and accents (`#212121`), and very little decorative color.

The voice is minimal, design-forward, and cool. Punctuation is sparse. The brand expression
that feels most like a gallery space — every element is precisely placed, nothing is
accidental, and negative space does as much work as the content.

## Visual Identity

- **Color Palette (Light)**: Page `#ffffff`, Card `#f8f8f8`, Text `#212121`, Accent `#212121`, Price `#212121`, Sale `#c44a2a` (warm terracotta), Border `#e0e0e0`, CTA `#212121` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#b8a99a`, Sale `#ff6b6b`, Border `#3a3530`, CTA `#e0d5c8` bg / `#1a1714` text
- **Typography**: Heading `'DM Sans', 'Helvetica Neue', Arial, sans-serif` / Body `'DM Sans', 'Helvetica Neue', Arial, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark with inverted CTA.
- **Mood**: A West Elm showroom — geometric, minimal, design-first

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/we-expression/WeExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/we-expression/WeExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/we-expression/WeExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/we-expression/WeExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/we-expression/WeExpressionDeliveryDetailCard.jsx` |

## Copy Keys

Follows WE-specific copy in `patinaCopy.js` key `weExpression`. Voice: mid-century modern,
minimal punctuation, design-forward.

## Requirements

1. All surfaces must use the WE Expression PALETTE — near-black on white, minimal color.
2. DM Sans throughout — the geometric sans-serif is the WE identity.
3. Near-black (`#212121`) is both text and CTA color — the monochromatic palette is intentional.
4. Sale/discount color is warm terracotta (`#c44a2a`), not standard red.
5. Dark mode inverts the CTA: warm parchment background (`#e0d5c8`) with dark text.
6. Minimal decorative elements — the design restraint is the brand expression.
7. All 5 layout slots must maintain the gallery-space aesthetic.
8. WCAG 2.1 AA compliance: near-black on white passes easily, but dark mode inverted CTA needs testing.
9. Mobile (375px): DM Sans geometric proportions read well at narrow widths. Minimal decoration means no overflow issues.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `weExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. The monochrome light-mode
palette inverts naturally. CTA becomes warm parchment (`#e0d5c8`) with dark text, keeping
the minimal geometric identity in dark.

## Mobile Notes

At 375px, DM Sans is a strong geometric sans-serif for narrow viewports. The minimal
palette and lack of decoration translate directly to mobile without adaptation.

## Technical Notes

- Layout slots: `src/layouts/we-expression/`
- Patina tone: `{ voice: 'Mid-century modern, minimal, design-forward', fontFamily: "'DM Sans', 'Helvetica Neue', Arial, sans-serif", casing: 'normal', punctuation: 'minimal', warmth: 'cold', formality: 'neutral' }`
- DS flag: `DS.isWeExpression`
- Copy source: `patinaCopy.js` key `weExpression`
