# PATINA-013: B2B Account Detection & Tiered Discounts


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-013 |
| **Title** | B2B account detection and tiered discount application |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P1 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Detect B2B/trade accounts by email domain on sign-in and apply tiered discounts
(10%, 15%, or 20% depending on trade tier). B2B sign-in also strips protection plans
from the cart and locks the promo code field.

### Source Requirements
- REQ-AUTH-007: B2B/trade account detection by email domain with tiered discounts
- REQ-AUTH-014: B2B sign-in strips protection plans from cart with notification banner

## Acceptance Criteria

- [x] `@b2b.com` email domain triggers B2B account detection
- [x] Three B2B tiers with corresponding discount rates: 10% (Silver), 15% (Gold), 20% (Platinum)
- [x] B2B discount applied as a separate line item in order summary
- [x] Protection plans stripped from all cart items on B2B sign-in
- [x] Notification banner: "Protection plans are not available for business accounts"
- [x] Promo code field locked/hidden for B2B accounts
- [x] B2B badge visible in account section of checkout
- [x] Tax exemption checked per state via resale certificate on file

## Test Accounts

| Email | Tier | Discount | Tax Exempt States |
|-------|------|----------|-------------------|
| `alex@b2b.com` | Silver | 10% | (varies) |
| `morgan@b2b.com` | Gold | 15% | (varies) |
| `jordan@b2b.com` | Platinum | 20% | (varies) |
| `sam@b2b.com` | (varies) | (varies) | (varies) |

## Dark Mode Considerations

- B2B discount badges and notification banners adapt to dark mode via CSS cascade
- B2B tier indicators use warm accent colors suitable for dark surfaces

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) -- Email/password sign-in
- [PATINA-132](../protectionPlans/PATINA-132-b2b-protection-strip.md) -- B2B protection plan strip

## Design Notes

- B2B discount appears as its own line in the order summary ("Business discount applied")
- Notification banner for stripped protection plans should be dismissible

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
| `summary.heading` | summary |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Sign-in modal checks `DS.isDark` to apply warm dark palette to inputs (background #1e1b18, text #f5f0eb), buttons, and backgrounds.
- Login CTA uses `getDarkBrandColor()` for button color — maintains WCAG AA 4.5:1 contrast on dark surfaces.
- Text inputs get dark background via `.patina-dark input { background-color: #1e1b18; border-color: #3a3533; color: #f5f0eb }` CSS override.
- Error states use amber/orange (#d97706) which meets contrast requirements on both light and dark backgrounds.

## Mobile Notes

- Sign-in gate stacks vertically on mobile via `@container (max-width: 767px)` — social buttons and form fields go full-width.
- Sign-in modal renders full-screen on mobile with `slideInUp` animation from bottom; centered overlay on desktop.
- All form fields reflow to single column at 375px — no side-by-side inputs.
- Touch targets on sign-in buttons meet WCAG 2.5.5 minimum 44×44px.

## Technical Notes

- B2B account data in `src/data/b2bAccounts.js`
- `getB2BAccount(email)` looks up by email
- `getTaxExemption(b2bAccount, state)` checks state-level exemption
- `B2B_TIERS` object defines discount rates per tier
