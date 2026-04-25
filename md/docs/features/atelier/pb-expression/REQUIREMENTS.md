# PB Expression — Brand Expression Patina (Pottery Barn)

> Created: 2026-03-29 | v1.0.7.9

## Overview

PB Expression is the Pottery Barn brand expression patina — a layout-slot-driven styling
mode that amplifies the Pottery Barn visual identity into a more opinionated checkout
experience. Montserrat typography (both heading and body) gives it the warm, approachable
American home aesthetic that PB owns. The palette is warm ivory with deep Pottery Barn
red accents (`#990000`).

The voice is warm traditional American home: "Your Home" (cart heading), "Bring It Home"
(checkout CTA), "Start Building Your Home" (empty cart), "Loved Right Now" (trending).
Every piece of copy reinforces PB's position as the brand that helps you build the home
you want.

## Visual Identity

- **Color Palette (Light)**: Page `#fffaf5`, Card `#faf5ef`, Text `#1a1714`, Accent `#990000` (PB red), Price `#1a1714`, Sale `#990000`, Border `#e5ddd5`, CTA `#990000` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1714`, Card `#242120`, Text `#f5f0eb`, Accent `#d4c4a8`, Sale `#ff6b6b`, Border `#3a3530`, CTA `#cc4444` bg / `#ffffff` text
- **Typography**: Heading `'Montserrat', 'Helvetica Neue', Arial, sans-serif` / Body `'Montserrat', 'Helvetica Neue', Arial, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Standard Patina warm dark palette with PB red CTA.
- **Mood**: A Pottery Barn catalog come to life — warm, inviting, aspirational

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/pb-expression/PbExpressionCartItemRow.jsx` |
| OrderSummary | `src/layouts/pb-expression/PbExpressionOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/pb-expression/PbExpressionDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/pb-expression/PbExpressionProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/pb-expression/PbExpressionDeliveryDetailCard.jsx` |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Home |
| `cart.emptyMessage` | Your home is waiting. Let's fill it with pieces you love. |
| `cart.startShopping` | Start Building Your Home |
| `cart.continueShopping` | Keep Building |
| `cart.trendingHeading` | Loved Right Now |
| `cart.recentlyViewedHeading` | Recently Admired |
| `cart.proceedToCheckout` | Bring It Home |
| `cart.checkoutButton` | Bring It Home |
| `signIn.signedIn` | Welcome home, {name}. |
| `signIn.gateHeading` | Welcome Home |

## Requirements

1. All surfaces must use the PB Expression PALETTE — warm ivory with PB red accents.
2. Montserrat is used for both headings and body — unified brand font throughout.
3. PB red (`#990000`) is the CTA and accent color in light mode. Dark mode softens to `#cc4444`.
4. "Home" metaphor must be consistent across all copy: "Your Home" (cart), "Bring It Home" (CTA), "Welcome home" (sign-in).
5. Works with all 8 active brands, but is designed to shine with Pottery Barn specifically.
6. Dark mode uses standard Patina warm dark palette with adapted PB accent colors.
7. All 5 layout slots must maintain the warm American home aesthetic.
8. WCAG 2.1 AA compliance: `#990000` on ivory must pass 4.5:1.
9. Mobile (375px): Montserrat reads well at narrow widths, warm palette persists.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `pbExpression` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Standard Patina warm dark palette. Light accent becomes warm
parchment (`#d4c4a8`). CTA buttons use softened red (`#cc4444`).

## Mobile Notes

At 375px, Montserrat is a reliable narrow-viewport font. The warm ivory palette translates
naturally to mobile. "Bring It Home" CTA remains prominent.

## Technical Notes

- Layout slots: `src/layouts/pb-expression/`
- Patina tone: `{ voice: 'Warm traditional American home, confident', fontFamily: "'Montserrat', 'Helvetica Neue', Arial, sans-serif", casing: 'normal', warmth: 'warm', formality: 'neutral' }`
- DS flag: `DS.isPbExpression`
- Copy source: `patinaCopy.js` key `pbExpression`
