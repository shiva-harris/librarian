# Onboarding and Cinematic Intro

## Description

Patina has a two-layer onboarding system designed to orient new users and demo audiences:

1. **Cinematic Intro** -- A full-screen, auto-advancing "keynote deck" (~60 seconds, 9 slides)
   that plays on first visit. Apple-style big bold typography with CSS animations, no images.
   Introduces Patina's purpose, the 9 WSI brands, and the breadth of checkout scenarios it covers.
   localStorage-gated: shows once per browser, replayable via `window.__PATINA.replayIntro()`.

2. **Onboarding Modal** -- A multi-step walkthrough modal with progress bar and step dots,
   shown when a user loads a scenario. Explains what they're about to see (NLA, Backorder,
   Partial, or Worst Case) with scenario-specific step content and dynamic item counts.

3. **Coach Marks** -- Contextual hint overlays shown inside the flyout during NLA/XBO
   resolution. Each coach mark explains what the customer is being asked to decide at the
   current flyout step (9 context-specific hints).

## Requirements

### Cinematic Intro

1. Full-screen overlay with dark background (`#0a0a0a`), auto-advancing slides.
2. Slides use Playfair Display (serif), Montserrat (sans), and Cormorant Garamond (serif)
   font families -- loaded via Google Fonts.
3. 9 slides covering: title card, nine brands grid, the promise, scenario flood, closing statement.
4. The scenario flood slide deliberately overflows -- the sheer volume of listed checkout
   scenarios IS the message. You shouldn't be able to read them all.
5. Each slide has a `duration` (in ms) and a `bg` color. Slides auto-advance on timer.
6. Staggered fade-in animations for text elements within each slide (configurable delay and
   translateY offset).
7. `brightenForDarkBg()` adjusts brand colors that would be invisible on the dark intro background.
8. localStorage-gated via `'patina-intro-seen'` key -- shows once per browser.
9. Skippable via: "Skip" button, Escape key, or clicking "Get Started" on the final slide.
10. Replayable via `window.__PATINA.replayIntro()` (clears localStorage gate).
11. Lazy-loaded (`React.lazy`) to avoid adding to the initial bundle.
12. Progress indicator shows current slide number (e.g., "3 / 9") with a progress bar.
13. Navigation: left/right arrow keys advance or go back. Mouse click advances.
14. `prefers-reduced-motion` is respected -- when active, auto-advance should pause or
    animations should be suppressed.

### Onboarding Modal

15. Multi-step modal with progress bar, step dots, Previous/Next/Skip buttons.
16. Two visual styles controlled by `onboardingStyle` setting:
    - `'classic'` -- clean white card with brand-colored accents.
    - `'sticky'` -- yellow post-it note with slight tilt, amber border, and drop shadow.
17. Progress bar fills proportionally to current step position.
18. Step dots are clickable for random-access navigation between steps.
19. Active step dot is 30% larger with the brand's CTA color.
20. "Skip" button on the first step closes the modal without completing.
21. "Back" button on subsequent steps navigates to the previous step.
22. "Got it -- Let's Go!" button on the last step completes the walkthrough.
23. Screen ID: `MODAL-ONBOARDING`.

### Scenario-Specific Steps

24. `getOnboardingSteps(scenarioId, counts)` returns scenario-tailored step arrays:
    - `'default'` -- 3 steps: Welcome, Choose a Scenario, Ready.
    - `'nla'` -- 4 steps: Welcome, What You'll See, Other Scenarios, Ready.
    - `'backorder'` / `'xbo'` -- 3 steps: Welcome, Revised Delivery, Ready.
    - `'partial'` -- 3 steps: Welcome, Limited Stock, Ready.
    - `'worst'` -- 5 steps: Welcome, NLA, Partial, Backorder, Ready.
25. Worst Case steps use live `nlaCount`, `partialCount`, `xboCount` from the cart data
    for dynamic copy (e.g., "3 Items Are No Longer Available").
