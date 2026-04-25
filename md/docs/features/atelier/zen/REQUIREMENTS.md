# Zen -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Zen is the most restrained patina in the Atelier collection -- checkout as meditation. Noto
Sans JP at weight 300, maximum whitespace, hairline borders, and ultra-sparse layouts where
every element floats in deliberate negative space. The philosophy is mu (nothing/emptiness):
remove until what remains is only what's essential, then remove a little more.

Where Galleria strips for editorial cool, Zen strips for contemplative stillness. The
difference is in the typography (Noto Sans JP's Japanese-influenced proportions vs Inter's
Swiss precision) and the warmth (Zen's palette is stone and tea rather than pure black and
white). The result feels like a Japanese teahouse where commerce happens quietly, without
rushing anyone.

Zen includes a unique ambient feature: drifting cherry blossom petals (SakuraBlossoms.jsx)
that float across the viewport, adding a living, contemplative dimension to the experience.

## Visual Identity

- **Color Palette**:
  - Light: page `#fafafa`, card `#f5f2ee` (warm stone), text `#2d2926` (charcoal brown), muted `#8a8580`, dim `#b0a8a0`, accent `#374151`, price `#2d2926`, sale `#8a8580` (muted -- no bright sale color), border `#e8e4df` (warm hairline), CTA `#2d2926`/`#fafafa`
  - Dark: page `#1a1a1a`, card `#1a1917`, text `#e8e2da`, muted `#a09890`, dim `#6a6460`, accent `#a09890`, price `#e8e2da`, sale `#a09890`, border `#3a3632`, CTA `#e8e2da`/`#1a1a1a`
- **Typography**: Noto Sans JP for headings (weight 300 -- light, Japanese-proportioned). Noto Sans for body text. Uppercase labels with 0.2-0.3em letter-spacing. Weight 300 throughout for maximum airiness.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Dark palette uses warm near-black (`#1a1a1a`) with tea-stained text (`#e8e2da`). Extremely subtle -- dark and light mode are closer together than any other patina.
- **Mood**: Japanese teahouse -- still water, stone garden, unhurried contemplation

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `ZenCartItemRow.jsx` | CartItemRow | Full-width square images with 32px bottom margin, weight-300 type, hairline borders, extreme spacing |
| `ZenOrderSummary.jsx` | CartOrderSummary | No card container at all -- just floating labels. Heading is 0.8125rem uppercase with 0.3em letter-spacing |
| `ZenDeliveryGroup.jsx` | DeliveryGroup | Ultra-minimal delivery group headers |
| `ZenProductCarousel.jsx` | ProductCarousel | Sparse product strip with contemplative spacing |
| `ZenDeliveryDetailCard.jsx` | DeliveryDetailCard | Minimal delivery detail rendering |
| `SakuraBlossoms.jsx` | (ambient) | 12 SVG cherry blossom petals that drift across the viewport with CSS keyframe animations. Randomized size, position, opacity, and rotation. `pointer-events: none`, `z-index: 0`. |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Cart |
| `cart.emptyMessage` | Empty. A fresh beginning. |
| `cart.startShopping` | Begin |
| `cart.continueShopping` | Continue |
| `cart.trendingHeading` | Considered |
| `cart.recentlyViewedHeading` | Revisited |
| `cart.removeButton` | Remove |
| `cart.saveButton` | Save |
| `cart.protectionAdd` | Protect |
| `cart.protectionAdded` | Protected |
| `cart.protectionDetails` | Coverage |
| `cart.giftCheckbox` | Gift |
| `checkout.heading` | Checkout |
| `checkout.placeOrder` | Complete |
| `checkout.shippingHeading` | Destination |
| `checkout.paymentHeading` | Payment |
| `signIn.linkText` | Enter |

Voice: Contemplative, sparse, deliberate. Single-word labels wherever possible. "Begin" not
"Start Shopping." "Complete" not "Place Order." "Considered" not "Trending Now." Every word
is weighed before it's placed. No exclamation marks. No urgency. The copy breathes.

## Requirements

1. All type must use weight 300 (light) -- no bold, no semibold, no medium anywhere
2. Headings must use Noto Sans JP for Japanese-proportioned letterforms
3. Labels must be uppercase with 0.2-0.3em letter-spacing -- tiny, precise, like stone engravings
4. Product images must render at full width with 1:1 aspect ratio and 32px bottom margin
5. The order summary must have NO card container -- just floating labels and values on the page background
6. Borders must be hairline (1px) using warm stone colors (`#e8e4df` light / `#3a3632` dark)
7. Sale prices must use muted tone (`#8a8580`) -- never red, never bright. Sales are quiet events.
8. The SakuraBlossoms ambient animation must render behind all content with `pointer-events: none`
9. SakuraBlossoms must respect `prefers-reduced-motion` and disable when reduced motion is preferred
10. Spacing between elements must be generous -- 1.5rem gaps minimum, 3rem between sections
11. WCAG 2.1 AA: 5:1 minimum. Charcoal `#2d2926` on stone `#f5f2ee` passes. Weight 300 needs extra contrast headroom.
12. Mobile (375px): maintain spacious feel through proportional spacing reduction, not elimination

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `zen` |

## Dark Mode Notes

Zen supports opt-in dark mode. The dark palette is the subtlest transition in Atelier -- warm
stone shifts to warm shadow. Page canvas `#1a1a1a`, card `#1a1917` (barely distinguishable
from canvas), text `#e8e2da` (dried paper). The hairline borders darken to `#3a3632`. The
overall effect is remarkably similar to light mode in luminance contrast, creating continuity
across the toggle. Brand colors are adapted via `getDarkBrandColor()`.

## Mobile Notes

At 375px, Zen's extreme negative space compresses proportionally but never collapses. The
full-width 1:1 images scale naturally. Weight-300 type at small sizes requires careful
contrast verification -- light fonts on small screens are a WCAG risk area. The SakuraBlossoms
animation continues at mobile but uses smaller petals to avoid dominating the narrow viewport.

## Technical Notes

- Layout slots: `src/layouts/zen/` (6 files -- includes SakuraBlossoms.jsx ambient component)
- Copy: `src/data/patinaCopy.js` -> `zen` section
- DS: `createDS('zen')` in `src/utils/ds.js`
- CSS class: `.zen`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isZen` flag
- Uses `getDarkBrandColor()` for brand accent adaptation in dark mode
- SakuraBlossoms uses `useMemo` for randomized petal positions, ensuring stable renders
