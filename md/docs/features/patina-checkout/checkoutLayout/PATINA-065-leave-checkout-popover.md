# PATINA-065: Leave Checkout Confirmation Popover


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-065 |
| **Title** | Leave checkout confirmation popover |
| **Epic / Theme** | Checkout Layout & Navigation |
| **Priority** | P1 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

When a user navigates away from checkout (back to cart, clicking brand logo), show a
confirmation popover with two buttons: Stay in Checkout / Go to Home Page (or Back to Cart).

### Source Requirements
- REQ-CHKOUT-004: "Leave checkout?" confirmation popover

## Acceptance Criteria

- [x] Popover appears when clicking brand logo ("Leave checkout?") or cart icon ("Back to cart?")
- [x] Two-button layout: "Stay in Checkout" (outline) + "Go to Home Page" / "Back to Cart" (filled dark)
- [x] Does not trigger on "Place Order" or forward navigation
- [x] Popover is dismissible (click backdrop to dismiss)
- [x] Popovers are mutually exclusive — opening one closes the other
- [x] CSS triangle arrow pointing up to anchor element
- [x] Arrow alignment: `center` for brand logo, `right` for cart icon
- [ ] Browser `beforeunload` event for tab close/reload — **not implemented** (not in scope)

## Dark Mode

- Not adapted: popover uses hardcoded white `#fff` background and dark text. Acceptable
  since the popover is an overlay element and always appears on its own backdrop.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `checkout.heading` | checkout |
| `checkout.placeOrder` | checkout |
| `checkout.shippingHeading` | checkout |
| `checkout.paymentHeading` | checkout |
| `checkout.giftHeading` | checkout |
| `checkout.smsHeading` | checkout |
| `checkout.reviewHeading` | checkout |
| `checkout.legalPrefix` | checkout |
| `checkout.orderProtected` | checkout |
| `checkout.errorServerTitle` | checkout |
| `checkout.errorServerMessage` | checkout |
| `checkout.errorDeclineTitle` | checkout |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |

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

## Dependencies

No direct dependencies identified.

## Technical Notes

- Component: `ConfirmationPopover.jsx` — reusable, props-driven
- Props: `show`, `onClose`, `message`, `stayLabel`, `leaveLabel`, `onLeave`, `position`
- Italic message text (14px), uppercase 11px bold button labels with letter-spacing
- MinWidth: 370px, z-index: 200 (backdrop at 199)
