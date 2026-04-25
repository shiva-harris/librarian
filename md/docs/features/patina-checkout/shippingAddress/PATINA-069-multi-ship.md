# PATINA-069: Multi-Ship Per-Item Address Assignment


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-069 |
| **Title** | Multi-ship per-item address assignment |
| **Epic / Theme** | Shipping Address |
| **Priority** | P2 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Allow customers to assign different delivery addresses to individual items in their
order (holiday gifting use case). When 2+ unique addresses are assigned, checkout
page regroups items by destination address first, then by delivery type within each
address group.

### Source Requirements
- REQ-ADDR-006: Multi-ship: assign different delivery addresses per item

## Acceptance Criteria

- [x] "Ship to Multiple Addresses" link on checkout (surfaced in `holidayMode`)
- [x] Right-sliding flyout panel (`MultiShipPanel.jsx`)
- [x] Per-item address selector (dropdown of first 10 addresses)
- [x] NLA items filtered out (cannot be shipped)
- [x] Delivery groups reorganized by destination address when 2+ unique addresses
- [x] Shipping summary section when multiple address groups exist
- [x] Each address group has its own delivery sub-groups (parcel, WG, etc.)
- [x] Brand-colored header bar on panel
- [x] Mobile responsive: full-width on mobile, `desktopWidth` vw on desktop

## Dark Mode

- Panel itself uses white background (hardcoded). Header bar uses `brandColor`.
- No full dark mode adaptation on the panel interior.

## Dependencies

- [PATINA-068](../shippingAddress/PATINA-068-address-book-modal.md) — Address book modal
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `desktopWidth` | number | `28` | Width of all flyout panels as % of viewport on desktop. |
| `carouselExpand` | boolean | `false` | Auto-widen flyout to 50vw on alternative item screens. |
| `modalDisplay` | string | `flyout` | Popup shows modals centered on screen. Flyout slides panels in from the side. |
| `showScreenIds` | boolean | `false` | Show screen ID debug badges on every screen for cross-referencing. |
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `holidayMode` | boolean | `false` | Holiday urgency messaging with delivery cutoff deadlines and a hard last-date (e.g. Christmas). |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |
| `splitScreen` | boolean | `false` | Side-by-side A/B comparison: Current Design on the left, your active styling mode on the right. Same cart, same brand — different experience. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.addressBook.heading` | modal |
| `modal.addressBook.search` | modal |
| `delivery.whiteGloveLabel` | delivery |
| `delivery.whiteGloveSublabel` | delivery |
| `delivery.shipToHomeLabel` | delivery |
| `delivery.shipToHomeSublabel` | delivery |
| `delivery.doorstepLabel` | delivery |
| `delivery.doorstepSublabel` | delivery |
| `delivery.perishableLabel` | delivery |
| `delivery.perishableSublabel` | delivery |
| `delivery.digitalLabel` | delivery |
| `delivery.digitalSublabel` | delivery |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-MULTISHIP` | Multi-ship per-item address assignment flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- FloatingInput component uses `isDark` param to style borders and backgrounds: `isDark ? '#1e1b18' : 'white'`.
- Input fields get dark styling via CSS: `background-color: #1e1b18`, `border-color: #3a3533`, `color: #f5f0eb`.
- Placeholder text maps to warm muted tone: `.patina-dark input::placeholder { color: #7a726b }`.
- Error states use `isDark` conditional: amber borders (#d97706) in dark mode vs red (#dc2626) in light mode.

## Mobile Notes

- Address form stacks all fields vertically on mobile; desktop uses multi-column grid layout.
- City / State / ZIP row (normally `flex-[3]` / `flex-[3]` / `flex-[2]` side-by-side on desktop) stacks to full-width on mobile.
- Input field padding reduces from `p-4` (desktop) to `p-3` (mobile) for space efficiency.
- Address book modal renders full-screen on mobile with sheet-up animation; centered overlay on desktop.

## Technical Notes

- Component: `MultiShipPanel.jsx`
- State: `itemAddressMap` in App.jsx — `{ itemKey: addressId }` per-item overrides
- Grouping: `groupCartItemsByAddress()` in CheckoutPage.jsx
- Panel width: 100vw mobile, 28vw desktop (configurable via `desktopWidth` prop)
- Screen ID: `FLYOUT-MULTISHIP`
