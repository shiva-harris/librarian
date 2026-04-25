# URL Deep Linking -- UAT Test Plan

## Prerequisites

- Patina running at `localhost:5173`
- Browser address bar accessible for manual URL entry
- DevTools console available for state verification

---

## 1. Brand Parameter

1. Navigate to `localhost:5173/patina/?brand=west-elm`.
2. Verify the app loads with West Elm branding (logo, colors, categories).
3. Navigate to `localhost:5173/patina/?brand=williams-sonoma`.
4. Verify WS branding loads.
5. Navigate to `localhost:5173/patina/?brand=invalid-brand`.
6. Verify the app loads with the default brand (Pottery Barn) -- invalid value is ignored.

## 2. Mode Parameter

7. Navigate to `localhost:5173/patina/?mode=polished`.
8. Verify the app loads in Patina production mode.
9. Navigate to `localhost:5173/patina/?mode=galleria`.
10. Verify the Galleria Atelier patina is active.
11. Navigate to `localhost:5173/patina/?mode=neon`.
12. Verify Neon patina is active with dark mode automatically enabled.

## 3. Page Parameter

13. Navigate to `localhost:5173/patina/?page=checkout`.
14. Verify the app loads directly on the checkout page.
15. Navigate to `localhost:5173/patina/?page=confirmation`.
16. Verify the app loads on the confirmation page.
17. Navigate to `localhost:5173/patina/?page=masterCardList`.
18. Verify the Master Card List page loads.

## 4. Scenario Parameter

19. Navigate to `localhost:5173/patina/?scenario=nla`.
20. Verify the NLA scenario loads with the appropriate cart items.
21. Navigate to `localhost:5173/patina/?scenario=worst`.
22. Verify the Worst Case scenario loads.

## 5. Demo Mode Parameter

23. Navigate to `localhost:5173/patina/?demo=1`.
24. Verify the Control Panel switches to demo mode (simplified interface).
25. Navigate to `localhost:5173/patina/?demo=0`.
26. Verify the Control Panel shows the full dev interface.

## 6. Device Preview Parameter

27. Navigate to `localhost:5173/patina/?device=mobile`.
28. Verify the mobile device frame appears (375 x 812).
29. Navigate to `localhost:5173/patina/?device=tablet`.
30. Verify the tablet device frame appears (768 x 1024).
31. Navigate to `localhost:5173/patina/?device=desktop`.
32. Verify no device frame is shown.

## 7. Combined Parameters

33. Navigate to `localhost:5173/patina/?brand=west-elm&mode=polished&device=mobile&s.darkMode=1`.
34. Verify: West Elm branding, Patina mode, mobile device frame, dark mode active.
35. Navigate to `localhost:5173/patina/?brand=williams-sonoma&mode=galleria&page=checkout&demo=1`.
36. Verify: WS branding, Galleria mode, checkout page, demo mode active.

## 8. Generic Settings Parameters (s.*)

37. Navigate to `localhost:5173/patina/?s.holidayMode=1`.
38. Verify Holiday Mode is active (urgency banners, delivery cutoffs).
39. Navigate to `localhost:5173/patina/?s.saleMode=1&s.donationWidget=1`.
40. Verify both Sale Mode and Donation Widget are active.
41. Navigate to `localhost:5173/patina/?s.unknownSetting=true`.
42. Verify the app loads normally -- unknown settings are silently ignored.

## 9. Boolean Coercion

43. Navigate to `localhost:5173/patina/?s.holidayMode=true`.
44. Verify Holiday Mode activates (string `'true'` coerces to boolean `true`).
45. Navigate to `localhost:5173/patina/?s.holidayMode=0`.
46. Verify Holiday Mode is off.

## 10. screenId Parameter (Precedence)

47. Navigate to `localhost:5173/patina/?screenId=MODAL-ONBOARDING`.
48. Verify the onboarding modal opens directly.
49. Navigate to `localhost:5173/patina/?screenId=MODAL-ONBOARDING&page=checkout`.
50. Verify screenId takes precedence -- the onboarding modal appears regardless of the
    `page` parameter.

## 11. Panel Hiding

51. Navigate to `localhost:5173/patina/?panel=0`.
52. Verify the Control Panel FAB and sidebar are completely hidden.
53. Verify the rest of the app functions normally.
54. Navigate to `localhost:5173/patina/` (no panel param).
55. Verify the Control Panel is visible.

## 12. Brand Color Parameter

56. Navigate to `localhost:5173/patina/?brandColor=FF5733`.
57. Verify the brand's UI color changes to `#FF5733`.
58. Navigate to `localhost:5173/patina/?brandColor=%23FF5733` (URL-encoded `#`).
59. Verify the same result.

## 13. Share URL Generation

60. Set up a specific state: West Elm, Patina mode, Holiday Mode on, mobile device preview.
61. Run `window.__PATINA.getShareUrl()` in the console (or use the Share Cart modal).
62. Verify the returned URL contains: `brand=west-elm`, `mode=polished`, `device=mobile`,
    `s.holidayMode=1`.
63. Verify default values are NOT included in the URL (e.g., no `page=cart` since cart is
    the default).
64. Copy the URL and open it in a new tab. Verify the exact same state loads.

## 14. Cart URL Encoding and Decoding

65. Load a cart preset with items. Note the SKUs.
66. Generate a share URL that includes the `cart` parameter.
67. Open the URL in a new tab. Verify the cart items are reconstructed from the URL.
68. Verify item quantities match.
69. Verify item attributes (personalization, gift, protection plan) are restored from flags.

## 15. Cart URL with Unknown SKUs

70. Manually construct a URL with a fake SKU: `?brand=pottery-barn&cart=FAKE-SKU:1`.
71. Verify the app loads without errors -- the unknown SKU is silently skipped.
72. Verify any valid SKUs in the same `cart` param are loaded correctly.

## 16. URL Persistence

73. Load a URL with params (e.g., `?brand=west-elm&mode=polished`).
74. Verify the query string remains in the address bar after load.
75. Change the brand via the Control Panel to PB.
76. Note that the URL does NOT auto-update (URL reflects initial state, not live state).
77. Use the Share URL feature to get the current state URL. Verify it reflects the new brand.

## 17. Default State URL Cleanliness

78. Load the app with all default settings (clear localStorage, no URL params).
79. Run `buildShareUrl(...)` or use Share URL.
80. Verify the URL is clean: just the base path with no query string (or minimal params).

## 18. signedIn Parameter

81. Navigate to `localhost:5173/patina/?signedIn=1`.
82. Verify the app loads in a signed-in state (account area shows a name, not "Sign In").
83. Verify sign-in state does NOT persist to the URL when building a share link
    (intentional -- auth starts fresh each load).

## 19. User Type Parameter

84. Navigate to `localhost:5173/patina/?signedIn=1&user=b2b`.
85. Verify a B2B account loads with trade pricing and B2B checkout features.
86. Navigate to `localhost:5173/patina/?signedIn=1&user=associate`.
87. Verify an associate account loads with employee discount applied.

## 20. Preset Parameter

88. Navigate to `localhost:5173/patina/?preset=livingRoom`.
89. Verify the Living Room cart preset loads with appropriate furniture items.
90. Navigate to `localhost:5173/patina/?preset=invalidPreset`.
91. Verify the app loads with an empty cart -- invalid preset is ignored.
