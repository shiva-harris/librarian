# Galleria -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Galleria is the editorial anchor of the Atelier framework -- the patina that proves checkout
can feel like a gallery exhibition. Ultra-minimal, obsessively whitespace-driven, and stripped
of every decorative element that doesn't earn its place. Products ARE the content; everything
else is typography and air.

The design philosophy is subtractive: start with nothing and add only what's essential. No
icons cluttering the margins, no colored accent bars, no shadows, no gradients. Just Inter at
extralight weights, vast negative space, and a monochrome palette where black and white do all
the heavy lifting. The result reads more like a contemporary art catalog than a shopping cart.

## Visual Identity

- **Color Palette**:
  - Light: page `#ffffff`, card `#f9fafb`, text `#000000`, muted `#525252`, dim `#a3a3a3`, accent `#000000`, sale `#047857` (emerald), border `#e5e5e5`, CTA `#000000`/`#ffffff`
  - Dark: page `#111111`, card `#171717`, text `#f5f5f5`, muted `#d4d4d4`, dim `#737373`, accent `#d4d4d4`, sale `#34d399`, border `#262626`, CTA `#ffffff`/`#000000`
- **Typography**: Inter for both headings and body. Extralight (200) to regular (400) weights. Uppercase micro-labels with extreme letter-spacing for SKU and metadata. Ghost-style action links.
- **Dark Mode**: Opt-in via Ctrl+Shift+M toggle (not isDarkFirst). True black canvas (`#111111`), inverted CTA (white button, black text). Emerald sale color lightens to `#34d399`.
- **Mood**: Contemporary art gallery -- hushed, reverent, every product treated as an exhibit

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `GalleriaCartItemRow.jsx` | CartItemRow | Full-width hero images, extralight typography, ghost action links |
| `GalleriaOrderSummary.jsx` | CartOrderSummary | No icons, no backgrounds, micro-labeled lines, tall black CHECKOUT button with extreme letter-spacing |
| `GalleriaDeliveryGroup.jsx` | DeliveryGroup | Stripped to uppercase micro text + single hairline border. No icon, no accent bar, no background |
| `GalleriaProductCarousel.jsx` | ProductCarousel | Editorial product strip with minimal chrome |
| `GalleriaCheckoutHeader.jsx` | Checkout header | Ultra-minimal header: thinner, more spacious, Inter font, hairline border |
| `GalleriaCheckoutSections.jsx` | Checkout sections | Custom checkout section rendering |
| `GalleriaConfirmationHeader.jsx` | Confirmation header | Editorial confirmation page header |
| `GalleriaModalOverrides.jsx` | Modal styling | Galleria-specific modal overrides |
| `GalleriaFurnitureOverrides.jsx` | Furniture checkout | Galleria furniture checkout overrides |

Galleria has 9 layout slots -- more than any other patina -- because it was one of the first
three Atelier patinas and extends beyond the standard 5 to include checkout, confirmation,
modal, and furniture overrides.

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Cart |
| `cart.emptyMessage` | Nothing here yet. |
| `cart.startShopping` | Browse |
| `cart.continueShopping` | Continue Browsing |
| `cart.trendingHeading` | Curated For You |
| `cart.recentlyViewedHeading` | Previously Viewed |
| `checkout.heading` | Checkout |
| `checkout.placeOrder` | Place Order |
| `checkout.shippingHeading` | Delivery Address |
| `checkout.paymentHeading` | Payment |
| `checkout.giftHeading` | Gift Options |
| `checkout.reviewHeading` | Review |
| `signIn.linkText` | Sign in |

Voice: Cool, minimal, editorial. No exclamation marks, no warmth, no personality -- just
precision. Copy is as sparse as the layout. Every word is a considered choice.

## Requirements

1. All typography must use Inter font family at weights 200-400
2. Product images must render at full width as hero elements -- products are the centerpiece
3. No decorative icons in cart item rows or delivery group headers
4. Emerald (`#047857` light / `#34d399` dark) for sale and savings -- never red
5. Order summary must use micro-labeled lines with no background fill
6. Checkout CTA must be a tall black button with extreme uppercase letter-spacing
7. Delivery group headers must be stripped to uppercase micro text with a single hairline border
8. All action links must use ghost styling (no underline, muted color, uppercase micro)
9. Dark mode must invert CTA to white button with black text
10. Must support all 9 brands with brand color flowing through accent elements only
11. WCAG 2.1 AA: 5:1 minimum contrast for body text in both light and dark mode
12. Mobile (375px): maintain editorial spacing proportionally, stack layouts cleanly

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `galleria` |

## Dark Mode Notes

Galleria supports opt-in dark mode via the Ctrl+Shift+M keyboard shortcut. It is NOT an
isDarkFirst patina -- it defaults to light mode. Dark mode uses a true black canvas (`#111111`)
rather than the warm dark palette used by Patina (`#1a1714`). CTA buttons invert fully: white
background, black text. The `.galleria-dark` CSS class in `darkModeCss.js` handles Tailwind
utility overrides for standard checkout components.

## Mobile Notes

At 375px, Galleria maintains its editorial spacing proportionally. Full-width hero images
scale naturally. The vast whitespace that defines the desktop experience compresses but
doesn't collapse -- margins reduce while maintaining the rhythm between elements. Action
links stack vertically. The order summary remains minimal with no background panel.

## Technical Notes

- Layout slots: `src/layouts/galleria/` (9 files -- most of any patina)
- Copy: `src/data/patinaCopy.js` -> `galleria` section
- DS: `createDS('galleria')` in `src/utils/ds.js`
- CSS class: `.galleria` (light), `.galleria-dark` (dark)
- Code split: all 9 components are `React.lazy()` imports in separate Vite chunks
- Predates the `LAB_PATINA_MAP` loop pattern -- uses explicit `DS.isGalleria` checks
- One of the original Atelier patinas
