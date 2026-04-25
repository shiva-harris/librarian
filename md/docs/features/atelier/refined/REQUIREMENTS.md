# Refined — Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Refined is the Patina design system at its most distilled — warm stone surfaces, clean
Inter typography, and an SVG illustration system that replaces standard Lucide icons
with custom line drawings. No unnecessary decoration, no loud accents, no visual tricks.
Every element earns its place through clarity and quiet confidence. This is what checkout
looks like when you strip away everything that does not need to be there.

The voice is premium, warm, and considered. Copy uses the standard vocabulary ("Your Cart,"
"Continue to Checkout") because the design does the talking. The illustrations — custom
delivery trucks, white-glove hands, storefronts, shield icons — add a hand-drawn editorial
quality that elevates the experience without competing for attention.

## Visual Identity

- **Color Palette (Light)**: Page `#faf9f7`, Card `#ffffff`, Text `#2c2825`, Muted `#8a827b`, Accent `#2c2825`, Price `#2c2825`, Sale `#c44a2a`, Savings `#6b7f3a`, Border `#e8e5e1`, CTA `#2c2825`
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Muted `#b8a99a`, Accent `#f5f0eb`, Price `#f5f0eb`, Sale `#e07a5f`, Savings `#a3b87a`, Border `#3a3530`, CTA `#f5f0eb` bg / `#1a1714` text
- **Typography**: Heading `'Inter', system-ui, sans-serif` / Body `'Inter', system-ui, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark palette.
- **Mood**: A curated home goods catalog printed on premium matte paper

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/refined/RefinedCartItemRow.jsx` |
| OrderSummary | `src/layouts/refined/RefinedOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/refined/RefinedDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/refined/RefinedProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/refined/RefinedDeliveryDetailCard.jsx` |
| Background | `src/layouts/refined/RefinedBackground.jsx` |

**Custom illustrations**: `src/layouts/refined/illustrations/index.jsx` exports `DeliveryTruck`, `WhiteGloveHands`, `Storefront`, `ShieldLine` SVG components.

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Cart |
| `cart.emptyMessage` | Your home is waiting. |
| `cart.startShopping` | Start Shopping |
| `cart.continueShopping` | Continue Shopping |
| `cart.trendingHeading` | Worth a Look |
| `checkout.heading` | Checkout |
| `checkout.placeOrder` | Place Your Order |
| `summary.heading` | Your Order |
| `summary.checkoutCta` | Continue to Checkout |

## Requirements

1. All surfaces must use the warm stone PALETTE — the chromatic range is intentionally narrow and neutral.
2. Inter is used for both headings and body — unified sans-serif throughout.
3. Custom SVG illustrations from `illustrations/index.jsx` replace Lucide icons for delivery type and protection plan indicators in CartItemRow.
4. The illustration components (`DeliveryTruck`, `WhiteGloveHands`, `Storefront`, `ShieldLine`) accept standard size/color props.
5. RefinedBackground.jsx provides a page-level background treatment.
6. Sale color is a warm terracotta (`#c44a2a` light / `#e07a5f` dark), not standard red.
7. Savings color uses muted olive (`#6b7f3a` light / `#a3b87a` dark).
8. Dark mode uses the standard Patina warm dark palette (`#1a1714` page, `#242120` card).
9. CTA inverts in dark mode: light background with dark text.
10. All 6 layout components (5 slots + background) must maintain the restrained editorial aesthetic.
11. WCAG 2.1 AA compliance: neutral palette requires careful contrast verification.
12. Mobile (375px): illustrations scale to 16px minimum, clean Inter typography wraps naturally.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `refined` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Uses the standard Patina warm dark palette: page `#1a1714`,
card `#242120`, primary text `#f5f0eb`. The same restrained aesthetic translates to dark
surfaces without drama. Illustrations adapt color to match the dark text tokens.

## Mobile Notes

At 375px, Inter typography is among the most legible sans-serif fonts at narrow widths.
Custom SVG illustrations scale proportionally. The editorial restraint translates well to
small screens — less decoration means more room for content.

## Technical Notes

- Layout slots: `src/layouts/refined/`
- Custom illustrations: `src/layouts/refined/illustrations/index.jsx`
- Background component: `src/layouts/refined/RefinedBackground.jsx`
- Patina tone: `{ voice: 'Premium, warm, considered, quietly confident', fontFamily: "'Inter', system-ui, sans-serif", casing: 'normal', warmth: 'warm', formality: 'neutral' }`
- DS flag: `DS.isRefined`
- Copy source: `patinaCopy.js` key `refined`
- SVG illustration system built in 3 phases (see CHANGELOG for implementation history)
