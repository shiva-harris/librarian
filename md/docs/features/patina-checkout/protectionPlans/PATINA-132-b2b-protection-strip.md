# PATINA-132: B2B Protection Plan Strip


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-132 |
| **Title** | B2B protection plan strip on sign-in |
| **Epic / Theme** | Protection Plans (Allstate) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

When a B2B/trade account signs in, strip all protection plans from cart items and show
a notification banner explaining the change.

### Source Requirements
- REQ-PROT-007: B2B protection plans not available, strip on sign-in

## Status: Implemented

## Acceptance Criteria

- [x] Protection plan checkboxes hidden for B2B sessions
- [x] Cart total updates to reflect removed plans
- [x] B2B accounts detected via session user type

## Dependencies

- [PATINA-013](../identityAuth/PATINA-013-b2b-account-detection.md) — B2B detection
- [PATINA-130](../protectionPlans/PATINA-130-protection-plan-checkbox.md) — Plan checkbox

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.protection.heading` | modal |
| `modal.protection.whatsCovered` | modal |
| `modal.protection.whatsNotCovered` | modal |
| `modal.protection.howToClaim` | modal |
| `modal.protection.addButton` | modal |
| `modal.allstate.heading` | modal |
| `modal.allstate.addProtection` | modal |
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `signIn.linkText` | signIn |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-ALLSTATE` | Allstate protection plan two-panel detail modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Protection plan checkbox area uses `isDark` conditional: #2e2a27 background in dark mode vs white.
- Plan details modal adapts via `DS.modal.*` tokens and `.patina-dark` CSS overrides.
- Plan comparison table borders: #3a3533 (dark) vs #e5e7eb (light) for cell separators.
- Checkmark icons in comparison: `isDark ? 'text-emerald-400' : 'text-emerald-600'` for feature indicators.

## Mobile Notes

- Plan details modal renders full-screen on mobile with `slideInUp`; centered overlay on desktop.
- Comparison table columns reduce from 3–4 to 2 on mobile; may reflow to stacked on smallest screens.
- Protection plan checkbox area appears below quantity stepper on both mobile and desktop.

