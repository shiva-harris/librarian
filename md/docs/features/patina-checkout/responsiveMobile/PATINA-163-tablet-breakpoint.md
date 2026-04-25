# PATINA-163: Tablet Breakpoint Adjustments


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-163 |
| **Title** | Tablet breakpoint adjustments |
| **Epic / Theme** | Responsive & Mobile |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Tablet layout at 768px+ with adjusted spacing and selective stacking. Desktop-only
chrome (utility bar, primary nav) hidden on mobile but visible on tablet.

### Source Requirements
- REQ-MOBILE-005: Desktop-only chrome hidden on mobile
- REQ-MOBILE-006: Tablet layout at 768px+

## Acceptance Criteria

- [x] Tablet layout activates at 768px width (768x1024 iPad frame)
- [x] Adjusted spacing for tablet viewport
- [x] Some elements side-by-side that stack on mobile
- [x] Utility bar and primary nav hidden below tablet width
- [x] Category nav adapts for tablet

## Dependencies

- [PATINA-003](../brandArchitecture/PATINA-003-site-chrome-per-brand.md) — Site chrome

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `devicePreview` | string | `desktop` | Simulate mobile or tablet viewport inside a realistic device frame. Page content renders at the device width with forced mobile layout. |

## Copy Keys

| Key | Section |
|-----|--------|
| `chrome.search` | chrome |
| `chrome.account` | chrome |
| `chrome.signedInAs` | chrome |
| `chrome.signOut` | chrome |
| `chrome.cart` | chrome |
| `chrome.favorites` | chrome |
| `chrome.trackOrder` | chrome |
| `chrome.giftCards` | chrome |
| `chrome.recents` | chrome |
| `chrome.stores` | chrome |
| `chrome.recentlyViewed` | chrome |
| `chrome.promoFinancing` | chrome |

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

- `settings.devicePreview === 'tablet'` triggers 768x1024 frame
- `useMobileLayout()` returns `true` for both mobile AND tablet (migrated from `isMobilePreview` prop in v0.9.99.67)
- UtilityBar, PrimaryNav, CategoryNav all consume `useMobileLayout()` and adjust visibility/layout
- Tablet frame has smaller `border-radius` (24px) vs mobile (44px)
