# Bazaar — Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Bazaar brings the warmth and vibrancy of an Indian marketplace to checkout — saffron,
indigo, vermillion, and turmeric in a layered visual tapestry. Playfair Display headings
lend editorial gravitas while system-ui body text keeps everything readable. Brass inlay
borders and warm accent colors create premium marketplace energy without falling into
cliches.

The voice is warm, abundant, and inviting. Copy says "Your Selections" and "Fresh Finds"
(trending) — a curated market stall, not a generic shopping cart. The patina walks a
careful line: celebrating the visual richness of bazaar culture while maintaining the
premium positioning that WSI brands demand.

## Visual Identity

- **Color Palette (Light)**: Page `#faf5ee`, Card `#fdf9f3`, Text `#1a2456` (deep indigo), Accent `#e8a025` (saffron), Sale `#c4372e` (vermillion), Border `#e8dcc8`, Border Accent `#d4a030`, CTA `#1a2456`
- **Color Palette (Dark)**: Page `#0d1230` (deep indigo), Card `#141840`, Text `#f0e8d8`, Accent `#e8a025`, Sale `#ff6b6b`, Border `#2a2e56`, CTA `#e8a025` bg / `#0d1230` text
- **Typography**: Heading `'Playfair Display', Georgia, serif` / Body `system-ui, -apple-system, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Deep indigo canvas with saffron accents.
- **Mood**: A curated stall in a premium bazaar at golden hour

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/bazaar/BazaarCartItemRow.jsx` |
| OrderSummary | `src/layouts/bazaar/BazaarOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/bazaar/BazaarDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/bazaar/BazaarProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/bazaar/BazaarDeliveryDetailCard.jsx` |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Selections |
| `cart.emptyMessage` | Your collection awaits. |
| `cart.startShopping` | Explore |
| `cart.continueShopping` | Continue Exploring |
| `cart.trendingHeading` | Fresh Finds |
| `checkout.heading` | Complete Your Order |
| `checkout.placeOrder` | Place Your Order |
| `summary.heading` | Order Details |
| `summary.total` | Grand Total |
| `summary.checkoutCta` | Complete Your Order |
| `rewards.thankYouGold` | Gold Merchant -- the bazaar knows your name. |

## Requirements

1. All surfaces must use the PALETTE constants — deep indigo (`#1a2456`) and saffron (`#e8a025`) are the primary pair.
2. Brass inlay borders use `borderAccent` token (`#d4a030` light / `#e8a025` dark).
3. Playfair Display headings applied via inline `fontFamily` style.
4. The deep indigo text color (`#1a2456`) replaces standard dark text in light mode.
5. Dark mode canvas is deep indigo (`#0d1230`), not standard dark brown — maintaining the bazaar night-market feel.
6. CTA inverts in dark mode: saffron background with deep indigo text.
7. Vermillion (`#c4372e`) for sale prices in light mode, `#ff6b6b` in dark.
8. All 5 layout slots must share the warm marketplace aesthetic.
9. WCAG 2.1 AA compliance: indigo text on warm cream must pass 5:1, saffron on indigo must pass 4.5:1.
10. Mobile (375px): brass borders scale to subtle accent lines, Playfair headings remain readable.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `bazaar` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. The dark palette transforms the bazaar into a night market:
deep indigo canvas (`#0d1230`), saffron accents glowing against dark blue surfaces.
CTA buttons become saffron (`#e8a025`) on dark indigo. The warmth of the marketplace
persists even after sundown.

## Mobile Notes

At 375px, cart items stack vertically. Brass border accents scale to subtle left-edge
indicators. The warm cream-on-indigo palette reads well on small screens.

## Technical Notes

- Layout slots: `src/layouts/bazaar/`
- Patina tone: `{ voice: 'Warm marketplace, abundant, inviting', fontFamily: "'Playfair Display', Georgia, serif", casing: 'normal', warmth: 'warm', formality: 'neutral' }`
- DS flag: `DS.isBazaar`
- Copy source: `patinaCopy.js` key `bazaar`