26. Every scenario ends with a shared "Ready" step: "You're All Set to Explore".
27. Each step has: `icon` (emoji), `tag` (uppercase label), `title`, `body`, optional `sub`.

### Coach Marks

28. Contextual hints shown inside the flyout overlay, triggered by `onboardingPlus` setting.
29. Each coach mark is a centered card with blue accent bar over a semi-transparent backdrop.
30. 9 context-specific hints keyed to flyout state:
    - `grouped_nla_summary` -- unavailable items group overview.
    - `grouped_bo_summary` -- backordered items group overview.
    - `nla_no_alts` -- out of stock, no alternatives shown yet.
    - `nla_with_alts` -- viewing replacement alternatives.
    - `nla_no_results` -- no alternatives found.
    - `partial_no_alts` -- limited stock, no alternatives shown yet.
    - `partial_with_alts` -- viewing full-stock alternatives.
    - `backorder` -- backordered item (supports `'positive'` and `'standard'` tone).
31. Each hint has: `icon`, `tag`, `title`, `body`, `action` (instructional CTA text).
32. Dismissible per-context via the `hintKey` -- once dismissed, that specific hint won't
    reappear until `onboardingPlus` is toggled off and back on.
33. "Got it" button dismisses the current hint.
34. X close button also dismisses.
35. Clicking the backdrop dismisses.

### Dark Mode Adaptation

36. OnboardingModal adapts brand color to `DS.darkColors.brandUi` when `DS.isDark` is true.
37. CTA button uses `getPatinaCtaColor(DS)` with fallback to adapted dark brand colors.
38. CoachMark currently uses a fixed white card with blue accent -- no dark mode adaptation
    (it overlays the flyout which has its own dark styling).

## Setting Keys

| Key | Default | Values | Purpose |
|-----|---------|--------|---------|
| `onboardingPlus` | `false` | bool | Enable coach marks inside the flyout |
| `onboardingStyle` | `'classic'` | `'classic'` / `'sticky'` | Visual style for the onboarding modal |

## Copy Keys

| Key | Component | Purpose |
|-----|-----------|---------|
| `modal.onboarding.welcome` | OnboardingModal | Patina-aware welcome title on first step |

## Screen IDs

| ID | Component | Setup |
|----|-----------|-------|
| `MODAL-ONBOARDING` | OnboardingModal | Load any scenario, modal auto-shows |

## Dark Mode Notes

- OnboardingModal: brand color adapts via `getDarkBrandColor()`. Card background and text
  colors inherit from the standard dark mode cascade.
- CinematicIntro: always renders on a dark background (`#0a0a0a`) regardless of the app's
  dark mode state. It has its own self-contained dark palette.
- CoachMark: white card with blue accent bar. Does not adapt to dark mode independently
  (overlays the flyout's own dark styling).

## Mobile Notes

- CinematicIntro uses `clamp()` for responsive font sizing and `px-6` padding for narrow
  viewports. The brand grid uses `grid-cols-3` which works at 375px.
- OnboardingModal uses `max-w-xl mx-4` for mobile-safe centering.
- CoachMark uses `max-w-sm mx-4` for mobile-safe centering.

## Technical Notes

- **Source files**: `src/components/onboarding/CinematicIntro.jsx` (lazy-loaded),
  `OnboardingModal.jsx`, `CoachMark.jsx`, `src/data/onboardingSteps.js`
- **CinematicIntro** is lazy-loaded via `React.lazy()` to keep the initial bundle small.
- **State management**: `showCinematicIntro` and `showOnboarding` are useState hooks in
  `App.jsx`. Onboarding step index is managed locally.
- **Replay API**: `window.__PATINA.replayIntro()` clears localStorage and shows the intro.
- Coach mark dismissed state is managed via `coachMarkDismissedKey` in App.jsx, reset when
  `onboardingPlus` is toggled off and back on.
