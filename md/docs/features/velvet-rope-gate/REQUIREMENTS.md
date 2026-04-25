# Velvet Rope Gate — Requirements

> Feature: Client-side passphrase gate restricting access to the Patina app
> Source: `index.html` (gate script), Cinematic Intro system

---

## Description

The Velvet Rope Gate is a lightweight access control mechanism that restricts who can
view the Patina prototype. Because Patina contains proprietary WSI brand assets, product
photography, and business logic, it should not be publicly accessible without some form
of gatekeeping.

The current implementation is a client-side passphrase check — a simple barrier that
prevents casual access but is not a security boundary (the code is visible in the
browser). A planned upgrade to Cloudflare Access (Zero Trust) would provide server-side
authentication with email OTP, GitHub SSO, or Google SSO, allowing `@wsgc.com` emails
and invited collaborators.

The Cinematic Intro (`CinematicIntro.jsx`) serves as the app's first-visit welcome
experience, separate from the passphrase gate. It plays a keynote-style animation
sequence on first load and can be replayed from the Control Panel.

---

## Requirements

### Passphrase Gate

1. On first visit, users are presented with a passphrase input before accessing the app.
2. The correct passphrase grants access and stores an auth token in `localStorage` to avoid re-prompting on return visits.
3. An incorrect passphrase shows an error message without granting access.
4. The gate renders before the React app mounts (in `index.html`, not in a React component).
5. The gate is styled with the Patina brand aesthetic (warm tones, clean typography).

### Cinematic Intro

6. After passing the gate (or on first visit if no gate), the Cinematic Intro plays a multi-step keynote animation.
7. The intro can be dismissed at any time.
8. The intro is marked as "seen" in `localStorage` (`patina-intro-seen`) and does not replay on subsequent visits.
9. The intro can be replayed via the Control Panel "Replay Intro" button, which clears the localStorage flag.
10. After the intro completes or is dismissed, the user lands on the cart page with a fresh cart.

### Planned Upgrades

11. Replace client-side passphrase with Cloudflare Access (Zero Trust) for proper server-side auth.
12. Allow `@wsgc.com` email domain and explicitly invited external users.
13. Consider a custom domain (`patina.yourdomain.com`) for a cleaner share URL.

---

## Setting Keys

No Control Panel settings for the passphrase gate. The gate operates independently of the React app.

The Cinematic Intro has an indirect control:
- "Replay Intro" button in the Control Panel clears `patina-intro-seen` from localStorage.

---

## Copy Keys

No patinaCopy keys. The gate uses hardcoded copy in `index.html`.

---

## Screen IDs

No screen ID for the passphrase gate (it runs before the React app mounts).

The Cinematic Intro is lazy-loaded as `CinematicIntro.jsx` but does not have a screen ID.

---

## Dark Mode Notes

- The passphrase gate renders independently of the Design System, so dark mode does not apply.
- The Cinematic Intro uses its own dark background styling (not dependent on DS dark mode).

---

## Mobile Notes

- The passphrase input should be usable on mobile viewports (centered, appropriately sized).
- The Cinematic Intro should scale to fit mobile screens.

---

## Technical Notes

- The gate script executes in `index.html` before `<script type="module" src="/src/main.jsx">` loads.
- Auth state is stored in `localStorage` — clearing storage re-triggers the gate.
- The Cinematic Intro is lazy-loaded (`lazyRetry(() => import('./components/onboarding/CinematicIntro.jsx'))`) and rendered conditionally based on `showCinematicIntro` state in App.jsx.
- The intro's `onDismiss` callback resets the page to cart and clears the cart.
- The `public/intro/index.html` page is a separate standalone trailer/marketing page (not the passphrase gate).
