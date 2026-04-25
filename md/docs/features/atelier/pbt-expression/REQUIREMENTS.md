# PBT Expression — Brand Expression Patina (Pottery Barn Teen)

> Created: 2026-03-29 | v1.0.7.9

## Overview

PBT Expression is the Pottery Barn Teen brand expression patina — bold, social-media
energy, empowering. Nunito Sans throughout (same family as PBK but used with more
attitude) pairs with a crisp neutral palette and forest green accent (`#2d4a2d`) that
feels grown-up without losing the youthful edge. The palette is deliberately cooler than
PBK — less nursery, more dorm room.

The voice is bold and direct with social-media energy. This is the brand expression for
teens who are building their first personal space and want it to feel like their own, not
their parents' choice.

## Visual Identity

- **Color Palette (Light)**: Page `#fafafa`, Card `#f5f5f5`, Text `#1a1a1a`, Accent `#2d4a2d` (forest green), Sale `#c44a2a`, Border `#e0e0e0`, CTA `#2d4a2d` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#8fb896`, Sale `#ff6b6b`, Border `#3a3530`, CTA `#4a7f56` bg / `#ffffff` text
- **Typography**: Heading `'Nunito Sans', 'Helvetica Neue', Arial, sans-serif` / Body `'Nunito Sans', 'Helvetica Neue', Arial, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark with green CTA.
- **Mood**: A PBT dorm room — personal, bold, self-assured

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/pbt-expression/PbtExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/pbt-expression/PbtExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/pbt-expression/PbtExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/pbt-expression/PbtExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/pbt-expression/PbtExpressionDeliveryDetailCard.jsx` |

## Copy Keys

Follows PBT-specific copy in `patinaCopy.js` key `pbtExpression`. Voice: bold,
social-media energy, empowering.

## Requirements

1. All surfaces must use the PBT Expression PALETTE — cool neutrals with forest green.
2. Nunito Sans throughout — same font family as PBK but styled with more energy.
3. Forest green (`#2d4a2d`) is the CTA and accent color — mature, natural, age-appropriate for teens.
4. Note: Green is allowed here as brand expression, not site-wide UI green (see "No Green" rule exception for brand expressions).
5. Dark mode lightens green to `#4a7f56` CTA and `#8fb896` accent for contrast.
6. Cool neutral palette (`#fafafa` page, `#f5f5f5` card) is intentionally cooler than PBK.
7. All 5 layout slots must maintain the bold teen aesthetic.
8. WCAG 2.1 AA compliance: forest green on white must pass 4.5:1.
9. Mobile (375px): Nunito Sans reads well at narrow widths. The bold energy persists.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `pbtExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. Green accent lightens to
sage (`#8fb896`). CTA becomes brighter forest green (`#4a7f56`) with white text.

## Mobile Notes

At 375px, Nunito Sans is reliable at narrow widths. The cool neutral palette stays clean
on mobile. Forest green CTAs pop against the neutral background.

## Technical Notes

- Layout slots: `src/layouts/pbt-expression/`
- Patina tone: `{ voice: 'Bold, social-media energy, empowering', fontFamily: "'Nunito Sans', 'Helvetica Neue', Arial, sans-serif", casing: 'normal', warmth: 'neutral', formality: 'casual' }`
- DS flag: `DS.isPbtExpression`
- Copy source: `patinaCopy.js` key `pbtExpression`
