# Bubblegum -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Bubblegum is checkout as a candy store -- playful, colorful, unapologetically fun. Fredoka
headings bounce with rounded letterforms, Comic Neue body text adds a hand-drawn warmth, and
a rotating palette of five candy colors (pink, grape, sunshine, mint, sky) ensures every cart
item gets its own accent. Dashed borders replace solids, 20px border-radius softens every
edge, and gradient CTAs shimmer from hot pink to grape purple.

This patina asks a provocative question for a premium retailer: can checkout be joyful? Not
in a corporate "we value your experience" way, but genuinely, unabashedly fun. Bubblegum is
the answer for a Gen Z or family-oriented audience that finds minimalism cold and brutalism
intimidating. It proves the design system can handle playful extremes without breaking
business logic.

## Visual Identity

- **Color Palette**:
  - Named colors: Pink `#e91e8c`, Grape `#8b5cf6`, Sunshine `#f59e0b`, Mint `#10b981`, Sky `#3b82f6`
  - Rotating CANDY_COLORS array cycles through all five per cart item
  - Light: page `#ffffff`, card `#fdf2f8` (pink tint), text `#3a1850` (deep plum), muted `#8a6a9e`, accent Pink, price Pink, sale Sunshine, border `#e91e8c55` (translucent pink), CTA gradient `135deg` Pink -> Grape
  - Dark: page `#1a0a2e` (deep purple), card `#2a1840`, text `#f5e8ff` (lavender white), muted `#c4a8d8`, accent Pink, price Pink, sale Sunshine, border `#4a3860`, CTA same gradient
- **Typography**: Fredoka for headings -- rounded, bouncy, inherently playful. Comic Neue for body text -- handwritten feel without Comic Sans's stigma. Exclamation marks are encouraged.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Dark mode shifts to deep purple (`#1a0a2e`) rather than black -- even darkness is colorful. The gradient CTA persists unchanged across light and dark.
- **Mood**: Candy shop on a Saturday afternoon -- bright, energetic, zero pretension

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `BubblegumCartItemRow.jsx` | CartItemRow | 20px rounded corners, rotating candy-color accent bars, dashed borders, Fredoka names, Comic Neue details |
| `BubblegumOrderSummary.jsx` | CartOrderSummary | Pink-tinted card, gradient CTA button (pink to grape), candy-colored savings, playful copy |
| `BubblegumDeliveryGroup.jsx` | DeliveryGroup | Playful delivery group headers with candy accents |
| `BubblegumProductCarousel.jsx` | ProductCarousel | Candy-colored product cards with rotating accents |
| `BubblegumDeliveryDetailCard.jsx` | DeliveryDetailCard | Playful delivery detail rendering |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Your Cart! |
| `cart.emptyMessage` | Your cart is sooo empty! Let's fix that! |
| `cart.startShopping` | Let's Shop! |
| `cart.continueShopping` | Keep Going! |
| `cart.trendingHeading` | What's Hot! |
| `cart.recentlyViewedHeading` | You Loved These! |
| `cart.removeButton` | Bye Bye! |
| `cart.saveButton` | Save for Later! |
| `cart.giftCheckbox` | It's a gift! |
| `cart.protectionAdd` | Protect It! |
| `cart.protectionAdded` | Yay, Protected! |
| `cart.protectionDetails` | What do I get?! |
| `cart.saleLabel` | On Sale! |
| `checkout.heading` | Checkout! |
| `checkout.placeOrder` | Place My Order! |
| `checkout.shippingHeading` | Where Should We Send It? |
| `checkout.paymentHeading` | Payment Time! |
| `signIn.linkText` | Hey, sign in! |

Voice: Playful, exclamatory, fun. Every sentence gets an exclamation mark. Copy is warm,
enthusiastic, and speaks directly to the shopper. "Bye Bye!" not "Remove." "Yay, Protected!"
not "Protection plan added." The voice of a friend who's genuinely excited you're buying
something.

## Requirements

1. All card containers must use 20px border-radius -- the roundest patina in Atelier
2. Headings must use Fredoka for its naturally rounded, bouncy letterforms
3. Body text must use Comic Neue -- handwritten warmth without Comic Sans baggage
4. Each cart item must receive a different candy color accent from the rotating CANDY_COLORS array
5. Borders must use dashed style where possible for a playful, hand-drawn quality
6. CTA buttons must use a gradient background (`135deg, #e91e8c -> #8b5cf6`) -- pink to grape
7. Sale prices must use Sunshine yellow (`#f59e0b`) -- not red, not green
8. Savings indicators must use Mint (`#10b981`)
9. The gradient CTA must persist identically in both light and dark mode
10. Dark mode canvas must be deep purple (`#1a0a2e`), not black -- darkness has personality too
11. WCAG 2.1 AA: 5:1 minimum. Deep plum `#3a1850` on pink-tinted `#fdf2f8` must be verified. Candy colors on white backgrounds need careful contrast checks.
12. Mobile (375px): 20px border-radius persists, candy colors remain vibrant, dashed borders visible

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `bubblegum` |

## Dark Mode Notes

Bubblegum supports opt-in dark mode. Unlike most patinas that go to near-black, Bubblegum's
dark mode uses deep purple (`#1a0a2e`) as its canvas -- maintaining the colorful personality
even in darkness. Cards shift to `#2a1840`. Text becomes lavender white (`#f5e8ff`). The
gradient CTA button is unchanged between modes. The five candy colors remain vibrant on the
purple canvas. Borders shift to solid purple-tinted `#4a3860`.

## Mobile Notes

At 375px, Bubblegum's 20px border-radius persists on all cards -- rounded corners are
fundamental to the identity. The rotating candy color accents continue to cycle. Comic Neue
body text is slightly wider than typical sans-serifs, so line lengths need monitoring. The
gradient CTA button maintains its full-width presence. Dashed borders remain visible at
mobile widths.

## Technical Notes

- Layout slots: `src/layouts/bubblegum/` (5 files)
- Copy: `src/data/patinaCopy.js` -> `bubblegum` section
- DS: `createDS('bubblegum')` in `src/utils/ds.js`
- CSS class: `.bubblegum`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isBubblegum` flag
- CANDY_COLORS array: `['#e91e8c', '#8b5cf6', '#f59e0b', '#10b981', '#3b82f6']`
- Each cart item receives `CANDY_COLORS[index % 5]` for its accent color
