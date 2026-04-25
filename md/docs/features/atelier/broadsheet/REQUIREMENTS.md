# Broadsheet -- Atelier Patina

> Created: 2026-03-29 | v1.0.7.9

## Overview

Broadsheet renders checkout as a newspaper front page. Cinzel headings command attention
with the authority of a broadsheet masthead, Georgia body text provides the comfortable
readability of a well-set article, double-rule borders frame content like column separators,
and a warm newsprint palette (`#faf6f0` / `#f5f0e8`) replaces stark white with the familiar
warmth of paper. Products are presented as classified advertisements, prices as ledger
entries, and the order summary as an accounting column.

This patina asks whether the authority and trust of print journalism can transfer to
e-commerce. Newspapers have spent centuries perfecting visual hierarchy, information density,
and reader trust. Broadsheet borrows those tools -- typographic scale, ruled sections,
formal third-person voice -- and applies them to the fundamentally different task of helping
someone buy a sofa online.

## Visual Identity

- **Color Palette**:
  - Light: page `#faf6f0` (warm newsprint), card `#f5f0e8` (aged paper), text `#1a1a1a` (ink), muted `#555555`, dim `#888888`, accent `#333333`, price `#1a1a1a`, sale `#8b4513` (saddlebrown -- classified ad highlight), border `#c8c0b4` (aged rule), CTA `#1a1a1a`/`#f5f0e8`
  - Dark: page `#1a1814`, card `#1e1c1a`, text `#e2ddd6`, muted `#a89f94`, dim `#706860`, accent `#d4ccc4`, price `#e2ddd6`, sale `#c4956a` (warm amber), border `#4a443d`, CTA `#e2ddd6`/`#1e1c1a`
- **Typography**: Cinzel for headings -- a display serif with Roman capital proportions that reads like a newspaper masthead. Georgia for body text -- the web's most trusted serif, designed for screen readability. Section-symbol decorations and italic asides add editorial texture.
- **Dark Mode**: Opt-in via toggle (not isDarkFirst). Dark mode shifts newsprint warmth to a warm dark palette: canvas `#1a1814`, text `#e2ddd6` (aged parchment). Borders darken to `#4a443d`. Sale color warms to `#c4956a`. The newspaper metaphor persists -- evening edition.
- **Mood**: The front page of a broadsheet newspaper -- authoritative, formal, trustworthy

## Layout Slot Components

| File | Overrides | Notes |
|------|-----------|-------|
| `BroadsheetCartItemRow.jsx` | CartItemRow | 120x150px portrait images (newspaper photo proportions), Cinzel product names, Georgia details, double-rule borders, section-symbol ornaments, formal copy |
| `BroadsheetOrderSummary.jsx` | CartOrderSummary | Ledger-style totals with double-rule borders, Cinzel heading, Georgia line items, authoritative full-width CTA |
| `BroadsheetDeliveryGroup.jsx` | DeliveryGroup | Double-rule bordered delivery section headers |
| `BroadsheetProductCarousel.jsx` | ProductCarousel | Products as classified advertisements with Cinzel headings, Georgia descriptions, section-symbol decorations |
| `BroadsheetDeliveryDetailCard.jsx` | DeliveryDetailCard | Newspaper-style delivery detail cards |

## Copy Keys

| Key | Value |
|-----|-------|
| `cart.heading` | Shopping Cart |
| `cart.emptyMessage` | Your cart contains no items at this time. |
| `cart.startShopping` | Browse Collection |
| `cart.continueShopping` | Return to Shopping |
| `cart.trendingHeading` | Editor's Selections |
| `cart.recentlyViewedHeading` | Previously Browsed |
| `cart.removeButton` | Remove from catalogue |
| `cart.saveButton` | Set Aside |
| `cart.protectionAdd` | Enrol in Protection |
| `cart.protectionAdded` | Protection Enrolled |
| `cart.protectionDetails` | Coverage Details |
| `cart.sendAsGift` | This item is intended as a gift |
| `checkout.heading` | Checkout |
| `checkout.placeOrder` | Confirm Purchase |
| `checkout.shippingHeading` | Delivery Address |
| `checkout.paymentHeading` | Payment Details |
| `checkout.estimatedDelivery` | Estimated Delivery Date |
| `checkout.orderProtected` | Your order is duly protected. |
| `signIn.linkText` | Establish your identity |

Voice: Newspaper editorial, formal, authoritative. Third person where possible. "Your cart
contains no items at this time" not "Your cart is empty." "Remove from catalogue" not
"Remove." "Establish your identity" not "Sign in." "Duly protected" not just "protected."
The voice has the measured authority of a newspaper editor who considers every word before
committing it to print.

## Requirements

1. Headings must use Cinzel -- a display serif with Roman capital proportions evoking newspaper mastheads
2. Body text must use Georgia -- the web's definitive screen serif
3. Borders must use double-rule style where structurally appropriate (4px double borders for sections)
4. The newsprint palette must tint page and card backgrounds warm (`#faf6f0` / `#f5f0e8`) -- never pure white
5. Product images must render at 120x150px (portrait, newspaper photo proportions) with a 1px border
6. Sale prices must use saddlebrown (`#8b4513` light / `#c4956a` dark) -- the color of highlighted classifieds
7. CTA must use ink color (`#1a1a1a`) background with newsprint text -- inverting the page
8. Section-symbol ornaments and italic asides must appear as editorial texture where appropriate
9. The order summary must read as a financial ledger with clearly ruled lines
10. Brand color flows through accent elements and highlighted backgrounds only, adapted via `getDarkBrandColor()`
11. WCAG 2.1 AA: 5:1 minimum. Ink `#1a1a1a` on newsprint `#f5f0e8` passes comfortably. Georgia at body sizes provides excellent readability.
12. Mobile (375px): portrait product images scale down, Cinzel headings may need size reduction, double borders persist

## Setting Keys

| Key | Value |
|-----|-------|
| `stylingMode` | `broadsheet` |

## Dark Mode Notes

Broadsheet supports opt-in dark mode. The dark palette reads as the evening edition: warm
dark canvas `#1a1814`, aged parchment text `#e2ddd6`. Borders darken to `#4a443d` while
maintaining their double-rule structure. Sale color warms from saddlebrown to amber
(`#c4956a`). Brand accent colors are adapted via `getDarkBrandColor()`. The CTA inverts to
parchment text on dark background. The newspaper metaphor survives the transition naturally
-- print has always had evening editions.

## Mobile Notes

At 375px, Broadsheet's 120x150px portrait product images scale to fit but maintain their
portrait proportions. Cinzel headings at their standard sizes may need to be smaller at
mobile widths -- Cinzel's wide letterforms can cause line-wrapping at narrow viewports.
Double-rule borders persist as they're structural, not decorative. Georgia body text remains
highly readable at mobile sizes. The editorial texture (section symbols, italic asides)
continues at mobile.

## Technical Notes

- Layout slots: `src/layouts/broadsheet/` (5 files)
- Copy: `src/data/patinaCopy.js` -> `broadsheet` section
- DS: `createDS('broadsheet')` in `src/utils/ds.js`
- CSS class: `.broadsheet`
- Uses `LAB_PATINA_MAP` delegation pattern via `DS.isBroadsheet` flag
- Uses `getDarkBrandColor()` for brand accent adaptation in dark mode
- Ink/inkMuted/newsprint/ruleColor/saleColor variables computed from `isDark` flag
- Product images use fixed 120x150 dimensions (portrait orientation) unlike most patinas that use aspect-ratio
