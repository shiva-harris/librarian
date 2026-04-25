# Leather — Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Leather brings a lived-in, warm aesthetic inspired by saddle leather goods, brass hardware,
and the patina of well-used workshop tools. Dashed "stitching" borders in cream and tan
evoke hand-sewn seams; Playfair Display headings give it editorial weight without
pretension. The palette shifts from warm honey-tan in light mode to rich dark brown with
aged brass accents in dark mode.

The voice is warm and trusted — not flashy, not trying too hard. Copy reads like a
well-worn shop that knows its regulars by name.

## Visual Identity

- **Color Palette (Light)**: Page `#f5f0e8`, Card `#ede4d4`, Text `#3a2820`, Accent `#8b5e3c`, Price `#8a7a40`, Sale `#8b4a32`, Border `#c4a882`, CTA `#3a2820`
- **Color Palette (Dark)**: Page `#1a1210`, Card `#2a2420`, Text `#e8dcc4`, Accent `#b8943e`, Price `#b8943e`, Sale `#c4624a`, Border `#4a3e32`, CTA `#8b5e3c`
- **Typography**: Heading `'Playfair Display', Georgia, serif` / Body `system-ui, -apple-system, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Rich dark brown canvas with cream stitching on dark hide.
- **Mood**: A well-worn leather satchel on a brass-studded workbench

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/leather/LeatherCartItemRow.jsx` |
| OrderSummary | `src/layouts/leather/LeatherOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/leather/LeatherDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/leather/LeatherProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/leather/LeatherDeliveryDetailCard.jsx` |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Collection |
| `cart.emptyMessage` | Your collection is waiting to begin. |
| `cart.startShopping` | Browse the Shop |
| `cart.continueShopping` | Keep Browsing |
| `cart.trendingHeading` | Well Loved |
| `checkout.heading` | Complete Your Order |
| `checkout.placeOrder` | Settle In |
| `summary.heading` | Your Total |
| `summary.checkoutCta` | Complete Your Order |

## Requirements

1. All surfaces must use the PALETTE constants defined in the layout components — no hardcoded Tailwind color classes that bypass the palette.
2. Dashed border ("stitching") lines must use the `stitch` palette token (`#c4a88260` light / `#e8dcc440` dark) for the hand-sewn leather effect.
3. Playfair Display headings must be applied via inline `fontFamily` style, not Tailwind font classes.
4. Dark mode must adapt all text to light-on-dark using the dark palette — `#e8dcc4` primary text, `#b8a88c` muted.
5. CTA buttons use `#3a2820` background in light mode (dark leather), `#8b5e3c` in dark mode (warm saddle).
6. Protection plan and gift toggles must use patina-appropriate labels via `getPatinaCopy()`.
7. All 5 layout slots must render consistently — same palette, same stitching borders, same typography.
8. WCAG 2.1 AA compliance: minimum 5:1 contrast for body text in both light and dark modes.
9. Mobile (375px): vertical stacking, no horizontal overflow, stitching borders scale gracefully.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `leather` |

## Dark Mode Notes

Opt-in dark mode via Ctrl+Shift+M toggle. Dark palette uses deep brown canvas (`#1a1210`),
aged brass accents (`#b8943e`), and cream stitching on dark hide (`#e8dcc440`). Brand
colors adapt through `getDarkBrandColor()` for near-black brands (PB, WE).

## Mobile Notes

At 375px, cart items stack vertically with full-width images. Stitching borders remain
visible but scale to single-pixel dashed lines. Playfair Display headings reduce to
`text-base` weight to avoid dominating the narrow viewport.

## Technical Notes

- Layout slots: `src/layouts/leather/`
- Patina tone: `{ voice: 'Lived-in, warm, trusted', fontFamily: "'Playfair Display', Georgia, serif", casing: 'normal', warmth: 'warm', formality: 'neutral' }`
- DS flag: `DS.isLeather`
- Copy source: `patinaCopy.js` key `leather`
