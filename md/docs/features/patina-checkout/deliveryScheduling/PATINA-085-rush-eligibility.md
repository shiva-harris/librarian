# PATINA-085: Rush Eligibility Engine


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-085 |
| **Title** | Rush eligibility engine (all-or-nothing with item blockers) |
| **Epic / Theme** | Delivery Display & Scheduling |
| **Priority** | P1 |
| **Status** | Done (v0.9.99+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Rush shipping is all-or-nothing: any single ineligible item blocks rush for the entire
order. Ineligible delivery group types: whiteGlove, doorstep, perishable, digital,
freeSwatch, bopis, shipToStore, backorder. Returns structured blockers list with
per-item reasons.

### Source Requirements
- REQ-DELIV-006: All-or-nothing rush eligibility
- REQ-DELIV-007: Ineligible item types
- REQ-DELIV-008: Rush auto-resets on cart change
- REQ-DELIV-009: Next-day cutoff 4:00 PM Pacific

## Acceptance Criteria

- [x] Rush option hidden when any item is ineligible (section not rendered)
- [x] Ineligible types: `RUSH_INELIGIBLE_TYPES` set in `eligibility.js`
  - whiteGlove, doorstep, perishable, digital, freeSwatch, bopis, shipToStore, backorder
- [x] Only Ship to Home parcel items are rush-eligible
- [x] Rush auto-resets to standard via `useEffect` when eligibility changes
- [x] Donations skipped (not shippable, don't block rush)
- [x] Returns `{ eligible: boolean, blockers: Array<{ name, reason }> }` for UI messaging

## Dark Mode

- No direct dark mode impact (eligibility is logic-only, no UI).

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `rushShippingToggle` | boolean | `true` | Show rush/next-day shipping option. When off, shipping speed section is hidden entirely. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `giftGiver.occasion.wedding` | giftGiver |
| `giftGiver.occasion.baby` | giftGiver |
| `giftGiver.occasion.housewarming` | giftGiver |
| `giftGiver.occasion.birthday` | giftGiver |
| `giftGiver.occasion.retirement` | giftGiver |
| `giftGiver.occasion.graduation` | giftGiver |
| `giftGiver.occasion.anniversary` | giftGiver |
| `giftGiver.progress.wedding` | giftGiver |
| `giftGiver.progress.baby` | giftGiver |
| `giftGiver.progress.housewarming` | giftGiver |
| `giftGiver.progress.birthday` | giftGiver |
| `giftGiver.progress.retirement` | giftGiver |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |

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

- `getNextDayEligibility()` in `src/utils/eligibility.js`
- `RUSH_INELIGIBLE_TYPES` Set: whiteGlove, doorstep, perishable, digital, freeSwatch, bopis, shipToStore, backorder
- Each blocker has a human-readable reason string (e.g., "White Glove items require scheduled delivery")
- Personalized items: mentioned in rate table docs as +2 days, but not modeled as rush blockers
