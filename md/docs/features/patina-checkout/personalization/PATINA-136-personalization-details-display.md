# PATINA-136: Personalization Details Display


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-136 |
| **Title** | Personalization details display (cart + checkout) |
| **Epic / Theme** | Personalization & Monogramming |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Display personalization details (text, design, color) on both cart and checkout pages
with "Edit Design" link to reopen the modal.

### Source Requirements
- REQ-PERS-007: Details visible on cart and checkout with "Edit Design" link

## Status: Implemented

## Acceptance Criteria

- [x] Personalization text, design name, and color shown in cart item row
- [x] "Edit Design" link reopens PersonalizationModal
- [x] $17 surcharge displayed alongside personalization details
- [x] Personalization details visible on checkout delivery group items

## Dependencies

- [PATINA-133](../personalization/PATINA-133-personalization-modal.md) — PersonalizationModal
- [PATINA-038](../cartDisplay/PATINA-038-cart-item-row.md) — Cart item row

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |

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
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `MODAL-PERSONALIZATION` | Personalization / monogramming editor modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- PersonalizationModal uses `isDark` flag for input backgrounds (#1e1b18) and preview box (#2e2a27).
- Monogram text preview renders in contrasting color: `isDark ? '#f5f0eb' : '#1f2937'` for visibility.
- Font selector dropdown uses `isDark` conditional styling for option list backgrounds and hover states.
- Color palette swatches maintain consistent appearance in both modes (colors are absolute, not theme-dependent).

## Mobile Notes

- PersonalizationModal renders full-screen on mobile with `slideInUp`; centered overlay on desktop.
- Monogram preview scales larger on mobile to show design detail in limited viewport.
- Input fields stack vertically on mobile; horizontal layout on desktop.
- Font selector becomes single-column dropdown on mobile vs multi-column on desktop.

