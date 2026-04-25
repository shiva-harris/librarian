# PATINA-129: Protection Plan Eligibility


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-129 |
| **Title** | Protection plan eligibility by category + brand |
| **Epic / Theme** | Protection Plans (Allstate) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Determine protection plan eligibility by item category and brand. Eligible: furniture,
lighting, rugs. WS additionally: electrics. Both WG and Ship to Home items eligible.

### Source Requirements
- REQ-PROT-002: Eligible categories
- REQ-PROT-003: Both WG and STH items covered

## Status: Implemented

## Acceptance Criteria

- [x] Furniture: sofa, accentChair, diningTable, bedFrame, dresser, bookcase, desk, deskChair, fileCabinet
- [x] Lighting: lamp, chandelier
- [x] Rugs: rug
- [x] Electrics: standMixer, blender, espressoMachine, foodProcessor (WS-specific items)
- [x] Outdoor: outdoorGrill
- [x] Cookware: cookwareSet, knifeSet
- [x] Both WG and Ship to Home items in eligible categories are covered
- [x] Non-eligible categories: no plan checkbox shown
- [x] Brand-specific headline copy (`PROTECTION_COPY` in CartItemRow.jsx)
- [x] Cart builder items: `warrantyEligible` attribute flag
- [x] Scenario items: checked against `WARRANTY_ELIGIBLE_TYPES` set

## Dependencies

- [PATINA-042](../cartItemTypes/PATINA-042-item-type-registry.md) — Item type registry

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
| `giftGiver.occasion.wedding` | giftGiver |
| `giftGiver.occasion.baby` | giftGiver |
| `giftGiver.occasion.housewarming` | giftGiver |
| `giftGiver.occasion.birthday` | giftGiver |
| `giftGiver.occasion.retirement` | giftGiver |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-ALLSTATE` | Allstate protection plan two-panel detail modal |
| `MODAL-CART-BUILDER` | Cart builder overlay (Quick Start + Custom mode) |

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

- `PLAN_CATEGORIES` in `src/data/protectionPlanData.js` maps itemTypeId to coverage category
- 5 coverage categories: upholstered, hardSurface, lighting, rug, electric
- `WARRANTY_ELIGIBLE_TYPES` set in `CartItemRow.jsx` for scenario items
