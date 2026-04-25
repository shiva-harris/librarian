# Device Preview -- UAT Test Plan

## Prerequisites

- Patina running at `localhost:5173`
- Browser window at desktop width (> 1200px recommended)
- At least one cart preset loaded

---

## 1. Mobile Device Frame

1. Open the Control Panel. Locate the Device Preview section.
2. Select "Mobile (375 x 812)".
3. Verify a device frame appears on the page with rounded corners (44px radius).
4. Verify the label above the frame reads "iPhone -- 375 x 812".
5. Verify the page content renders inside the frame at 375px width.
6. Verify the content is vertically scrollable within the frame.
7. Verify no horizontal overflow inside the frame.

## 2. Tablet Device Frame

8. Select "Tablet (768 x 1024)" in Device Preview.
9. Verify the device frame appears with tablet dimensions.
10. Verify the label reads "iPad -- 768 x 1024".
11. Verify rounded corners are smaller (24px radius).
12. Verify content renders at 768px width inside the frame.

## 3. Desktop (No Frame)

13. Select "Desktop" in Device Preview.
14. Verify no device frame is shown.
15. Verify content renders at full browser width.

## 4. Navigation Within the Frame

16. Set Device Preview to "Mobile".
17. Load a cart preset. Verify the cart page renders inside the device frame.
18. Proceed to checkout. Verify the checkout page renders inside the same frame.
19. Navigate to `window.__PATINA.goToConfirmation()`. Verify the confirmation page
    renders inside the frame.
20. Verify the Control Panel remains at full desktop size outside the frame throughout.

## 5. Mobile Layout Behavior Inside Frame

21. In mobile Device Preview, verify UtilityBar is hidden.
22. Verify PrimaryNav is hidden.
23. Verify CategoryNav is hidden.
24. Verify the Masthead shows hamburger menu + compact layout.
25. Open the hamburger menu. Verify it renders inside the device frame bounds.
26. Verify the footer grid collapses to 2 columns.

## 6. Modal Rendering Inside Frame

27. In mobile Device Preview, open the Address Book modal.
28. Verify the modal renders inside the device frame, not over the full browser window.
29. Verify the modal is usable at 375px width (no overflow, readable text).
30. Close the modal. Open the Payment Method modal. Same verification.

## 7. Flyout Rendering Inside Frame

31. Load an NLA scenario. Set Device Preview to "Mobile".
32. Trigger the flyout. Verify the flyout renders inside the device frame.
33. Verify flyout content is scrollable within the frame.
34. Resolve an item. Verify the resolution works correctly within the frame.

## 8. Dark Mode + Device Preview

35. Set Device Preview to "Mobile". Enable dark mode (Ctrl+Shift+M).
36. Verify all dark mode colors apply inside the device frame.
37. Verify the device frame chrome (border, label) does not change.
38. Verify text is readable, no invisible elements.

## 9. Brand Switching Inside Frame

39. Set Device Preview to "Mobile".
40. Switch between PB, WS, and WE. For each brand:
    - Verify the logo updates in the Masthead.
    - Verify hamburger menu categories update.
    - Verify no layout breakage from brand-specific styling.

## 10. fontScale Stress Test

41. Switch to Mark and Graham (fontScale = 1.22x).
42. Set Device Preview to "Mobile".
43. Verify all text renders without overflow, clipping, or broken layouts despite the
    larger base font size on the 375px frame.
44. Check button labels, form inputs, and prices specifically for overflow.

## 11. Patina / Atelier Inside Frame

45. Set Device Preview to "Mobile". Set styling mode to "Galleria".
46. Verify Galleria layout slots render correctly inside the device frame.
47. Switch to "Neon" (isDarkFirst). Verify dark mode + Neon styling renders cleanly.
48. Switch to "Patina" (production). Verify production mode looks correct at 375px.

## 12. URL Deep Linking

49. Navigate to `localhost:5173/patina/?device=mobile`.
50. Verify Device Preview activates in mobile mode on page load.
51. Navigate to `localhost:5173/patina/?device=tablet`.
52. Verify Device Preview activates in tablet mode on page load.

## 13. Frame Scrolling

53. In mobile Device Preview, load a cart with many items (e.g., Worst Case scenario).
54. Verify the device frame scrolls vertically to show all content.
55. Verify scrolling is smooth and the frame border stays fixed while content scrolls.
56. Verify the browser window itself does not scroll (only the frame content scrolls).

## 14. Context Hook Verification

57. Set Device Preview to "Mobile".
58. Open browser DevTools console. Run:
    ```js
    // Components using useMobileLayout() should see isMobileLayout: true
    ```
59. Verify that components like UtilityBar, PrimaryNav, CategoryNav respond correctly
    (they should be hidden/null).
60. Switch to "Desktop". Verify those components reappear.
