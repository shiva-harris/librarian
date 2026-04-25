# PATINA-071: Shipping Restriction Enforcement


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-071 |
| **Title** | PO Box / AK/HI shipping restriction enforcement |
| **Epic / Theme** | Shipping Address |
| **Priority** | P0 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Enforce shipping restrictions: PO Box detection, White Glove/Doorstep blocked for
Alaska/Hawaii, $25 long-distance surcharge for AK/HI.

### Source Requirements
- REQ-ADDR-008: PO Box restriction
- REQ-ADDR-009: AK/HI restrictions and surcharge
- REQ-ADDR-010: APO/FPO as domestic

## Acceptance Criteria

- [x] PO Box detection via `getShipRestrictions()` in `eligibility.js`
- [x] AK/HI addresses: White Glove and Doorstep items flagged as undeliverable
- [x] AK/HI $25 flat surcharge applied and displayed in order summary
- [x] Error messaging explains which items cannot be delivered and why
- [x] Restrictions validated via `shipRestriction` computed in CheckoutPage
- [x] Alert banner displayed on checkout when restrictions are active

## Dark Mode

- Alert banners (shipping restriction, address verification) are dark-mode adapted.
- Banner backgrounds use warm charcoal tones with adapted border colors.

## Font Scale

- Banner text uses `rem` — scales with `brand.fontScale`.

## Dependencies

- [PATINA-067](../shippingAddress/PATINA-067-inline-address-form.md) — Address form
- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |
| `addressVerification` | boolean | `true` | Simulate AVS (Address Verification System) on address submit. Shows close-match or not-found modals for addresses with casing, ZIP, or suffix issues. |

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

See docs/reference/SCREEN-IDS.md for navigation.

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

- `getShipRestrictions()` in `src/utils/eligibility.js` — returns restriction details
- `isLongDistance` computed from `selectedAddress?.state === 'AK' || 'HI'`
- `longDistanceSurcharge = 25` added to order total
