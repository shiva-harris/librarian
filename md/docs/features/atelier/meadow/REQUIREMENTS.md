# Meadow -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Meadow is the pastoral counterpoint to brutalism and cyberpunk -- checkout reimagined as a
morning walk through a wildflower field. Lora italic headings, earthy moss/sage/wheat/clay
tones, soft rounded corners (12px), and copy that speaks in gentle nature metaphors. Items
aren't removed, they're "uprooted." Protection plans aren't added, they're "sheltered."
The cart isn't emptied -- the basket is waiting to be filled with something lovely.

This patina explores what happens when commerce adopts the language and rhythm of the natural
world. It's warm without being saccharine, organic without being hippy, and proves that
checkout can have a personality rooted in something other than technology or minimalism.

## Visual Identity

- **Color Palette**:
  - Named colors: Moss `#5a7a5a`, Sage `#8faf8f`, Wheat `#d4b896`, Clay `#a67c5b`
  - Light: page `#ffffff`, card `#faf6f0` (warm cream), text `#4a3728` (earth brown), muted `#8a7a6a`, accent Moss, sale Moss, border `#d4b89666` (translucent wheat), CTA Moss/white
  - Dark: page `#2a2420`, card `#342e28`, text `#f0e8dc`, muted `#b8a898`, accent Sage, sale Sage, border `#4a3e34`, CTA Sage/dark brown
- **Typography**: Lora (italic) for headings -- a warm, humanist serif. Source Sans 3 for body text -- clean but not clinical. Heading weights at 600 italic for a hand-lettered quality.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Dark palette shifts from brown earth tones (`#2a2420` canvas) to warm parchment text (`#f0e8dc`). Moss becomes Sage. The warmth persists.
- **Mood**: English country garden at golden hour -- unhurried, warm, quietly confident

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `MeadowCartItemRow.jsx` | CartItemRow | 12px rounded corners, italic headings, moss/sage action links, nature-metaphor copy |
| `MeadowOrderSummary.jsx` | CartOrderSummary | Cream card with rounded corners, italic heading ("Your Harvest"), translucent wheat borders |
| `MeadowDeliveryGroup.jsx` | DeliveryGroup | Pastoral delivery group headers with nature-themed labels |
| `MeadowProductCarousel.jsx` | ProductCarousel | Warm product cards with Lora headings and earthy palette |
| `MeadowDeliveryDetailCard.jsx` | DeliveryDetailCard | Pastoral delivery detail rendering |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Basket |
| `cart.emptyMessage` | Your basket is empty -- time to gather something lovely. |
| `cart.startShopping` | Explore |
| `cart.continueShopping` | Keep Exploring |
| `cart.trendingHeading` | Fresh Picks |
| `cart.recentlyViewedHeading` | Recently Admired |
| `cart.removeButton` | Uproot |
| `cart.saveButton` | Set Aside |
| `cart.giftCheckbox` | Bundle as a gift |
| `cart.protectionAdd` | Add Shelter |
| `cart.protectionAdded` | Sheltered |
| `cart.saleLabel` | Fresh Price |
| `cart.clearanceLabel` | Last Harvest |
| `checkout.heading` | Checkout |
| `checkout.placeOrder` | Place Your Order |
| `checkout.shippingHeading` | Delivery Address |
| `signIn.linkText` | Come on in |

Voice: Pastoral, gentle, nature metaphors. Never twee or childish -- this is a confident
adult voice that happens to find beauty in growing things. Remove = "Uproot." Save = "Set
Aside." Protection = "Shelter." Every interaction maps to a natural process.

## Requirements

1. All card containers must use 12px border-radius -- the only patina (besides Bubblegum) with rounded corners in Atelier
2. Headings must use Lora italic at weight 600 for a warm, humanist serif feel
3. Body text must use Source Sans 3 for clean readability against the decorative headings
4. The four named colors (Moss, Sage, Wheat, Clay) must be used consistently across all components
5. Borders must use translucent wheat (`#d4b89666`) for a soft, organic edge
6. Sale indicators must use Moss green, never red -- nature doesn't do red price tags
7. Order summary heading must read "Your Harvest" (via patinaCopy)
8. Checkout CTA must read "Gather & Go" (via patinaCopy)
9. All nature metaphor copy must be internally consistent -- no mixing garden and ocean metaphors
10. WCAG 2.1 AA: 5:1 minimum. Earth brown text `#4a3728` on cream `#faf6f0` must be verified
11. Mobile (375px): rounded corners persist, cards stack with maintained warmth

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `meadow` |

## Dark Mode Notes

Meadow supports opt-in dark mode. The dark palette trades bright earth tones for deeper,
twilight versions: canvas becomes `#2a2420` (dark loam), text becomes `#f0e8dc` (dried
parchment). Moss (`#5a7a5a`) lightens to Sage (`#8faf8f`) so it remains visible on dark
backgrounds. Borders shift to solid `#4a3e34`. The rounded corners and warm typography
persist -- it feels like the same garden at dusk.

## Mobile Notes

At 375px, Meadow's 12px rounded corners persist on all cards. The italic Lora headings
scale naturally. Cream card backgrounds provide gentle visual separation on narrow viewports
without heavy borders. Body text in Source Sans 3 remains highly readable at mobile sizes.
Nature-metaphor copy tends to be slightly longer than terse alternatives, so ensure labels
like "Bundle as a gift" don't overflow on narrow containers.

## Technical Notes

- Layout slots: `src/layouts/meadow/` (5 files)
- Copy: `src/data/patinaCopy.js` -> `meadow` section
- DS: `createDS('meadow')` in `src/utils/ds.js`
- CSS class: `.meadow`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isMeadow` flag
- Named color constants (MOSS, SAGE, WHEAT, CLAY) are defined in each layout component for consistency
