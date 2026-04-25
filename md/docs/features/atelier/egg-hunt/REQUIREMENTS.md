# Egg Hunt — Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Egg Hunt is a seasonal spring/Easter patina — playful pastels, rounded corners, speckled
egg accents, and the unmistakable personality of a Saturday morning Easter basket. Fredoka
headings bounce with friendly weight; Nunito body text keeps things warm and readable. The
palette layers soft pinks, sage greens, lavenders, and sunny yellows in a way that reads as
spring morning rather than candy store.

The voice is exclamatory, warm, and delightful. Copy says "Your Basket" (not "Your Cart"),
"Hop to Checkout!" (CTA), "Keep Hunting" (continue shopping), "Put Back" (remove), and
"Hidden for Later" (saved items). Every interaction feels like finding another egg in the
garden.

## Visual Identity

- **Color Palette (Light)**: Page `#fdf8f0`, Card `#ffffff`, Text `#4a3728`, Accent `#e8a0d0` (pink), Sage `#8bc8a0`, Card Border `#f0dde8`, Price `#4a3728`, Sale `#d05080`, CTA `#8bc8a0` bg / `#ffffff` text
- **Color Palette (Dark)**: Page `#1a1520`, Card `#242028`, Text `#f0e8f0`, Accent `#e8a0d0`, Sage `#8bc8a0`, Card Border `#3a2840`, Price `#f0e8f0`, Sale `#ff80b0`, CTA `#8bc8a0` bg / `#1a1520` text
- **Egg Colors (Light)**: `#f5c6d0` (pink), `#c8e6c0` (green), `#d0d8f8` (blue), `#f8e8b0` (yellow), `#e0c8f0` (lavender)
- **Egg Colors (Dark)**: `#5a3040`, `#2a4830`, `#2a3050`, `#4a4020`, `#3a2848`
- **Typography**: Heading `'Fredoka', 'Nunito', sans-serif` / Body `'Nunito', 'Helvetica Neue', sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Deep plum canvas with pastel accents.
- **Mood**: A spring morning Easter egg hunt in a sunlit garden

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/egg-hunt/EggHuntCartItemRow.jsx` |
| OrderSummary | `src/layouts/egg-hunt/EggHuntOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/egg-hunt/EggHuntDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/egg-hunt/EggHuntProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/egg-hunt/EggHuntDeliveryDetailCard.jsx` |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Basket |
| `cart.emptyMessage` | Your basket is empty! Time to go hunting. |
| `cart.checkoutButton` | Hop to Checkout! |
| `cart.continueShopping` | Keep Hunting |
| `cart.removeItem` | Put Back |
| `cart.saveForLaterAction` | Hide for Later |
| `cart.savedForLaterHeading` | Hidden for Later |
| `cart.moveToCart` | Add to Basket |
| `cart.orderSummary` | Basket Peek |
| `cart.promoCode` | Secret Code |
| `cart.shareButton` | Share Your Basket |
| `checkout.heading` | Almost There! |
| `checkout.placeOrder` | Place My Order! |
| `confirmation.heading` | You Found Everything! |
| `confirmation.thankYou` | Your order is on its way. What a haul! |
| `delivery.shipToHome` | Deliver to Your Nest |
| `delivery.whiteGlove` | Special Delivery |

## Requirements

1. All surfaces must use the PALETTE constants — pastels must stay soft and spring-like, never garish.
2. Fredoka is the heading font only — Nunito handles all body text, labels, and form fields.
3. Egg Hunt is the rare patina that uses rounded corners — this is an explicit exception to the "No Rounded Corners" rule.
4. The `EasterEgg` inline SVG component renders decorative speckled egg accents at 14px default size.
5. The `eggColors` array provides 5 rotating pastel accent colors for decorative elements.
6. Sage green (`#8bc8a0`) is the CTA color in both light and dark modes — white text on sage.
7. Pink accent (`#e8a0d0`) is for decorative elements and secondary highlights.
8. Copy must maintain the playful egg-hunt metaphor throughout: "Basket" not "Cart", "Hunt" not "Shop", "Nest" not "Home".
9. All 5 layout slots must share the spring garden personality.
10. WCAG 2.1 AA compliance: pastel palette requires careful contrast testing. Body text on `#fdf8f0` must pass 5:1.
11. Mobile (375px): rounded corners and egg decorations scale proportionally. Fredoka headings stay bouncy.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `eggHunt` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Deep plum canvas (`#1a1520`) gives the spring pastels a
nighttime garden feel. Egg colors darken to muted jewel tones. Sage green CTA remains
the same hue but with dark text. The playful personality persists in the dark.

## Mobile Notes

At 375px, Fredoka and Nunito are both excellent narrow-viewport fonts. Rounded corners
remain at comfortable radii. Easter egg decorations scale to smaller sizes without
losing legibility. The spring garden palette reads warmly on small screens.

## Technical Notes

- Layout slots: `src/layouts/egg-hunt/`
- Patina tone: `{ voice: 'Playful, warm, spring morning, delightful surprises hiding everywhere', fontFamily: "'Fredoka', 'Nunito', sans-serif", casing: 'normal', punctuation: 'exclamatory', warmth: 'warm', formality: 'casual' }`
- DS flag: `DS.isEggHunt`
- Copy source: `patinaCopy.js` key `eggHunt`
- Custom `EasterEgg` SVG component for decorative speckled egg accents
- Rounded corners allowed (exception to production rule)
