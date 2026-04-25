# Bauhaus -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Bauhaus applies the principles of the Bauhaus school to checkout: form follows function,
primary colors serve as structural signals, and every element occupies a precise geometric
position. Source Sans 3 provides the clean, functional type. Red, blue, and yellow -- the
three Bauhaus primaries -- appear as accent borders, section markers, and functional
highlights. No decoration exists for its own sake.

The design philosophy is Gropius-era functionalism: a red 6px left border doesn't decorate
a cart item -- it signals its category. A blue accent doesn't beautify a heading -- it marks
its hierarchy level. Yellow highlights don't embellish -- they warn. Every color choice is
a function, every spacing decision is a grid relationship, and every element earns its pixel
allocation through utility, not aesthetics.

## Visual Identity

- **Color Palette**:
  - Bauhaus primaries: Red `#e63b2e`, Blue `#1a5cb5`, Yellow `#f5c518`
  - Light: page `#ffffff`, card `#ffffff`, text `#1a1a1a`, muted `#555555`, dim `#888888`, accent Blue, sale Red, border `#dddddd`, CTA Red/white
  - Dark: page `#1a1a1a`, card `#242120`, text `#f5f0eb`, muted `#b8a99a`, dim `#8a827b`, accent `#5a9aff` (brightened blue), sale `#ff6b5a` (brightened red), border `#3a3632`, CTA `#ff6b5a`/white
- **Typography**: Source Sans 3 for both headings and body. Bold uppercase for labels with tight letter-spacing. Clean, functional, Swiss-influenced sans-serif. No serif, no script, no decorative fonts.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Bauhaus primaries brighten for dark backgrounds: Red -> `#ff6b5a`, Blue -> `#5a9aff`, Yellow -> `#ffd24a`. Warm dark canvas from the standard Patina dark palette (`#1a1a1a` / `#242120`).
- **Mood**: Dessau workshop -- precise, geometric, every element has a job to do

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `BauhausCartItemRow.jsx` | CartItemRow | 6px left borders in primary colors, bold uppercase labels, square containers, geometric precision |
| `BauhausOrderSummary.jsx` | CartOrderSummary | Thick left border, structured grid lines, red CTA button, blue accent heading |
| `BauhausDeliveryGroup.jsx` | DeliveryGroup | Geometric delivery group headers with primary color accents |
| `BauhausProductCarousel.jsx` | ProductCarousel | Grid-structured product cards with functional color coding |
| `BauhausDeliveryDetailCard.jsx` | DeliveryDetailCard | Functional delivery detail cards |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Cart |
| `cart.emptyMessage` | Empty cart. Begin selecting. |
| `cart.startShopping` | Shop |
| `cart.continueShopping` | Continue |
| `cart.trendingHeading` | Selected |
| `cart.recentlyViewedHeading` | Recent |
| `checkout.heading` | Checkout |
| `checkout.placeOrder` | Order |
| `checkout.shippingHeading` | Address |
| `checkout.paymentHeading` | Payment |
| `checkout.doorstepLabel` | Doorstep |
| `checkout.addGiftOptions` | Gift |
| `signIn.linkText` | Sign In |

Voice: Functional, geometric, precise. Single-word labels dominate. "Order" not "Place Your
Order." "Address" not "Delivery Address." "Selected" not "Curated For You." Copy is stripped
to its functional essence -- every word is a label, not a sentence.

## Requirements

1. The three Bauhaus primary colors (Red `#e63b2e`, Blue `#1a5cb5`, Yellow `#f5c518`) must be used as functional signals, not decoration
2. Cart items must feature a 6px left border as a structural accent element
3. All headings and labels must use Source Sans 3 in bold uppercase
4. CTA buttons must use Bauhaus Red as the background color -- it signals action
5. Blue must be reserved for informational/navigational accents (links, section markers)
6. Yellow must be reserved for highlights and warnings
7. No rounded corners, no shadows, no gradients -- geometric purity
8. Card containers have no visible background in light mode -- the grid structure defines space
9. Dark mode must brighten all three primaries to maintain their signal strength on dark backgrounds
10. Spacing must follow a strict geometric grid -- consistent gaps, aligned edges
11. WCAG 2.1 AA: 5:1 minimum. Red `#e63b2e` on white passes for large text only (3.9:1) -- use as CTA background with white text, never as body text color
12. Mobile (375px): geometric precision maintained, 6px left borders persist, grid stack cleanly

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `bauhaus` |

## Dark Mode Notes

Bauhaus supports opt-in dark mode. The three primary colors brighten to maintain their
functional signal strength on dark backgrounds: Red becomes `#ff6b5a`, Blue becomes
`#5a9aff`, Yellow becomes `#ffd24a`. The dark canvas uses the warm Patina palette
(`#1a1a1a` page, `#242120` card). Borders shift to `#3a3632`. The primary-color-as-function
principle persists in dark mode -- red still signals action, blue still signals navigation,
yellow still signals attention.

## Mobile Notes

At 375px, Bauhaus's geometric grid translates cleanly to a single-column layout. The 6px
left borders on cart items persist as structural markers. Source Sans 3 at bold uppercase
remains readable. The strict geometric spacing compresses proportionally. CTA buttons
maintain their red background at full width.

## Technical Notes

- Layout slots: `src/layouts/bauhaus/` (5 files)
- Copy: `src/data/patinaCopy.js` -> `bauhaus` section
- DS: `createDS('bauhaus')` in `src/utils/ds.js`
- CSS class: `.bauhaus`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isBauhaus` flag
- Named color constants: `RED = '#e63b2e'`, `BLUE = '#1a5cb5'`, `YELLOW = '#f5c518'`
- Dark mode adaptations: `accentRed = isDark ? '#ff6b5a' : RED`, `accentBlue = isDark ? '#5a9aff' : BLUE`, `accentYellow = isDark ? '#ffd24a' : YELLOW`
