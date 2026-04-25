# Slab -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Slab is brutalism applied to checkout. Heavy weights, all caps, 4px-to-8px borders, monochrome
with brand accent punches, monospace body text, and zero decoration. Every element is a concrete
block anchored to the grid. No shadows, no rounded corners, no gradients -- just raw structural
honesty.

The philosophy: if an element exists, it should be visible, load-bearing, and unapologetic about
its presence. Borders are thick because they mark boundaries. Type is heavy because it needs to
be read. Whitespace is deliberate because it separates concerns. There is nothing here that
exists for decoration. Slab answers the question: what does checkout look like when you strip
away every concession to softness?

## Visual Identity

- **Color Palette**:
  - Light: page `#ffffff`, card `#f5f5f5`, text `#000000`, muted `#555555`, dim `#999999`, accent `#333333`, sale `#c44a2a` (burnt orange-red), border `#000000`, CTA `#000000`/`#ffffff`
  - Dark: page `#111111`, card `#1a1a1a`, text `#ffffff`, muted `#999999`, dim `#666666`, accent `#cccccc`, sale `#ff6b6b`, border `#444444`, CTA `#ffffff`/`#000000`
- **Typography**: System UI (`system-ui, -apple-system`) for headings at heavy weights. Courier New monospace for body text. All caps for labels and headings. Bold, blunt, no flourish.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Full inversion -- white text on `#111111`, white CTA on black. Borders lighten to `#444444`.
- **Mood**: Brutalist architecture -- a concrete parking garage that happens to sell furniture

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `SlabCartItemRow.jsx` | CartItemRow | Heavy borders, all-caps labels, monospace body, brand accent left-border |
| `SlabOrderSummary.jsx` | CartOrderSummary | Thick borders, uppercase labels, monospace pricing, solid black CTA |
| `SlabDeliveryGroup.jsx` | DeliveryGroup | 8px left accent border in brand color, uppercase monospace header |
| `SlabProductCarousel.jsx` | ProductCarousel | Grid of concrete product blocks |
| `SlabDeliveryDetailCard.jsx` | DeliveryDetailCard | Brutalist delivery card rendering |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | CART |
| `cart.emptyMessage` | Cart is empty. Add items to proceed. |
| `cart.startShopping` | SHOP NOW |
| `cart.continueShopping` | CONTINUE |
| `cart.trendingHeading` | FEATURED |
| `cart.recentlyViewedHeading` | RECENT |
| `cart.removeButton` | REMOVE |
| `cart.saveButton` | STASH |
| `cart.giftCheckbox` | GIFT |
| `cart.protectionAdd` | PROTECT |
| `cart.protectionAdded` | COVERED |
| `checkout.heading` | CHECKOUT |
| `checkout.placeOrder` | CONFIRM ORDER |
| `checkout.shippingHeading` | SHIPPING |
| `checkout.paymentHeading` | PAYMENT |
| `signIn.linkText` | LOG IN |

Voice: Brutalist industrial. Blunt, no fluff, all caps. Commands, not invitations. Copy is
stripped to the structural minimum -- if a word can be removed without losing meaning, it must
be removed.

## Requirements

1. All headings and labels must render in uppercase -- no exceptions
2. Body text must use Courier New monospace for a raw, industrial feel
3. Borders must be thick (4px minimum on cards, 8px on accent borders) and always solid black in light mode
4. Delivery group headers must use an 8px left border in the active brand color
5. No rounded corners, no shadows, no gradients anywhere in the patina
6. Sale prices must use burnt orange-red (`#c44a2a`) -- never standard red
7. CTA buttons must be solid black fill with white uppercase text, no hover effects beyond color shift
8. Product images sit in flat `#f5f5f5` containers with no border-radius
9. Brand color flows through accent left-borders and highlighted elements only
10. WCAG 2.1 AA: 5:1 minimum contrast -- monochrome palette makes this straightforward
11. Mobile (375px): borders maintain thickness, stack cleanly, monospace text scales down proportionally

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `slab` |

## Dark Mode Notes

Slab supports opt-in dark mode (not isDarkFirst). The dark palette inverts cleanly: white text
on near-black, borders lighten to `#444444` to remain visible. The brutalist aesthetic translates
naturally to dark mode -- thick borders and heavy type work equally well on dark canvas. CTA
inverts to white button with black text. Brand accent colors are adapted via `getDarkBrandColor()`.

## Mobile Notes

At 375px, Slab's thick borders and heavy type remain proportional. The monospace body text
(Courier New) is inherently wider than proportional fonts, so line lengths compress noticeably.
Cards stack vertically. The 8px accent borders on delivery groups persist -- they're structural,
not decorative. No horizontal overflow issues because the grid is inherently single-column.

## Technical Notes

- Layout slots: `src/layouts/slab/` (5 files)
- Copy: `src/data/patinaCopy.js` -> `slab` section
- DS: `createDS('slab')` in `src/utils/ds.js`
- CSS class: `.slab`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isSlab` flag
- Uses `getDarkBrandColor()` for brand accent adaptation in dark mode
