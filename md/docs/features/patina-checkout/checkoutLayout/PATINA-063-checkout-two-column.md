# PATINA-063: Checkout Two-Column Layout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-063 |
| **Title** | Checkout page two-column layout with sticky sidebar |
| **Epic / Theme** | Checkout Layout & Navigation |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Two-column checkout layout: main content (left) with form sections and sticky order
summary sidebar (right). Section ordering: Shipping Address, Shipping Speed, Payment,
Delivery Groups, Gift Options, Promo/Gift Cards.

### Source Requirements
- REQ-CHKOUT-001: Two-column layout
- REQ-CHKOUT-002: Section ordering
- REQ-CHKOUT-007: Flat card sections

## Acceptance Criteria

- [x] Left column: checkout form sections in defined order
- [x] Right column: sticky order summary sidebar
- [x] Flat card sections (no nested cards or deep visual hierarchy)
- [x] Section ordering: Address, Speed, Payment, Delivery, Gift, Promo
- [x] 1440px max width with centered layout
- [x] Proper typography hierarchy across sections
- [x] Today mode: stepped accordion (1=Shipping, 2=Delivery, 3=Payment) — only active section expanded
- [x] Patina: all sections visible simultaneously
- [x] Mobile preview: single-column stacked layout (`isMobilePreview` prop)

## Dark Mode

- Fully supported. `isDark` prop from DS drives background, text, border, and accent colors.
- Dark backgrounds use warm charcoal tones (`#1e1b18`-family), text adapts to `#f5f0eb`.
- Brand accent bars on delivery groups use `#f5f0eb` border in dark mode for contrast.

## Font Scale

- All text uses `rem` units; scales with `brand.fontScale` on `<html>` root (e.g., MG = 1.22).
- Line totals: `text-lg font-bold`; unit prices: `text-sm font-medium` — both scale proportionally.

## Dependencies

- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) — Design System tokens

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `giftOptionsDisplay` | string | `button` | How gift options appear on checkout: Button (inline outlined button) or Card (dedicated gifting card between delivery and payment). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.gift.heading` | modal |
| `modal.gift.isGiftLabel` | modal |
| `modal.gift.wrapLabel` | modal |
| `modal.gift.messageLabel` | modal |
| `modal.giftCard.toLabel` | modal |
| `modal.giftCard.fromLabel` | modal |
| `modal.giftCard.emailLabel` | modal |
| `modal.giftCard.messageLabel` | modal |
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `MODAL-GIFT-ITEMS` | Gift options modal (message + wrap) |
| `FLYOUT-MULTISHIP` | Multi-ship per-item address assignment flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CheckoutPage computes `adaptedBrandColor`, `adaptedCtaColor`, `adaptedLinkColor` via `getDarkBrandColor()` for all child components.
- Section cards use `DS.card.base` which remaps to dark backgrounds (#242120) in `.patina-dark` CSS.
- Progress step circles use `isDark` flag for dark mode colors (white borders on dark backgrounds).
- Alert/info boxes switch: `border-sky-700/60 bg-sky-950/30` (dark) vs `border-sky-200 bg-sky-50/30` (light).

## Mobile Notes

- Sidebar order summary moves below main content on mobile via `order:` CSS properties.
- Main content and sidebar both become `width: 100% !important` on mobile (vs `flex-1` / `300px` on desktop).
- Sidebar sticky positioning removed on mobile: `.checkout-sidebar-sticky { position: static !important }`.
- Section padding reduces from `p-6` to `p-4` on mobile throughout checkout.

## Technical Notes

- Component: `CheckoutPage.jsx` (~3400 lines)
- Two item shapes normalized via `normalizeItem()`: scenario items vs cart-builder items
- Delivery grouping: 4 buckets (parcel, digital, perishable, whiteGlove) with date sub-groups
- Multi-ship mode regroups items by destination address first, then by delivery type
