# TODO — Active Items


> Created: 2026-03-11 | Last updated: 2026-03-29 | v1.0.7.5

> Persistent work tracker. Claude reads this at session start, writes to it when
> work is identified but deferred. See `docs/archive/TODO.md` for completed items.

---

### Infrastructure

- [ ] **Cloudflare Access (Zero Trust)** — Put the Patina app behind real server-side
  authentication using Cloudflare Access (free for up to 50 users). Options: email OTP,
  GitHub SSO, or Google SSO. Policy: allow `@wsgc.com` emails. Would replace the
  client-side passphrase gate with proper auth. Consider a custom domain
  (`patina.yourdomain.com`) for a cleaner share URL.

### /invitation

- [ ] **Amp up /invitation trailer** — The current version uses random stock
  portraits from randomuser.me. Needs real video of the product in motion — smooth
  Playwright recordings of cart→checkout→confirmation flows in Patina mode across
  multiple brands. No annotations, no badges, no music. Let the product speak.
  Video capture script exists at `docs/tools/record-invitation-videos.cjs` but
  the output quality needs creative direction from Shiva.

### Nice-to-Have

- [ ] **Brand-specific product image gaps** — Some category gaps remain (mostly Dormify +
  secondary brands). See `IMAGE-TRACKER.md` for the full audit.
- [ ] **More room presets** — Per-brand preset tuning, additional Quick Start scenarios.
- [ ] **Patina logo** — Needs a real designer. Claude's attempt was... not good.
