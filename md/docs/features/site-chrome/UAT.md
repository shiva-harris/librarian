# Site Chrome -- UAT Test Plan

> PATINA-003

## Prerequisites

- Patina running at `localhost:5173`
- Access to Control Panel for brand switching and Device Preview

---

## 1. UtilityBar -- Brand Awareness

1. Load the app in Pottery Barn. Verify the UtilityBar shows a dark bar at the top with
   sister brand links (WS, WE, PBK, PBT, MG, RJ, GR).
2. Switch to Williams Sonoma. Verify the UtilityBar background color changes to WS's
   `uiColor` (red-tinted).
3. Switch to West Elm. Verify the background updates to WE's color.
4. Verify the right side shows promo financing text and "My Store & Events" on wide viewports.
5. Resize the browser below `lg` breakpoint. Verify the right-side promo text hides.

## 2. UtilityBar -- Mobile Behavior

6. Set Device Preview to "Mobile".
7. Verify the UtilityBar is completely hidden (returns null).
8. Set Device Preview to "Desktop". Verify it reappears.

## 3. Masthead -- Desktop Layout

9. On desktop, verify three zones: search bar (left), brand logo (center), utility icons (right).
10. Verify the brand logo SVG matches the active brand (switch PB > WS > WE, verify each logo).
11. Load a cart preset. Verify the cart icon shows a count badge with the correct number.
12. Verify the search bar has placeholder text and a search icon.

## 4. Masthead -- Account Interaction

13. When not signed in, click the account icon. Verify the sign-in modal opens.
14. Sign in via the sign-in flow. Verify the account icon area shows the user's name.
15. Click the signed-in account area. Verify a dropdown appears with the user name and
    "Sign Out" option.
16. Click "Sign Out". Verify the user returns to the not-signed-in state.
17. Click outside the dropdown. Verify it closes.

## 5. Masthead -- Mobile Layout

18. Set Device Preview to "Mobile".
19. Verify the Masthead switches to: hamburger icon + search (left), logo (center),
    account + cart (right).
20. Verify the search bar is hidden (replaced by a search icon).

## 6. Hamburger Menu

21. In mobile layout, tap the hamburger icon.
22. Verify a full-screen overlay opens with: X close button, brand logo at top, utility icon
    row (Favorites, Recently Viewed, Track Order, Stores), and vertical category list.
23. Verify categories have right-pointing chevron indicators.
24. Switch to West Elm via Control Panel. Re-open hamburger. Verify WE-specific categories appear.
25. Press Escape. Verify the menu closes.
26. Re-open the menu. Tap the X button. Verify it closes.
27. Re-open the menu. Switch Device Preview to "Desktop". Verify the menu auto-closes.

## 7. PrimaryNav

28. On desktop, verify a row of lifestyle links appears below the Masthead.
29. Verify links use light font weight (300) and are horizontally centered.
30. Verify no bottom border on PrimaryNav -- the visual boundary comes from CategoryNav's border.
31. Set Device Preview to "Mobile". Verify PrimaryNav is completely hidden.

## 8. CategoryNav -- Brand Switching

32. On desktop with Pottery Barn active, verify PB-specific categories appear (Furniture,
    Bedding, Bath, etc.).
33. Switch to Williams Sonoma. Verify WS categories appear (Cookware, Cutlery, Electrics, etc.).
34. Switch to West Elm. Verify WE categories appear.
35. Verify the "Sale" category (if present) renders in red text.
36. For brands with many categories, verify horizontal scroll works without visible scrollbar.

## 9. CategoryNav -- Mobile

37. Set Device Preview to "Mobile". Verify CategoryNav is hidden.
38. Open the hamburger menu. Verify categories appear in the vertical list inside the overlay.

## 10. SiteFooter -- Columns and Content

39. Scroll to the bottom of any page. Verify a 5-column footer grid appears.
40. Verify columns include: Customer Service, Credit Card, Design Services, About Us, and
    an Email Signup section.
41. Verify the Email Signup section has an input field and a CTA button styled with the
    brand's color.
42. Verify social icons are present: Instagram, Facebook, YouTube, Pinterest, TikTok.
43. Verify the legal bar at the bottom has Terms and Privacy links.
44. Click Terms. Verify the legal modal opens. Close it.
45. Click Privacy. Verify the legal modal opens with privacy content. Close it.

## 11. SiteFooter -- Mobile

46. Set Device Preview to "Mobile".
47. Scroll to the footer. Verify the grid collapses to 2 columns.
48. Verify all links remain visible and tappable.

## 12. SiteFooter -- Brand Switching

49. Switch between PB, WS, and WE. For each brand, verify the footer CTA button color
    matches the brand's primary/UI color.
50. Verify footer column content updates appropriately for each brand (e.g., brand name
    in the credit card section).

## 13. Dark Mode -- All Chrome Components

51. Enable dark mode (Ctrl+Shift+M in Patina mode, or select an isDarkFirst patina like Neon).
52. Verify UtilityBar background changes to `#1a1714`.
53. Verify Masthead icons use light tones (`#d4ccc4` range), not dark gray.
54. Verify the brand logo SVG is inverted for visibility on dark backgrounds.
55. Verify PrimaryNav and CategoryNav border colors adapt to dark tones (`#3a3533`).
56. Verify SiteFooter CTA button uses `getDarkBrandColor()` -- not the brand's near-black
    primary color on a dark background.
57. Verify all text in the footer is readable against dark backgrounds.

## 14. Skip Link -- Accessibility

58. Load any page. Press Tab once from the address bar.
59. Verify a "Skip to main content" link appears (visually hidden until focused).
60. Press Enter on the skip link. Verify focus moves to the `#main-content` region,
    bypassing all navigation chrome.

## 15. Print Behavior

61. Open the confirmation page. Trigger a print preview (Ctrl+P / Cmd+P).
62. Verify all navigation chrome (UtilityBar, Masthead, PrimaryNav, CategoryNav, SiteFooter)
    is hidden in the print preview.
63. Verify the confirmation header with brand font and order number is visible.

## 16. Carousel Suppression

64. Navigate to the empty cart page (clear the cart).
65. Verify the empty cart page renders its own carousels (Recently Viewed, Recommendations)
    in a custom order with the category grid between them -- SiteChrome's default carousels
    should be suppressed.
66. Load a cart preset. Navigate to the cart page. Verify SiteChrome renders "You May Also
    Like" and "Recently Viewed" carousels below the cart content.

## 17. Patina Copy Integration

67. Set the styling mode to an Atelier patina (e.g., Galleria).
68. Verify the "Recently Viewed" carousel heading updates to the patina-specific copy
    from `getPatinaCopy(DS, 'cart.recentlyViewedHeading')`.
69. Switch to a production mode (Today). Verify the heading reverts to "Recently Viewed".
