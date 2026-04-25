# Dark Mode -- UAT Test Plan

## Prerequisites

- Patina running at `localhost:5173`
- At least one cart preset loaded
- Browser DevTools available for inspecting computed styles

---

## 1. Toggle Activation

1. Set styling mode to "Patina" (production mode).
2. Press Ctrl+Shift+M. Verify the entire page transitions to a dark palette.
3. Press Ctrl+Shift+M again. Verify the page returns to light mode.
4. Set styling mode to "Today". Press Ctrl+Shift+M. Verify nothing happens -- Today
   does not support dark mode.

## 2. isDarkFirst Automatic Activation

5. Set styling mode to "Neon" (an isDarkFirst patina).
6. Verify dark mode activates automatically without pressing Ctrl+Shift+M.
7. Switch to "Patina". Verify the page returns to light mode (dark mode resets).
8. Switch to "Shadows". Verify dark mode activates automatically.
9. Switch to "Galleria". Verify the page is in light mode (Galleria is opt-in, not isDarkFirst).

## 3. Patina Dark Palette Verification

10. Enable dark mode in Patina mode (Ctrl+Shift+M).
11. Inspect the page canvas background. Verify it is `#1a1714`.
12. Inspect a card surface (e.g., cart item row). Verify background is approximately `#242120`.
13. Inspect primary text color. Verify it is `#f5f0eb`.
14. Inspect a border between elements. Verify it uses a dark tone (`#3a3533` range).

## 4. Galleria Dark Palette Verification

15. Set styling mode to "Galleria". Enable dark mode (Ctrl+Shift+M).
16. Inspect the page canvas. Verify it is `#0a0a0a` (cool near-black, not warm).
17. Inspect card surfaces. Verify they are `#141414`.
18. Inspect primary text. Verify it is `#f0f0f0`.

## 5. Brand Color Adaptation

19. In Patina dark mode, switch to Pottery Barn (near-black primary `#111827`).
20. Verify CTA buttons do NOT use the brand's near-black color on the dark background.
    They should use `getDarkBrandColor()` adapted tones.
21. Switch to West Elm (`#212121`). Verify the same adaptation -- buttons should not be
    invisible on dark surfaces.
22. Switch to Williams Sonoma (`#E81818` red). Verify the red is preserved or slightly
    adjusted but remains visible.

## 6. Text Hierarchy and Contrast

23. In Patina dark mode, verify the following text classes render with adequate contrast:
    - `text-gray-900` / `text-gray-800` / `text-black` map to `#f5f0eb` (light).
    - `text-gray-700` maps to `#ddd7d1`.
    - `text-gray-600` maps to `#cec7c0`.
    - `text-gray-500` maps to `#b8b0a8`.
24. Verify no text is invisible (same color as background).
25. Open DevTools. Inspect at least 3 text/background pairings. Compute contrast ratios.
    Verify all body text meets 4.5:1 minimum.

## 7. Input Fields

26. Navigate to the checkout page in dark mode.
27. Verify all input fields have dark backgrounds (approximately `#1e1b18`).
28. Verify input borders are visible (`#3a3533`).
29. Verify input text is light-colored (`#f5f0eb`).
30. Verify placeholder text is a muted tone (`#7a726b`).

## 8. Sale and Promotional Colors

31. Enable Sale Mode in the Control Panel.
32. In dark mode, verify sale prices use bright red tones (`#f87171` or `#fca5a5`),
    not the standard `text-red-600` which fails contrast on dark backgrounds.
33. Verify strikethrough (original) prices use a muted tone (`#7a726b`).

## 9. Link Colors

34. In dark mode, verify links use light sky blue (`#93c5fd`), not the standard
    `text-blue-600` which is too dark on dark backgrounds.

## 10. Modals in Dark Mode

35. In dark mode, open the Address Book modal. Verify it has a dark background, light text,
    and adapted borders -- not a white card on a dark page.
36. Open the Payment Method modal. Same verification.
37. Open the Gift Options modal. Same verification.
38. Open the Legal (Terms & Conditions) modal. Same verification.

## 11. Site Chrome in Dark Mode

39. Verify the UtilityBar background is `#1a1714` in dark mode.
40. Verify Masthead icons are light-colored (not dark gray).
41. Verify the brand logo SVG is inverted for dark background visibility.
42. Verify PrimaryNav and CategoryNav borders use dark tones.
43. Scroll to the footer. Verify all footer text is readable against the dark background.

## 12. Logo Inversion

44. In dark mode, inspect a brand logo (Masthead). Verify the CSS filter
    `invert(1) brightness(0.9) sepia(0.1)` is applied to logo images.
45. Switch between 3 brands. Verify each logo is properly inverted and visible.

## 13. Radio Buttons and Checkboxes

46. In dark mode, navigate to a form with radio buttons (e.g., shipping speed selection).
47. Verify radio buttons have `accent-color: #b8a99a` and don't show jarring white backgrounds.
48. Verify checkboxes (e.g., gift checkboxes on cart items) follow the same pattern.

## 14. Hover States

49. In dark mode, hover over elements that use `hover:bg-gray-50` or `hover:bg-gray-100`.
50. Verify hover backgrounds are dark tones (`#2e2a27` / `#3a3533`), not light gray flashes.

## 15. isDarkFirst Patina -- Nice City Gradient

51. Set styling mode to "Nice City" (isDarkFirst + gradient-based).
52. Verify the background gradient is visible -- not covered by a solid color.
53. Verify text is light and readable against the gradient background.
54. Verify cards/modals use translucent dark backgrounds, not opaque white.

## 16. Three-Brand Dark Mode Stress Test

55. Enable Patina dark mode. Test with PB, WE, and WS (the three brands with the darkest
    primary colors). For each:
    - Verify CTA buttons are visible and have adequate text contrast.
    - Verify all body text is readable.
    - Verify links, sale prices, and promotional elements use adapted colors.

## 17. Dark Mode + Mobile

56. Enable dark mode. Set Device Preview to "Mobile".
57. Verify the mobile layout renders correctly with all dark mode colors applied.
58. Open the hamburger menu. Verify it uses the dark palette.
59. Verify no color regressions on the narrow viewport.

## 18. Transition Smoothness

60. Toggle dark mode on and off (Ctrl+Shift+M). Verify the transition is smooth
    (`transition-colors duration-300`) -- no jarring flash between states.
61. Verify no FOUC (flash of unstyled content) during the transition.
