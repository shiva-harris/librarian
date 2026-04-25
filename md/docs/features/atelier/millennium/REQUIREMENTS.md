# Millennium -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Millennium is Y2K nostalgia rendered as a checkout experience -- the translucent iMac era,
frosted panels, blue-purple gradients, and the digital optimism of 1999 when the internet
was going to change everything (and then did, just not how anyone expected). System UI fonts
channel the clean sans-serifs of early web design, semi-transparent rgba panels evoke the
frosted plastics of the era, and chrome buttons with gradient shines recall the Aqua
interface that made everyone believe computers could be beautiful.

This patina proves the design system can handle translucency, backdrop filters, and layered
transparency -- technical CSS capabilities that most checkout systems avoid because they're
hard to get right across browsers. Millennium gets them right, creating a visual depth that
feels like looking through colored glass at your cart.

## Visual Identity

- **Color Palette**:
  - Named colors: Y2K Blue `#3366cc`, Y2K Purple `#6633aa`
  - Light: page `#f5f5fa` (blue tint), card `rgba(230, 235, 245, 0.6)` (translucent), text `#1a1a2e`, muted `#555577`, accent Y2K Blue, sale Y2K Blue, border `rgba(100, 120, 180, 0.25)`, CTA Y2K Blue/white
  - Dark: page `#0a0a1a` (deep blue-black), card `rgba(30, 35, 50, 0.8)` (translucent dark), text `#e8ecf0`, muted `#a0aab8`, accent Y2K Blue, price `#e8ecf0`, border `rgba(100, 120, 160, 0.4)`, CTA Y2K Blue/white
  - Silver accent: `#c0c8d4` (light) / `#8899aa` (dark)
- **Typography**: System UI (`system-ui, 'Segoe UI', Tahoma`) for both headings and body. Clean, functional, the default web font of the late 90s elevated to intentional choice. Bold uppercase for labels with tight letter-spacing.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Dark canvas is deep blue-black (`#0a0a1a`) with increased translucent panel opacity. The Y2K Blue and Purple gradients intensify against dark backgrounds. Silver accents shift to `#8899aa`.
- **Mood**: The lobby of a 1999 dot-com startup -- translucent plastic, blue light, digital possibility

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `MillenniumCartItemRow.jsx` | CartItemRow | Translucent frosted panels with `backdrop-filter: blur(4px)`, blue-purple gradient header accents, chrome-style buttons, tech-forward copy |
| `MillenniumOrderSummary.jsx` | CartOrderSummary | Frosted panel with gradient header, digital-style totals, chrome checkout button with gradient shine |
| `MillenniumDeliveryGroup.jsx` | DeliveryGroup | Translucent delivery group headers with Y2K styling |
| `MillenniumProductCarousel.jsx` | ProductCarousel | Frosted product cards with gradient accents |
| `MillenniumDeliveryDetailCard.jsx` | DeliveryDetailCard | Y2K-styled delivery detail cards |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Shopping Cart |
| `cart.emptyMessage` | Cart empty. Start adding items. |
| `cart.startShopping` | Start Shopping |
| `cart.continueShopping` | Continue Shopping |
| `cart.trendingHeading` | Trending |
| `cart.recentlyViewedHeading` | Recently Viewed |
| `cart.removeButton` | Delete |
| `cart.saveButton` | Bookmark |
| `cart.protectionAdd` | Add Digital Protection |
| `cart.protectionAdded` | Digital Protection Active |
| `cart.sendAsGift` | Send as e-gift |
| `checkout.heading` | Secure Checkout |
| `checkout.placeOrder` | Submit Order |
| `checkout.shippingHeading` | Shipping Info |
| `checkout.paymentHeading` | Payment Info |
| `signIn.linkText` | Log In |

Voice: Y2K nostalgia, digital, connected. Not ironic or mocking -- genuinely channeling the
optimism of early web culture. "Digital Protection" not "Protection Plan." "Bookmark" not
"Save for Later." "e-gift" not "gift." "Submit Order" with its web form energy. "Proceed >>"
with its early-web navigation style. The copy treats the internet like it's still new and
exciting.

## Requirements

1. Card containers must use `rgba()` translucent backgrounds with `backdrop-filter: blur(4px)` for frosted glass effect
2. Header sections must feature subtle blue-purple gradient backgrounds (`Y2K_BLUE` to `Y2K_PURPLE` at low opacity)
3. Buttons must use a chrome-style treatment: translucent background, 1px borders, backdrop blur
4. CTA must use solid Y2K Blue (`#3366cc`) -- the only non-translucent element, grounding the design
5. Silver (`#c0c8d4` / `#8899aa`) must be used as a secondary accent for borders and chrome elements
6. All panels must maintain translucency -- no solid opaque containers
7. Borders must use rgba values, never solid hex colors
8. The blue-purple gradient must appear in both light and dark mode, with opacity adjusted per mode
9. Typography must use system-ui to channel the "default web font" aesthetic of 1999
10. Tech-forward copy must be consistent: "Digital Protection," "Bookmark," "e-gift"
11. WCAG 2.1 AA: 5:1 minimum. Translucent backgrounds make contrast verification complex -- test against the actual composited background, not the rgba value alone
12. Mobile (375px): translucent panels persist, backdrop-filter maintained, frosted effect visible

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `millennium` |

## Dark Mode Notes

Millennium supports opt-in dark mode. The dark canvas is deep blue-black (`#0a0a1a`) rather
than warm dark, maintaining the cool digital palette. Translucent panels increase their opacity
from `0.6` to `0.8` in dark mode for better readability. Blue-purple gradient overlays
intensify from `0x18` to `0x33` opacity. Silver accents darken to `#8899aa`. The frosted glass
effect becomes more dramatic against the deep dark canvas. Y2K Blue remains `#3366cc` in both
modes -- it has sufficient contrast on both backgrounds.

## Mobile Notes

At 375px, Millennium's translucent panels and backdrop-filter effects persist. The frosted
glass is a core identity element that can't be dropped at mobile breakpoints. System UI
typography scales naturally. Chrome-style buttons compress but maintain their translucent
treatment. The blue-purple gradient headers scale to full mobile width. Note: `backdrop-filter`
performance on older mobile browsers should be monitored -- it's GPU-intensive.

## Technical Notes

- Layout slots: `src/layouts/millennium/` (5 files)
- Copy: `src/data/patinaCopy.js` -> `millennium` section
- DS: `createDS('millennium')` in `src/utils/ds.js`
- CSS class: `.millennium`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isMillennium` flag
- Named color constants: `Y2K_BLUE = '#3366cc'`, `Y2K_PURPLE = '#6633aa'`
- Chrome button factory: `chromeBtn(active)` returns computed style object for Y2K-era button treatment
- Translucent panels use `panelBg` variable computed from `isDark` flag
- Header gradients use `headerGradient` variable: `linear-gradient(135deg, ${Y2K_BLUE}XX, ${Y2K_PURPLE}XX)` where XX is opacity hex
