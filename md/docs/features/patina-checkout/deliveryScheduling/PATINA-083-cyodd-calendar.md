# PATINA-083: CYODD Calendar Picker


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-083 |
| **Title** | CYODD calendar picker (route-filtered, ZIP-dependent) |
| **Epic / Theme** | Delivery Display & Scheduling |
| **Priority** | P1 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Choose Your Own Delivery Date calendar picker for WS perishable food items. Available
dates are filtered by delivery route and depend on the shipping ZIP code. Inline
month-view calendar with route schedule indicator.

### Source Requirements
- REQ-DELIV-003: CYODD calendar: route-filtered dates, ZIP-dependent

## Acceptance Criteria

- [x] Inline calendar component rendered within perishable delivery group
- [x] Available dates filtered by route via `getAvailableDeliveryDates(zip, 56)`
- [x] Route determined by ZIP via `getRouteForZip(zip)` — e.g., Mon/Wed/Fri
- [x] Unavailable dates disabled (grayed out, not clickable)
- [x] Past dates and dates beyond 2-month window disabled
- [x] Selected date highlighted with sky-blue accent (`#0284c7`)
- [x] Today indicator: subtle ring on today's cell
- [x] Route label displayed in header ("Route: Mon, Wed, Fri")
- [x] Selected date confirmation text below calendar
- [x] Month navigation with prev/next arrows (bounded to today..today+2months)
- [x] Per-item calendar: `openCYODDPicker` state tracks which item's calendar is open
- [x] Controlled by `cyoddDisplay` setting ('on'|'off')

## Dark Mode

- Calendar uses sky-blue tones (`sky-50`, `sky-200`, `sky-600`) which are brand-independent.
- Not fully dark-mode adapted (inherits page background but uses white calendar container).

## Font Scale

- Day cells and labels use base font sizes — scale with `brand.fontScale` via `rem`.

## Dependencies

- [PATINA-047](../cartItemTypes/PATINA-047-perishable-food-item.md) — Perishable food item
- [PATINA-002](../brandArchitecture/PATINA-002-brand-feature-flags.md) — Brand feature flags

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `cyoddDisplay` | string | `on` | Choose Your Own Delivery Date: perishable food items show an inline calendar in checkout for scheduling delivery on route-available days. |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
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
| `delivery.bopisLabel` | delivery |
| `delivery.bopisSublabel` | delivery |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-GIFT-CARD` | Gift card detail editor modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- DeliveryDatePicker uses `isDark` flag: dark backgrounds for selected dates, warm borders for focus states.
- Delivery window urgency text uses `isDark` conditional: `text-amber-400` (dark) vs `text-amber-600` (light).
- Calendar modal uses `DS.modal.*` tokens which adapt via `.patina-dark` CSS overrides for backgrounds, borders, text.

## Mobile Notes

- Date picker calendar renders full-width modal on mobile; inline picker or popover on desktop.
- Calendar grid cells reduce from 56px to 44px on mobile to fit within 375px viewport.
- Delivery window text stacks vertically on mobile instead of horizontal on desktop.

## Technical Notes

- Component: `DeliveryDatePicker.jsx`
- Props: `brand`, `zip` (default '94110'), `selectedDate`, `onSelectDate`
- Route data: `src/data/deliveryRoutes.js` — `getRouteForZip()`, `getAvailableDeliveryDates()`
- Calendar grid: 7-column CSS grid, same pattern as `GiftCardModal.jsx`
- State in CheckoutPage: `scheduledDates` (per-item dates), `openCYODDPicker` (active picker)
