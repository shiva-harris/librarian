# Carbon Steel — Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Carbon Steel channels the professional kitchen — blue-black seasoning earned through
heat and use. The palette draws from the surface of a well-maintained carbon-steel pan:
cool metallic tones, hot copper accents, and the confidence of someone who knows their
way around a brigade. DM Sans headings keep it clean and modern; the copy borrows
kitchen-brigade vocabulary ("fire the order", "the pass", "on the rail").

This is the patina for Williams-Sonoma at its most professional. Not pretending to be
a restaurant — using the visual language of one.

## Visual Identity

- **Color Palette (Light)**: Page `#f5f2ef`, Card `#ffffff`, Text `#2a2e34`, Accent `#a06030` (hot copper), Sale `#b89040`, Border `#c8c4be`, CTA `#2a2e34`
- **Color Palette (Dark)**: Page `#0d1117`, Card `#161b22`, Text `#f0ece8`, Accent `#c87533`, Sale `#d4a04a`, Border `#2d3340`, CTA `#c87533`
- **Typography**: Heading `'DM Sans', 'Inter', system-ui, sans-serif` / Body `system-ui, -apple-system, sans-serif`
- **Dark Mode**: Opt-in (not isDarkFirst). Deep blue-black like a seasoned pan surface.
- **Mood**: A professional kitchen at the pass — focused, precise, earned

## Layout Slot Components

| Slot | File |
|------|------|
| CartItemRow | `src/layouts/carbon-steel/CarbonSteelCartItemRow.jsx` |
| OrderSummary | `src/layouts/carbon-steel/CarbonSteelOrderSummary.jsx` |
| DeliveryGroup | `src/layouts/carbon-steel/CarbonSteelDeliveryGroup.jsx` |
| ProductCarousel | `src/layouts/carbon-steel/CarbonSteelProductCarousel.jsx` |
| DeliveryDetailCard | `src/layouts/carbon-steel/CarbonSteelDeliveryDetailCard.jsx` |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | The Pass |
| `cart.emptyMessage` | The pass is clear. Nothing on the rail. |
| `cart.startShopping` | Start Ordering |
| `cart.continueShopping` | Back to the Line |
| `cart.trendingHeading` | On the Rail |
| `cart.recentlyViewedHeading` | Recently Plated |
| `checkout.heading` | Fire the Order |
| `checkout.placeOrder` | Service |
| `summary.heading` | The Ticket |
| `summary.total` | All Day |
| `summary.checkoutCta` | Fire the Order |

## Requirements

1. All surfaces must use the PALETTE constants — no hardcoded Tailwind colors.
2. Hot copper accent (`#a06030` light / `#c87533` dark) is the primary accent for links, prices, and interactive highlights.
3. DM Sans headings applied via inline `fontFamily` style.
4. Kitchen brigade copy must be consistent across all surfaces — "The Pass" (cart), "The Ticket" (summary), "Fire the Order" (CTA), "Service" (place order).
5. Dark mode blue-black palette (`#0d1117` page, `#161b22` card) must maintain clean metallic feel.
6. CTA inverts in dark mode: copper background (`#c87533`) with dark text (`#0d1117`).
7. All 5 layout slots must share the same professional kitchen aesthetic.
8. WCAG 2.1 AA compliance: minimum 5:1 contrast for body text in both modes.
9. Mobile (375px): clean vertical stacking, no overflow, metallic borders remain crisp.

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `carbonSteel` |

## Dark Mode Notes

Opt-in via Ctrl+Shift+M. Dark palette uses a GitHub-style deep blue-black (`#0d1117`)
as canvas, evoking the surface of a well-seasoned carbon-steel pan. Copper accents
become brighter in dark mode for contrast. CTA buttons swap to copper background
with dark text.

## Mobile Notes

At 375px, the clean sans-serif typography scales well. Metallic borders use single-pixel
solid lines. Cart items stack vertically with the same professional restraint as desktop.

## Technical Notes

- Layout slots: `src/layouts/carbon-steel/`
- Patina tone: `{ voice: 'Professional kitchen, precise, earned', fontFamily: "'DM Sans', 'Inter', sans-serif", casing: 'normal', warmth: 'neutral', formality: 'professional' }`
- DS flag: `DS.isCarbonSteel`
- Copy source: `patinaCopy.js` key `carbonSteel`
