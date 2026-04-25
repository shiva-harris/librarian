# Onboarding and Cinematic Intro -- UAT Test Plan

## Prerequisites

- Patina running at `localhost:5173`
- Browser DevTools available (for clearing localStorage)
- Familiarity with the 4 NLA/XBO scenario types

---

## Cinematic Intro

### 1. First-Visit Trigger

1. Clear localStorage key `'patina-intro-seen'` in DevTools.
2. Reload the page.
3. Verify the cinematic intro overlay appears -- full-screen dark background with large
   typography.
4. Verify slides auto-advance without user interaction.
5. Let the intro play through all slides. Verify it reaches the final slide with a
   "Get Started" button.
6. Click "Get Started". Verify the intro closes and the app is usable.
7. Reload the page. Verify the intro does NOT appear again (localStorage gate).

### 2. Skip Behavior

8. Clear localStorage. Reload.
9. On the first slide, click the "Skip" button. Verify the intro closes immediately.
10. Clear localStorage. Reload.
11. On any slide, press Escape. Verify the intro closes.

### 3. Navigation Controls

12. Clear localStorage. Reload.
13. Press the right arrow key. Verify the next slide appears.
14. Press the left arrow key. Verify the previous slide appears.
15. Verify the progress indicator updates (e.g., "2 / 9", "3 / 9").
16. Verify the progress bar width increases with each slide.

### 4. Replay via Dev API

17. After the intro has been dismissed, run `window.__PATINA.replayIntro()` in the console.
18. Verify the intro replays from the first slide.
19. Verify localStorage key `'patina-intro-seen'` is cleared.

### 5. Slide Content Verification

20. Clear localStorage. Reload. Watch the intro.
21. Verify Slide 1: "pa . ti . na" title with definition and WSI subtitle.
22. Verify Slide 2: "Nine brands. One checkout." with a 3x3 brand abbreviation grid.
    Verify all 9 brand abbreviations are present (WS, WE, MG, PB, PBK, PBT, RJ, GR, DM).
23. Verify the scenario flood slide shows a long list of checkout scenarios that overflows
    the visible area -- this is intentional.
24. Verify the final slide has a "Get Started" CTA button.

### 6. Font and Animation Quality

25. Verify serif fonts (Playfair Display, Cormorant Garamond) render correctly.
26. Verify text elements fade in with staggered timing (not all at once).
27. Verify transitions between slides are smooth.

---

## Onboarding Modal

### 7. Default (Pre-Scenario) Walkthrough

28. Load the app without selecting a scenario.
29. If the onboarding modal appears, verify it shows 3 steps: Welcome, Choose a Scenario, Ready.
30. Click through all steps using the "Next" button.
31. Verify the progress bar fills progressively.
32. On the last step, click "Got it -- Let's Go!". Verify the modal closes.

### 8. NLA Scenario Walkthrough

33. Load the NLA scenario via `window.__PATINA.loadScenario('nla')`.
34. Verify the onboarding modal opens with 4 steps.
35. Verify Step 1 mentions "1 item" that's no longer available.
36. Verify Step 2 explains the flyout alternatives flow.
37. Verify Step 3 mentions other scenarios (Backorder, Partial, Worst Case).
38. Verify the final step is "You're All Set to Explore".

### 9. Worst Case Scenario with Dynamic Counts

39. Load the Worst Case scenario via `window.__PATINA.loadScenario('worst')`.
40. Verify the onboarding modal opens with 5 steps.
41. Verify Step 1 shows the total count of problem items from the cart data.
42. Verify Steps 2-4 show accurate NLA, Partial, and Backorder counts.
43. Verify the `sub` text shows a breakdown (e.g., "4 NLA . 2 partial . 3 backordered").

### 10. Step Dot Navigation

44. Open any scenario's onboarding modal.
45. Click on step dot 3 (the third dot). Verify the modal jumps to step 3.
46. Click on step dot 1. Verify it jumps back to step 1.
47. Verify the active dot is visually larger (scaled 1.3x) and uses the brand/CTA color.

### 11. Skip and Back Buttons

48. On the first step, verify a "Skip" button is visible (not "Back").
49. Click "Skip". Verify the modal closes.
50. Re-open the modal. Navigate to step 2. Verify "Back" button replaces "Skip".
51. Click "Back". Verify it returns to step 1.

### 12. Visual Styles

52. Set `onboardingStyle` to `'classic'` in the Control Panel.
53. Open the onboarding modal. Verify it renders as a clean white card with the brand's
    accent color on the progress bar and CTA button.
54. Set `onboardingStyle` to `'sticky'`.
55. Open the onboarding modal. Verify it renders as a yellow post-it note with slight tilt,
    amber border, and amber-toned text.
56. Verify the progress bar in sticky mode uses amber (`#f59e0b`).

### 13. Dark Mode Adaptation

57. Enable dark mode (Ctrl+Shift+M in Patina mode).
58. Open the onboarding modal.
59. Verify the CTA button uses adapted dark brand colors (not invisible near-black).
60. Verify text is readable against the modal background.

---

## Coach Marks

### 14. Coach Mark Activation

61. Set `onboardingPlus` to `true` in the Control Panel.
62. Load the NLA scenario and trigger the flyout.
63. Verify a coach mark overlay appears over the flyout, explaining the current step.
64. Verify it has a blue accent bar at the top, a title, body text, and an action instruction.

### 15. Coach Mark Dismissal

65. Click the "Got it" button on a coach mark. Verify it dismisses.
66. Navigate to the next flyout step. Verify a new coach mark appears (if applicable).
67. Dismiss that coach mark. Navigate back. Verify the previously dismissed coach mark
    does NOT reappear.

### 16. Coach Mark Context Accuracy

68. Load Worst Case scenario. Trigger the flyout.
69. On the NLA group summary screen, verify the `grouped_nla_summary` hint appears.
70. Navigate to an individual NLA item (before showing alternatives). Verify `nla_no_alts` appears.
71. Click "See Alternatives". Verify `nla_with_alts` appears.
72. Navigate to a partial item. Verify `partial_no_alts` appears.
73. Navigate to a backorder item. Verify the `backorder` hint appears.

### 17. Coach Mark Toggle Reset

74. Dismiss several coach marks.
75. Toggle `onboardingPlus` to `false` in the Control Panel, then back to `true`.
76. Trigger the flyout again. Verify all coach marks reappear (dismissed state was reset).

### 18. Coach Mark -- Backdrop Dismissal

77. When a coach mark is visible, click the semi-transparent backdrop area.
78. Verify the coach mark dismisses (same as clicking "Got it").

### 19. Coach Mark -- X Button

79. When a coach mark is visible, click the X close button in the header.
80. Verify the coach mark dismisses.
