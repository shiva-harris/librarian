# PATINA-131: "What's Covered" Detail Modal


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-131 |
| **Title** | "What's covered" detail modal (category-specific) |
| **Epic / Theme** | Protection Plans (Allstate) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Modal showing category-specific coverage details, exclusions, and claim process for
Allstate protection plans.

### Source Requirements
- REQ-PROT-006: Category-specific coverage, exclusions, claim process

## Status: Implemented

## Acceptance Criteria

- [x] Modal opens from "What's covered" link on cart item rows
- [x] Coverage details specific to item category via `getCoverageDetails(itemTypeId)`
- [x] 5 category types: upholstered, hardSurface, lighting, rug, electric
- [x] Covered incidents listed (7-8 per category)
- [x] Exclusions listed (6-7 per category)
- [x] 3-step claim process outlined (Report → Describe → Resolution)
- [x] Plan terms / fine print section
- [x] Category label shown in modal header (e.g., "Upholstered Furniture")

## Dependencies

- [PATINA-130](../protectionPlans/PATINA-130-protection-plan-checkbox.md) — Plan checkbox

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `coverageDisplay` | string | `inline` | Furniture Checkout only: how \ |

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
| `MODAL-LEGAL-TERMS` | Terms & Conditions legal modal |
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

## Technical Notes

- `getCoverageDetails(itemTypeId)` from `src/data/protectionPlanData.js`
- `getPlanCategoryLabel(itemTypeId)` for modal header subtitle
- Two-panel layout: `AllstateModal.jsx` (full detail) and `ProtectionPlanModal.jsx` (coverage popup)
