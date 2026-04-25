# Velvet Rope Gate — UAT Test Cases

> Feature: Client-side passphrase gate and first-visit intro
> Source: `index.html`, `src/components/onboarding/CinematicIntro.jsx`

---

## Prerequisites

- Access to the deployed Patina app (GitHub Pages) or local dev server
- Ability to clear localStorage in browser dev tools

---

## Test Cases

### 1. Passphrase Gate

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Gate on first visit | Clear localStorage. Navigate to Patina URL. | Passphrase input appears before the app loads. |
| 1.2 | Correct passphrase | Enter the correct passphrase. Submit. | Gate dismisses. App loads. Auth token stored in localStorage. |
| 1.3 | Incorrect passphrase | Enter a wrong passphrase. Submit. | Error message appears. App does not load. |
| 1.4 | Return visit (auth cached) | After successful auth, refresh the page. | No gate appears. App loads directly (localStorage token persists). |
| 1.5 | Clear auth | Clear localStorage. Refresh. | Gate reappears, requiring passphrase again. |

### 2. Gate Styling

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Visual design | Trigger the gate. | Clean, Patina-branded design. Warm tones, readable typography. Not generic or developer-looking. |
| 2.2 | Mobile gate | View the gate at 375px. | Input field and submit button are usable. No horizontal overflow. Centered layout. |

### 3. Cinematic Intro

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | First visit intro | Clear localStorage (`patina-intro-seen`). Pass the gate. | Cinematic intro plays: multi-step keynote animation with Patina branding. |
| 3.2 | Dismiss intro early | During the intro, click dismiss/skip. | Intro closes. User lands on cart page with a fresh cart. |
| 3.3 | Intro marked as seen | After intro completes or is dismissed. | `patina-intro-seen` is set in localStorage. |
| 3.4 | No intro on return visit | Refresh the page after seeing the intro. | Intro does not play. App loads directly to cart page. |
| 3.5 | Replay intro | In Control Panel, click "Replay Intro." | localStorage flag cleared. Intro plays again. |
| 3.6 | Intro on mobile | View the intro at 375px. | Animations scale to fit mobile screen. Content is readable. |

### 4. Transition: Gate to Intro to App

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | Full first-visit flow | Clear all localStorage. Navigate to Patina. Enter passphrase. | Gate -> Intro animation -> Cart page. Smooth transitions between each stage. |
| 4.2 | Return visit flow | After first visit, refresh. | No gate, no intro. Directly to cart page. |
| 4.3 | Partial clear | Clear `patina-intro-seen` but keep auth token. Refresh. | No gate (auth cached). Intro plays (seen flag cleared). Then cart page. |

### 5. Edge Cases

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Multiple rapid submits | Rapidly click submit with correct passphrase. | Gate processes once. No duplicate app mounts or intro plays. |
| 5.2 | Passphrase with whitespace | Enter passphrase with leading/trailing spaces. | Trimming behavior: either accept (if trimmed) or reject clearly. |
| 5.3 | Empty passphrase | Submit with empty input. | Error message. Gate does not dismiss. |

### 6. Security Limitations (Known)

| # | Note |
|---|------|
| 6.1 | Client-side only — passphrase is visible in page source. Not a security boundary. |
| 6.2 | localStorage token can be forged by anyone who inspects the code. |
| 6.3 | Planned upgrade: Cloudflare Access (Zero Trust) for server-side auth with email OTP or SSO. |
