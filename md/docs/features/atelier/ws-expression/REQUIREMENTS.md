# WS Expression — Brand Expression Patina (Williams-Sonoma)

> Created: 2026-03-29 | v1.0.7.9

## Overview

WS Expression is the Williams-Sonoma brand expression patina — chef-grade sophistication
and culinary precision rendered as a checkout experience. System-ui headings paired with
Roboto body text create a clean, professional feel that matches the WS website. The palette
is crisp white with the signature WS red (`#af1a31`) as the primary accent.

The voice is neutral, precise, and authoritative. This is the brand expression that stays
closest to what a real Williams-Sonoma checkout could look like — clean, professional, and
confident without being theatrical.

## Visual Identity

- **Color Palette (Light)**: Page `#ffffff`, Card `#fafafa`, Text `#1a1714`, Accent `#af1a31` (WS red), Sale `#af1a31`, Border `#e8e8e8`, CTA `#af1a31` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#c9a96e` (burnished gold), Sale `#ff6b6b`, Border `#3a3530`, CTA `#d4384e` bg / `#ffffff` text
- **Typography**: Heading `system-ui, -apple-system, sans-serif` / Body `'Roboto', 'Helvetica Neue', Arial, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark with WS red CTA.
- **Mood**: A Williams-Sonoma store — curated, professional, culinary confidence

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/ws-expression/WsExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/ws-expression/WsExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/ws-expression/WsExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/ws-expression/WsExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/ws-expression/WsExpressionDeliveryDetailCard.jsx` |

## Copy Keys

Follows WS-specific copy in `patinaCopy.js` key `wsExpression`. Voice: culinary precision,
professional, no unnecessary flourishes.

## Requirements

1. All surfaces must use the WS Expression PALETTE — crisp white with WS red accents.
2. System-ui headings keep the UI feeling native and professional.
3. WS red (`#af1a31`) is the primary CTA and accent color in light mode.
4. Dark mode softens the red to a warmer `#d4384e` and uses burnished gold (`#c9a96e`) for accents.
5. The cleanest, most production-realistic brand expression — minimal stylistic embellishment.
6. All 5 layout slots must maintain the professional culinary aesthetic.
7. WCAG 2.1 AA compliance: `#af1a31` on white must pass 4.5:1.
8. Mobile (375px): system-ui typography is the most reliable at narrow widths.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `wsExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. Accent shifts to burnished
gold (`#c9a96e`). CTA uses brighter red (`#d4384e`) for contrast on dark surfaces.

## Mobile Notes

At 375px, system-ui and Roboto are both excellent mobile fonts. The crisp white palette
translates directly. Minimal decoration means maximum content space.

## Technical Notes

- Layout slots: `src/layouts/ws-expression/`
- Patina tone: `{ voice: 'Chef-grade sophistication, culinary precision', fontFamily: "system-ui, -apple-system, sans-serif", casing: 'normal', warmth: 'neutral', formality: 'neutral' }`
- DS flag: `DS.isWsExpression`
- Copy source: `patinaCopy.js` key `wsExpression`
