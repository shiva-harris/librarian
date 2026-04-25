# Device Preview

## Description

Device Preview is a Control Panel feature that renders the entire Patina checkout inside a
simulated device frame -- either an iPhone (375 x 812) or an iPad (768 x 1024). The device
frame is a visual container with rounded corners and a device label that constrains the page
content to the target viewport dimensions while the browser window remains at desktop size.

This is distinct from the responsive mobile layout system: Device Preview wraps the content
in a fixed-dimension frame, while responsive layout adapts the actual rendering. Both systems
share the same `MobileLayoutContext` for component behavior, so a component that hides itself
on mobile will also hide itself in Device Preview.

## Requirements

### Device Frame Rendering

1. When `devicePreview` is set to `'mobile'`, page content renders inside a device frame
   sized 375 x 812 pixels.
2. When `devicePreview` is set to `'tablet'`, page content renders inside a device frame
   sized 768 x 1024 pixels.
3. When `devicePreview` is set to `'desktop'`, no device frame is shown -- content renders
   normally at full browser width.
4. The device frame has rounded corners: 44px for mobile, 24px for tablet.
5. A device label appears above the frame: "iPhone -- 375 x 812" or "iPad -- 768 x 1024".
6. The device frame container is scrollable vertically (overflow-y-auto) to accommodate
   pages longer than the frame height.
7. The device frame container clips horizontal overflow (overflow-x-hidden) to prevent
   layout issues.

### Mobile Layout Context Integration

8. Setting `devicePreview` to `'mobile'` or `'tablet'` sets `isMobileLayout` to `true`
   in the `MobileLayoutContext`.
9. Setting `devicePreview` to `'tablet'` additionally sets `isTabletLayout` to `true`.
10. All components that consume `useMobileLayout()` respond to Device Preview changes
    without requiring a real viewport resize.

### CSS Class Application

11. The device frame wrapper applies the `mobile-layout` CSS class when in mobile mode,
    enabling `@container` query rules in `index.css`.
12. The device frame wrapper applies the `tablet-layout` CSS class when in tablet mode.
13. The device frame wrapper sets `container-type: inline-size` so CSS container queries
    fire based on the frame width, not the browser viewport.

### fontScale Interaction

14. When a brand with `fontScale` is active (e.g., Mark and Graham at 1.22x), the font
    scale applies inside the device frame. This tests whether enlarged text causes overflow
    or layout breaks on narrow viewports.

### Dark Mode Interaction

15. Device Preview works identically in dark mode. The device frame itself does not change
    appearance, but all content inside it renders with the active dark palette.

### Page Navigation Inside the Frame

16. All page navigation (cart > checkout > confirmation) happens inside the device frame.
17. The Control Panel remains at full desktop size outside the frame.
18. Modals and flyouts render inside the device frame, constrained to the frame dimensions.

## Setting Keys

| Key | Default | Values | Purpose |
|-----|---------|--------|---------|
| `devicePreview` | `'desktop'` | `'desktop'` / `'mobile'` / `'tablet'` | Simulated device frame |

## Copy Keys

No patina-specific copy keys. Device Preview is a developer tool, not a user-facing feature.

## Screen IDs

No dedicated screen IDs. Device Preview is a viewport mode, not a navigable screen.

## Dark Mode Notes

- Content inside the device frame inherits all dark mode styling.
- The device frame chrome (border, label) does not change in dark mode.

## Mobile Notes

- Device Preview IS the mobile simulation feature. It works alongside real responsive
  breakpoints -- both systems feed into the same `MobileLayoutContext`.
- When Device Preview is active, real browser viewport size is irrelevant for layout
  decisions -- the frame width controls everything.

## Technical Notes

- **Source files**: `src/components/controls/ControlPanel.jsx` (Device Preview section),
  `src/contexts/MobileLayoutContext.jsx`, `src/App.jsx` (frame rendering logic)
- **Frame rendering**: App.jsx conditionally wraps page content in a device frame `div`
  when `devicePreview !== 'desktop'`. Frame dimensions, border-radius, and CSS classes are
  computed from the `devicePreview` setting value.
- **MobileLayoutContext value** is memoized via `useMemo` in App.jsx:
  ```js
  { isMobileLayout: devicePreview !== 'desktop' || isNarrowViewport,
    isTabletLayout: devicePreview === 'tablet' }
  ```
- **URL deep linking**: `?device=mobile` or `?device=tablet` in the URL activates Device
  Preview on page load.
