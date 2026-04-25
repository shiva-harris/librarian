# PATINA-014: B2B Tax Exemption


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-014 |
| **Title** | B2B tax exemption by state |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P2 |
| **Status** | Implemented (v0.9.99.38) |

## Description

B2B/trade accounts with valid resale certificates on file receive tax exemption when
shipping to states where their certificate is valid. Tax exemption is state-by-state,
not blanket.

### Source Requirements
- REQ-AUTH-008: B2B tax exemption: state-by-state based on resale certificate on file

## Acceptance Criteria

- [x] Tax exemption applies when shipping state matches a state with valid resale cert
- [x] Tax line shows "$0.00" with "(Tax Exempt)" label when exemption applies
- [x] Non-exempt states still show calculated tax
- [x] Exemption status updates when shipping address changes
- [x] Exemption indicator visible in checkout order summary

## Dark Mode Considerations

- Tax exempt label and indicator adapt to dark mode text colors

## Dependencies

- [PATINA-013](../identityAuth/PATINA-013-b2b-account-detection.md) -- B2B account detection
- [PATINA-117](../pricingTax/PATINA-117-vertex-tax.md) -- Tax engine

## Design Notes

- Subtle indicator showing tax-exempt status (no bold or alarming styling)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |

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

- `getTaxExemption(b2bAccount, state)` in `src/data/b2bAccounts.js`
- Returns `{ exempt: true/false, certNumber }` based on the B2B account's `taxExemptStates` array
- Each B2B test account has a `certNumbers` map keyed by state abbreviation
