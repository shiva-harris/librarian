# Responsive Mobile Layout

> PATINA-160, 161, 162, 163, 164

## Description

Patina renders a fully responsive layout at 375px (mobile) and 768px (tablet) breakpoints,
using a dual-trigger system: real browser viewport width AND the Device Preview simulator.
The system replaced ~120 `isMobilePreview` prop drills with a React context (`MobileLayoutContext`)
and CSS `@container` queries, so layout adapts whether the user resizes their browser or
activates Device Preview from the Control Panel.

Every page in the checkout flow -- cart, checkout, furniture checkout, confirmation -- degrades
gracefully on narrow viewports with no horizontal overflow, no truncated text, and no broken
layouts.

## Requirements

### Context System (PATINA-160)

1. `MobileLayoutContext` provides `{ isMobileLayout, isTabletLayout }` via React context.
2. `useMobileLayout()` hook replaces all former `isMobilePreview` prop drilling.
3. `isMobileLayout` is true when Device Preview is set to Mobile or Tablet, OR when the
   real browser viewport is < 768px.
4. `isTabletLayout` is true only when Device Preview is explicitly set to Tablet.
5. Components that need JS-level awareness (e.g., returning `null` for hidden nav, computing
   flyout widths) consume the hook. Pure layout changes use CSS only.

### CSS Container Queries (PATINA-161)

6. The device frame wrapper sets `container-type: inline-size` so `@container` queries fire
   based on the frame width, not the browser viewport.
7. `@container (max-width: 767px)` rules in `index.css` handle layout overrides that would
   normally use `@media` breakpoints.
8. This approach means the same CSS rules work for both real narrow viewports and the
   Device Preview simulator without duplication.

### Mobile Layout Behavior (PATINA-162)

9. **UtilityBar** returns `null` on mobile -- too many links for narrow widths.
10. **PrimaryNav** returns `null` on mobile -- collapses into the Masthead hamburger menu.
11. **CategoryNav** returns `null` on mobile -- categories move into the Masthead hamburger drawer.
12. **Masthead** switches to mobile layout: hamburger + search icon (left), logo (center),
    account + cart (right).
13. Hamburger menu opens a full-screen overlay with: close button + logo, utility icon row
    (Favorites, Recently Viewed, Track Order, Stores), and vertical category list with chevrons.
14. Hamburger menu auto-closes when the viewport crosses the `md` (768px) breakpoint.
15. Hamburger menu closes on Escape key.

### Page-Level Responsive Behavior (PATINA-163)

16. **Cart page**: items stack vertically, order summary moves below cart items.
17. **Checkout page**: single-column layout, payment/shipping sections stack.
18. **Furniture checkout**: delivery detail cards stack, protection plan cards reflow.
19. **Confirmation page**: order summary sidebar moves below main content.
20. **SiteFooter**: grid collapses from 5-column to 2-column on mobile.
21. Product carousels show fewer visible cards and use horizontal scroll.
22. No horizontal overflow on any page at 375px width.

### Image and Typography Scaling (PATINA-164)

23. Product images use responsive sizing -- smaller thumbnails on narrow viewports.
24. All font sizes use rem-based Tailwind classes (never fixed pixel sizes) so they
    scale with brand `fontScale` settings.
25. Elements that sit side-by-side on desktop stack vertically when horizontal space
    is insufficient (the "Stack on Small Viewports" rule).

## Setting Keys

| Key | Default | Values | Purpose |
|-----|---------|--------|---------|
| `devicePreview` | `'desktop'` | `'desktop'` / `'mobile'` / `'tablet'` | Simulated device frame (also triggers mobile layout) |

## Copy Keys

No patina-specific copy keys. Mobile layout is structural, not copy-dependent.

## Screen IDs

No dedicated screen IDs -- mobile layout is a viewport mode, not a distinct screen.

## Dark Mode Notes

- Mobile layout works identically in dark mode. All dark mode CSS overrides apply regardless
  of viewport width.
- The hamburger menu overlay inherits the active patina's dark palette when `DS.isDark` is true.

## Mobile Notes

This IS the mobile feature. Key constraints:
- 375px minimum width (iPhone SE / small Android).
- 812px viewport height for mobile device frame.
- 768px x 1024px for tablet device frame.
- Touch targets should be at least 44x44px for accessibility.

## Technical Notes

- **Source files**: `src/contexts/MobileLayoutContext.jsx`, `src/styles/index.css`
- **Consumer pattern**: Components use `const { isMobileLayout } = useMobileLayout()` then
  conditionally return `null`, switch class names, or adjust grid columns.
- **CSS class system**: `.mobile-layout` class applied to the device frame wrapper enables
  `@container` query rules without requiring JS in every component.
- **No media query duplication**: Real breakpoints (`hidden md:block`) AND container queries
  both work -- container queries handle Device Preview, media queries handle real viewports.
- The `isMobileLayout` context value is memoized in `App.jsx` via `useMemo` to prevent
  unnecessary re-renders across the component tree.
