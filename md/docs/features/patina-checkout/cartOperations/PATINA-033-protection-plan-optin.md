# PATINA-033: Protection Plan Opt-In


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-033 |
| **Title** | Protection plan opt-in per eligible item |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `CartItemRow.jsx` |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Checkbox per eligible cart item to add a protection plan (Allstate). Plan price is ~11%
of effective unit price, rounded to nearest dollar. Eligible categories: furniture,
lighting, rugs, electrics (all brands, not WS-only).

### Source Requirements
- REQ-CART-013: Protection plan opt-in checkbox
- REQ-PROT-001 through REQ-PROT-005: Full protection plan requirements

## Acceptance Criteria

- [x] Checkbox appears below eligible items in cart (below qty stepper area)
- [x] Plan price calculated as `Math.round(effectivePrice * 0.11)` (~11% of effective unit price)
- [x] Price rounds to nearest dollar
- [x] Brand-specific headline copy via `PROTECTION_COPY` dictionary (9 brands)
- [x] Checking toggles `protectionPlan` attribute and `onToggleProtection` callback
- [x] "What's Covered" link opens `ProtectionPlanModal` via `onShowProtectionDetails`
- [x] Suppressed for B2B accounts (`isB2B` prop)
- [x] `stripProtectionPlans()` method removes plans from all items (used on B2B sign-in)
- [x] Eligibility determined from `WARRANTY_ELIGIBLE_TYPES` set (dynamically built from `ITEM_TYPES` where `warrantyEligible: true`)

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management
- [PATINA-128](../protectionPlans/PATINA-128-protection-plan-pricing.md) — Protection plan pricing engine

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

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

- CartPage passes `DS` and `isDark` to all child components (CartItemRow, DeliveryGroup, CartOrderSummary).
- Brand color adaptation happens inline: `isDark ? darkBrand?.ui : brand?.primaryColor` for buttons, icons, and borders.
- Dark mode flyouts use `DS.darkColors.surfaceBg` (#242120) background and `#3a3533` borders.
- Quantity stepper restyled in dark mode via `.patina-dark .qty-stepper` CSS rules (dark backgrounds, warm borders).

## Mobile Notes

- CartPage uses `useMobileLayout()` hook to detect mobile/tablet and conditionally adjust layout.
- Item list stacks vertically on mobile; order summary moves below items via `flex-col` and `order:` CSS.
- Flyout width is dynamic: `w-[90vw]` on mobile vs `w-[480px]` on desktop.
- `isMobileLayout` passed through prop chain to DeliveryGroup, CartItemRow, CartOrderSummary for JS-level layout decisions.

## Technical Notes

- `PROTECTION_COPY` in CartItemRow: PB = "Worth Protecting", WS = "Safeguard Your Investment", WE = "Keep It Flawless", etc.
- Protection plan checkbox has ShieldCheck icon with brand-colored fill when checked
- Builder items use `warrantyEligible` attribute toggle; scenario items check `itemTypeId` against `WARRANTY_ELIGIBLE_TYPES`

## Dark Mode / Font Scale

- Protection plan row background: `#2e2a27` in dark mode, `rgba(249,250,251,0.5)` in light
- Checkbox border: `#7a726b` in dark mode, `border-gray-300` in light
- Checkbox fill when checked uses `adaptedUiColor` (dark-mode-aware brand color)
- Font sizes use relative units — fontScale applies automatically
