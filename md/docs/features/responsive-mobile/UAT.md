# Responsive Mobile Layout -- UAT Test Plan

> PATINA-160, 161, 162, 163, 164

## Prerequisites

- Patina running at `localhost:5173`
- At least one cart preset loaded (e.g., "Living Room" or "Primary Bedroom")
- Browser DevTools available for viewport resizing

---

## 1. Context Hook Activation via Device Preview

1. Open Control Panel > Device Preview section.
2. Select "Mobile (375 x 812)".
3. Verify the page content renders inside a phone-shaped device frame.
4. Verify UtilityBar, PrimaryNav, and CategoryNav are all hidden.
5. Verify Masthead shows hamburger menu icon, centered logo, and compact cart icon.
6. Select "Tablet (768 x 1024)".
7. Verify the page renders inside a tablet-shaped device frame.
8. Select "Desktop" to return to normal rendering.
9. Verify all navigation bars reappear.

## 2. Real Viewport Responsive Behavior

10. Set Device Preview to "Desktop".
11. Resize the browser window to < 768px width.
12. Verify UtilityBar, PrimaryNav, and CategoryNav hide via CSS media queries.
13. Verify Masthead switches to mobile layout (hamburger + compact icons).
14. Resize the browser window back to > 768px.
15. Verify all navigation bars reappear without page reload.

## 3. Hamburger Menu

16. Set Device Preview to "Mobile".
17. Tap the hamburger icon in the Masthead.
18. Verify full-screen overlay opens with: X close button, brand logo, utility icon row,
    and vertical category list with chevron indicators.
19. Verify categories match the current brand (switch to West Elm, verify WE categories).
20. Tap the X button. Verify the overlay closes.
21. Re-open the hamburger menu. Press Escape. Verify it closes.
22. Re-open the hamburger menu. Switch Device Preview to "Desktop". Verify the menu
    auto-closes when the viewport crosses the md breakpoint.

## 4. Cart Page -- Mobile Layout

23. Load a cart preset (Quick Start > "Living Room").
24. Set Device Preview to "Mobile".
25. Verify cart items stack vertically in a single column.
26. Verify the Order Summary section appears below the cart items (not in a sidebar).
27. Scroll the full page. Verify no horizontal overflow at any point.
28. Verify product images display at an appropriate size (not clipped or overflowing).

## 5. Checkout Page -- Mobile Layout

29. Proceed to checkout from the cart page.
30. Verify the checkout page renders in a single-column layout.
31. Verify shipping, payment, and order summary sections stack vertically.
32. Verify all form inputs are full-width and usable at 375px.
33. Verify no text is truncated or overflowing.

## 6. Confirmation Page -- Mobile Layout

34. Navigate to the confirmation page (`window.__PATINA.goToConfirmation()`).
35. Verify the confirmation page renders cleanly in mobile layout.
36. Verify the order summary does not render as a sidebar.
37. Verify all text is readable and no elements overflow.

## 7. Footer -- Mobile Layout

38. Scroll to the SiteFooter in mobile layout.
39. Verify the footer grid collapses to 2 columns (from 5 on desktop).
40. Verify all footer links are visible and tappable.
41. Verify the email signup section is accessible.

## 8. Container Query Validation

42. Set Device Preview to "Mobile".
43. Open browser DevTools and inspect the device frame wrapper.
44. Verify `container-type: inline-size` is set on the wrapper element.
45. Verify `@container (max-width: 767px)` rules in the Styles panel are active.

## 9. Brand Switching in Mobile

46. In mobile layout, switch between 3 brands (PB, WS, WE) via the Control Panel.
47. For each brand, verify: logo updates in the Masthead, hamburger menu shows
    brand-specific categories, footer reflects the brand.
48. Verify no layout breakage when switching brands in mobile mode.

## 10. Dark Mode + Mobile

49. Set Device Preview to "Mobile".
50. Enable dark mode (Ctrl+Shift+M or set styling mode to an isDarkFirst patina like Neon).
51. Verify the mobile layout renders correctly with dark backgrounds.
52. Verify the hamburger menu overlay uses the dark palette.
53. Verify all text is readable against dark backgrounds in mobile.

## 11. Product Carousels -- Mobile

54. Navigate to an empty cart or the cart page with recommendation carousels visible.
55. In mobile layout, verify carousels show fewer cards and support horizontal scrolling.
56. Verify the price scanline alignment is maintained within visible cards.

## 12. fontScale Interaction

57. Switch to Mark and Graham (fontScale = 1.22x).
58. Set Device Preview to "Mobile".
59. Verify no text overflow, button clipping, or layout breaks caused by the larger
    base font size on the narrow viewport.
