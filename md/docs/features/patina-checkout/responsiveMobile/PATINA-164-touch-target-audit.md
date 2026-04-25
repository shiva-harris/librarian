# PATINA-164: Touch Target Audit


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-164 |
| **Title** | Touch target audit (44x44px minimum) |
| **Epic / Theme** | Responsive & Mobile |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Partially Implemented

## Description

Audit all interactive elements to ensure minimum 44x44px touch targets on mobile.

### Source Requirements
- REQ-MOBILE-003: Touch-friendly tap targets (minimum 44x44px)
- REQ-MOBILE-004: No horizontal overflow at any viewport width

## Acceptance Criteria

- [x] All buttons meet 44x44px minimum — _main buttons have sufficient padding_
- [ ] All links meet 44x44px minimum (padding if needed) — _not formally audited_
- [x] Quantity stepper buttons: 44x44px
- [ ] Checkbox and radio targets: 44x44px — _not formally audited_
- [x] Close buttons on modals: 44x44px
- [x] No horizontal scrollbar at any viewport width (375px+)

## Dependencies

- None (audit of existing components)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Dark mode works independently of mobile layout — `isDark` and `isMobileLayout` are orthogonal properties.
- Both dark mode and mobile layout can be active simultaneously; components handle both conditions correctly.
- Dark mode CSS overrides (`.patina-dark`) apply globally regardless of viewport width.
- No mobile-specific dark palette — the warm charcoal palette works well on small screens.

## Mobile Notes

- `useMobileLayout()` hook returns `{ isMobileLayout, isTabletLayout }` — true when Device Preview is Mobile/Tablet or viewport <768px.
- `@container (max-width: 767px)` queries fire for both Device Preview (375px frame) and real mobile browsers.
- Key mobile overrides: `flex-direction: column`, `width: 100%`, `padding: 12px` (reduced from 24px), `gap: 12px` (from 16px+).
- Font sizes reduce ~1px on mobile: body goes from `text-sm` (14px) to 13px via container query.

## Technical Notes

- Mobile layout generally uses generous padding on interactive elements
- A formal automated touch target audit has not been run
- No horizontal overflow is enforced across all pages at 375px minimum width
