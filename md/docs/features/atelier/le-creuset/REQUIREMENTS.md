# Le Creuset — Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Le Creuset channels the heritage of French enameled cookware — warm cream surfaces,
Flame Orange accents, and the confident warmth of a kitchen built around a Dutch oven
collection. Raleway headings pair with system-ui body text for a clean European feel.
The signature detail: each cart item gets a rotating Le Creuset enamel color accent
drawn from the iconic collection (Flame, Caribbean, Cerise, Marseille, Nectar, Artichaut).

Light mode is warm cream with charcoal text and Flame Orange CTAs. Dark mode transforms
into Deep Foret green — a rich forest palette with gold decorative accents.

## Visual Identity

- **Color Palette (Light — "Cream")**: Page `#faf6f0`, Card `#ffffff`, Text `#2a2420`, Accent `#2d5a34` (forest green), Price `#e65100` (Flame Orange), Border `#e8ddd0`, Gold `#c5a55a`, CTA uses brand color
- **Color Palette (Dark — "Foret")**: Page `#1a2e1e`, Card `#213428`, Text `#faf6f0`, Accent `#c5a55a` (gold), Price `#e65100`, Border `#2d4a34`, Gold `#c5a55a`, CTA uses dark brand color
- **Le Creuset Enamel Colors**: `#e65100` (Flame), `#00838f` (Caribbean), `#c62828` (Cerise), `#1565c0` (Marseille), `#f9a825` (Nectar), `#558b2f` (Artichaut)
- **Typography**: Heading `'Raleway', system-ui, sans-serif` / Body `system-ui, -apple-system, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Deep Foret green canvas with cream text.
- **Mood**: A curated shelf of colorful Dutch ovens in a French country kitchen

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/le-creuset/LeCreusetCartItemRow.jsx` |
| OrderSummary | `src/layouts/le-creuset/LeCreusetOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/le-creuset/LeCreusetDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/le-creuset/LeCreusetProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/le-creuset/LeCreusetDeliveryDetailCard.jsx` |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Collection |
| `cart.emptyMessage` | Your collection is empty. |
| `cart.startShopping` | Start Shopping |
| `cart.continueShopping` | Continue Shopping |
| `cart.trendingHeading` | Trending Now |
| `checkout.heading` | Complete Your Order |
| `checkout.placeOrder` | Place Order |
| `summary.heading` | Order Details |
| `summary.checkoutCta` | Complete Your Order |

## Requirements

1. All surfaces must use the Cream (light) / Foret (dark) palettes.
2. Rotating Le Creuset enamel colors must cycle per cart item using the `LE_CREUSET_COLORS` array — each item gets a different accent from the 6-color palette.
3. Flame Orange (`#e65100`) is the primary price and sale color in both modes.
4. Raleway headings applied via inline `fontFamily` style.
5. Dark mode uses Deep Foret green (`#1a2e1e`) — not standard dark brown — to evoke the Le Creuset Artichaut colorway.
6. Gold accents (`#c5a55a`) serve as decorative elements in both modes but are more prominent in dark.
7. All 5 layout slots must maintain the French cookware aesthetic consistently.
8. WCAG 2.1 AA compliance: Flame Orange on cream and on Foret green must both pass 4.5:1.
9. Mobile (375px): enamel color accents remain visible as subtle left-border or top-border indicators.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `leCreuset` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. "Foret" palette uses deep forest green (`#1a2e1e`) as canvas,
inspired by the Le Creuset Artichaut colorway. Gold replaces green as the accent color.
Flame Orange remains the price color in both modes. Brand colors adapt via
`getDarkBrandColor()`.

## Mobile Notes

At 375px, cart items stack vertically. Rotating enamel color accents scale to a subtle
left-border stripe. Raleway headings remain clean at narrow widths.

## Technical Notes

- Layout slots: `src/layouts/le-creuset/`
- Patina tone: `{ voice: 'French kitchen luxury, warm, confident', fontFamily: "'Raleway', system-ui, sans-serif", casing: 'normal', warmth: 'warm', formality: 'neutral' }`
- DS flag: `DS.isLeCreuset`
- Copy source: `patinaCopy.js` key `leCreuset`
- Enamel color rotation: `LE_CREUSET_COLORS` array indexed by cart item position
