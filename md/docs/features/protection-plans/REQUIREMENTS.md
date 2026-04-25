# Allstate Protection Plans — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

Allstate-branded protection plans available on eligible cart items. Plans cover accidental
damage, stains, and structural defects for 3 years. Pricing is ~11% of the item's
effective unit price, rounded to the nearest dollar. Eligible categories include furniture,
lighting, rugs, electrics (WS only), outdoor grills, and cookware sets. B2B accounts do
not see protection plans.

Consolidates PATINA-128, PATINA-129, PATINA-130, PATINA-131, and PATINA-132.

## Requirements

1. **REQ-PP-001**: Plan price = `Math.round(effectiveUnitPrice * 0.11)`. Uses sale price
   when the item is on sale; regular price otherwise. Promo codes do not affect the base
   price used for plan calculation.
2. **REQ-PP-002**: Eligible item categories (by `itemTypeId`):
   - Furniture: `sofa`, `accentChair`, `diningTable`, `bedFrame`, `dresser`, `bookcase`,
     `desk`, `deskChair`, `fileCabinet`
   - Lighting: `lamp`, `chandelier`
   - Rugs: `rug`
   - Electrics (WS-specific): `standMixer`, `blender`, `espressoMachine`, `foodProcessor`
   - Outdoor: `outdoorGrill`
   - Cookware: `cookwareSet`, `knifeSet`
3. **REQ-PP-003**: Both White Glove and Ship to Home items in eligible categories are
   covered.
4. **REQ-PP-004**: Per-item opt-in checkbox below eligible items: "Add 3-Year Protection
   Plan — $XX". Checking adds the plan amount to the cart total.
5. **REQ-PP-005**: Brand-specific headline copy from `PROTECTION_COPY` constant in
   `CartItemRow.jsx`.
6. **REQ-PP-006**: "What's covered" link next to the checkbox opens the
   `ProtectionPlanModal` with category-specific coverage details.
7. **REQ-PP-007**: Coverage details organized by 5 categories: upholstered, hardSurface,
   lighting, rug, electric. Each category lists 7-8 covered incidents, 6-7 exclusions,
   and a 3-step claim process (Report, Describe, Resolution).
8. **REQ-PP-008**: `AllstateModal` provides the full two-panel detail view with plan
   comparison, terms, and fine print.
9. **REQ-PP-009**: B2B accounts do not see protection plan checkboxes. On B2B sign-in,
   any existing plan selections are stripped from the cart and the cart total updates.
10. **REQ-PP-010**: Cart builder items use the `warrantyEligible` attribute flag. Scenario
    items are checked against the `WARRANTY_ELIGIBLE_TYPES` set.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `coverageDisplay` | string | `inline` | Furniture Checkout only: how "What's Covered" details render (`inline` expands in-place, `modal` opens a modal). |

## Copy Keys

| Key | Section |
|-----|---------|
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

## Dark Mode Notes

- Protection plan checkbox area: `isDark ? '#2e2a27' : 'white'` background.
- Plan details modal adapts via `DS.modal.*` tokens and `.patina-dark` CSS overrides.
- Comparison table borders: `#3a3533` (dark) vs `#e5e7eb` (light).
- Checkmark icons: `isDark ? 'text-emerald-400' : 'text-emerald-600'`.

## Mobile Notes

- Plan details modal renders full-screen on mobile with `slideInUp`; centered overlay on
  desktop.
- Comparison table columns reduce from 3-4 to 2 on mobile.
- Protection plan checkbox area appears below the quantity stepper on both viewports.

## Technical Notes

- Plan pricing computed inline in `src/components/cart-page/CartItemRow.jsx`.
- Coverage data: `src/data/protectionPlanData.js` exports `getCoverageDetails(itemTypeId)`,
  `getPlanCategoryLabel(itemTypeId)`, and `PLAN_CATEGORIES`.
- Two modal components: `ProtectionPlanModal.jsx` (quick coverage popup) and
  `AllstateModal.jsx` (full two-panel detail).
- B2B plan strip logic lives in the sign-in handler in `App.jsx`.
