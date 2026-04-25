# PATINA-025: Reduced Motion / Animation Accessibility


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-025 |
| **Title** | Reduced motion / animation accessibility |
| **Epic / Theme** | Design System |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Respect the `prefers-reduced-motion` OS setting by disabling all animations site-wide
when enabled. This includes flyout transitions, toast animations, carousel slides,
cart item transitions, and loading shimmer effects.

### Source Requirements
- REQ-DS-008: Reduced motion support
- REQ-A11Y-009: `prefers-reduced-motion` kills all animations site-wide

## Acceptance Criteria

- [x] `prefers-reduced-motion: reduce` media query detected
- [x] All CSS transitions and animations disabled when active
- [x] Flyout slide-in becomes instant appear
- [x] Toast notifications appear without fade/slide
- [x] Carousel transitions are instant
- [x] Functionality is preserved -- only animation timing changes

## Dependencies

- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) -- DS token architecture

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `loading.message` | loading |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- `prefers-reduced-motion: reduce` works identically in light and dark mode — motion preferences are independent of color scheme.
- Animated transitions that use color (fade-ins, background shifts) respect both the reduced-motion preference and the dark palette simultaneously.
- No dark-mode-specific animation adjustments needed — all transitions use opacity/transform, not color.

## Mobile Notes

- `@media (prefers-reduced-motion: reduce)` applies globally regardless of viewport — animations disabled on both 375px mobile and 1440px desktop.
- Touch-triggered animations (tap-to-expand, swipe) also respect the reduced-motion preference.
- No mobile-specific motion overrides — the media query is viewport-independent.

## Technical Notes

- Implemented via CSS media query in `src/styles/index.css` (line 562):
  ```css
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      animation-iteration-count: 1 !important;
      transition-duration: 0.01ms !important;
      scroll-behavior: auto !important;
    }
  }
  ```
- Uses `0.01ms` instead of `0s` to ensure animation-end events still fire (some components rely on `animationend` / `transitionend` callbacks)
- No JavaScript-based reduced-motion checks are needed -- the CSS-only approach covers all animation paths
