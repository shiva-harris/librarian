# PATINA-130: Per-Item Protection Plan Checkbox


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-130 |
| **Title** | Per-item opt-in checkbox in cart row |
| **Epic / Theme** | Protection Plans (Allstate) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Checkbox per eligible item in cart to opt into Allstate protection plan.

### Source Requirements
- REQ-PROT-005: Opt-in checkbox per eligible item

## Status: Implemented

## Acceptance Criteria

- [x] Checkbox below eligible items with plan price (e.g., "Add 3-Year Protection Plan — $XX")
- [x] Brand-specific headline text from `PROTECTION_COPY` constant
- [x] Checking adds plan amount to cart total
- [x] Unchecking removes plan amount
- [x] "What's covered" link next to checkbox (opens ProtectionPlanModal)
- [x] Allstate logo/branding shown

## Dependencies

- [PATINA-128](../protectionPlans/PATINA-128-protection-plan-pricing.md) — Plan pricing
- [PATINA-129](../protectionPlans/PATINA-129-protection-plan-eligibility.md) — Eligibility
- [PATINA-038](../cartDisplay/PATINA-038-cart-item-row.md) — Cart item row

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
| `coverage.whatsLabel` | coverage |
| `protection.addButton` | protection |
| `protection.addedBadge` | protection |
| `protection.removeButton` | protection |
| `protection.detailsLink` | protection |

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

