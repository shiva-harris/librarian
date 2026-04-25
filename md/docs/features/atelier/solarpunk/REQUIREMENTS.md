# Solarpunk -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Solarpunk imagines checkout after the green transition -- optimistic, community-minded, and
rooted in the belief that commerce can be a force for good. Nunito's rounded letterforms
provide approachable warmth, a leaf-green and warm-yellow palette channels nature and
sunlight, and rounded 1rem containers create an organic, inviting architecture. Copy speaks
in terms of sustainability, community, and shared purpose.

This patina explores a specific future: what does a premium retailer's checkout look like
when sustainability isn't a marketing badge but the organizing principle? Products aren't
just purchased, they're adopted into a lifestyle. Protection plans aren't insurance, they're
"sustainable protection." The cart isn't a transaction container -- it's a step toward a
better world. Idealistic? Absolutely. But the design system needs to prove it can carry that
voice without breaking.

## Visual Identity

- **Color Palette**:
  - Named colors: Leaf `#2d8a4e`, Warm Yellow `#e8b830`, Soft Green `#dcefd7`, Cream `#faf8f2`
  - Dark variants: Dark Leaf `#5ab87a`, Dark Gold `#daa520`
  - Light: page `#f5faf5` (green tint), card `#ffffff`, text `#2a2a2a`, muted `#5a5a5a`, accent Leaf, sale Leaf, border `#d4e8cc` (soft green), CTA Leaf/white
  - Dark: page `#1a2418` (forest night), card `#242120`, text `#f5f0eb`, muted `#b8a99a`, accent Dark Leaf, sale Dark Leaf, border `#3a3632`, CTA Dark Leaf/white
- **Typography**: Nunito for both headings and body -- rounded terminals and open apertures create an inherently friendly, approachable typeface. Heading weights at 700 for warmth with authority. Body weights at 400-600.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Dark canvas is `#1a2418` -- a forest green-tinted black rather than pure black. Leaf brightens to `#5ab87a`, Yellow warms to `#daa520` (goldenrod). The sustainable palette persists in darkness.
- **Mood**: Community garden at golden hour -- hopeful, warm, collaborative

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `SolarpunkCartItemRow.jsx` | CartItemRow | 1rem rounded corners, 4:3 product images, green gradient accents, community-forward copy, leaf/gold color system |
| `SolarpunkOrderSummary.jsx` | CartOrderSummary | Soft green backgrounds, leaf-colored CTA, gradient borders, sustainability messaging |
| `SolarpunkDeliveryGroup.jsx` | DeliveryGroup | Nature-inspired delivery group headers |
| `SolarpunkProductCarousel.jsx` | ProductCarousel | Rounded cards with soft green accents, warm product presentation |
| `SolarpunkDeliveryDetailCard.jsx` | DeliveryDetailCard | Sustainability-themed delivery detail cards |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Cart |
| `cart.emptyMessage` | Your cart is empty -- let's find something sustainable and beautiful. |
| `cart.startShopping` | Explore |
| `cart.continueShopping` | Keep Exploring |
| `cart.trendingHeading` | Community Favorites |
| `cart.recentlyViewedHeading` | Recently Explored |
| `checkout.heading` | Checkout |
| `checkout.placeOrder` | Place Your Order |
| `checkout.shippingHeading` | Delivery Address |
| `checkout.paymentHeading` | Payment |
| `checkout.whiteGloveDescription` | Delivered, placed in your home, and packaging responsibly recycled. |
| `checkout.orderProtected` | Your order is in good hands. |
| `signIn.linkText` | Join the community |

Voice: Optimistic, sustainable, community-oriented. Not preachy -- the sustainability messaging
is woven naturally into standard checkout copy. "Community Favorites" not "Trending Now."
"Explore" not "Shop." "Packaging responsibly recycled" instead of "packaging removal." The
voice believes in a better world and invites you along without lecturing.

## Requirements

1. Card containers must use 1rem (16px) border-radius for organic, approachable shapes
2. Product images must render at 4:3 aspect ratio with 0.75rem top border-radius
3. Headings and body must both use Nunito for consistent warmth
4. The Leaf/Warm Yellow dual-color system must be used consistently: Leaf for primary actions and accents, Warm Yellow for highlights and secondary accents
5. Soft Green (`#dcefd7`) must be used as subtle background tinting for sections and highlights
6. CTA buttons must use Leaf green background -- not the standard brand color
7. Sustainability-themed copy must appear naturally in checkout flow without being forced
8. White Glove delivery description must reference responsible recycling of packaging
9. Dark mode canvas must have a green tint (`#1a2418`) to maintain the nature connection
10. Borders must use soft green (`#d4e8cc`) in light mode for a natural, organic feel
11. WCAG 2.1 AA: 5:1 minimum. Dark text `#2a2a2a` on green-tinted `#f5faf5` passes. Leaf `#2d8a4e` as CTA background with white text must be verified.
12. Mobile (375px): rounded corners persist, nature palette maintains warmth on narrow viewports

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `solarpunk` |

## Dark Mode Notes

Solarpunk supports opt-in dark mode. The dark canvas is uniquely green-tinted (`#1a2418`)
rather than neutral black -- maintaining the nature connection even in darkness. Leaf green
brightens to `#5ab87a` for visibility on dark backgrounds. Warm Yellow shifts to goldenrod
`#daa520`. Card backgrounds use the standard warm dark palette (`#242120`). Soft Green
backgrounds shift to `#2e2a27`. The overall effect is a forest at night -- still green,
still alive, just quieter.

## Mobile Notes

At 375px, Solarpunk's 1rem rounded corners persist on all containers. The 4:3 product
images scale naturally to the full card width. Nunito's rounded terminals remain highly
readable at mobile sizes. The soft green backgrounds provide gentle visual separation
without heavy borders. Community-forward copy labels (e.g., "Community Favorites") fit
comfortably at mobile widths.

## Technical Notes

- Layout slots: `src/layouts/solarpunk/` (5 files)
- Copy: `src/data/patinaCopy.js` -> `solarpunk` section
- DS: `createDS('solarpunk')` in `src/utils/ds.js`
- CSS class: `.solarpunk`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isSolarpunk` flag
- Named color constants: `LEAF = '#2d8a4e'`, `WARM_YELLOW = '#e8b830'`, `SOFT_GREEN = '#dcefd7'`, `CREAM = '#faf8f2'`
- Dark variants: `DARK_LEAF = '#5ab87a'`, `DARK_GOLD = '#daa520'`
