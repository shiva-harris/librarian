# PATINA-058: SFL Persistence and Sign-In Restore


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-058 |
| **Title** | SFL persistence and sign-in restore |
| **Epic / Theme** | Save for Later |
| **Status** | **Done** — implemented in `App.jsx` sign-in handler |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

On sign-in, restore 2-3 saved items from the user's account if the SFL list is empty.
Does NOT restore when signing in from the checkout gate (to prevent surprise at purchase).

### Source Requirements
- REQ-SFL-006: On sign-in, restore 2-3 saved items if SFL is empty
- REQ-AUTH-011: No SFL restore from checkout gate

## Acceptance Criteria

- [x] Sign-in from cart page: restore 2-3 items if SFL is empty
- [x] Sign-in from checkout gate: no SFL restore
- [x] Restored items show with product image, name, and price
- [x] Already-populated SFL is not modified on sign-in

## Dependencies

- [PATINA-056](../saveForLater/PATINA-056-sfl-state-management.md) — SFL state management
- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) — Sign-in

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
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |
| `signin.heading` | signin |
| `signin.guest` | signin |
| `signin.createAccount` | signin |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Save for Later action link uses `isDark ? darkLinkColor : brand.primaryColor` for text color.
- Hover state adapts: link color brightens to `#a0d4ec` on hover in dark mode for interactive feedback.
- Saved items list inherits dark card surfaces (#242120) and warm text colors (#f5f0eb) from parent CartPage.

## Mobile Notes

- Save for Later action appears at bottom of item row; wraps to new line on mobile due to narrower gap.
- Saved items section uses full-width layout on mobile; items stack in single column.
- Touch target on save/unsave link meets 44px minimum tap area on mobile.

## Technical Notes

- Restore logic in `App.jsx` sign-in handler — checks `fromCheckoutGate` flag before restoring
- Restored items pulled from the brand's product catalog (simulated account-saved items)

## Dark Mode / Font Scale

- Restored SFL items inherit display styling from SFL display component
- No direct dark mode or fontScale impact on the restore logic
