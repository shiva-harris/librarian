# Post-Purchase Account Creation — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

After a guest completes an order, the confirmation page offers inline account creation.
The guest's email is pre-filled from checkout; they only need to set a password. On
success, the section transitions to a confirmation message and the user becomes signed in.
The prompt is optional and non-intrusive — it should feel like a convenience, not a gate.

Consolidates PATINA-017.

## Requirements

1. **REQ-PPAC-001**: Account creation section appears on the confirmation page only for
   guest orders (detected via `isGuestOrder` flag on the order data).
2. **REQ-PPAC-002**: Email field pre-filled from the checkout email. The email is
   read-only (user cannot change it at this point).
3. **REQ-PPAC-003**: Password field with inline requirements display (length, complexity).
4. **REQ-PPAC-004**: Three-state flow: `idle` (form visible) -> `creating` (loading) ->
   `created` (success confirmation).
5. **REQ-PPAC-005**: On success, the section collapses to show "Account created"
   confirmation text. The global `isSignedIn` state is set to `true`.
6. **REQ-PPAC-006**: Section appears in columns 2-4 of the confirmation page layout,
   alongside order details. It should be visually balanced with the print button.
7. **REQ-PPAC-007**: The section does NOT appear for signed-in users or associate/B2B
   sessions.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode toggle. Form inputs and success state adapt. |

## Copy Keys

| Key | Section |
|-----|---------|
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CONFIRMATION-DEFAULT` | Standard order confirmation page |

## Dark Mode Notes

- Form inputs use dark mode palette: background `#1e1b18`, border `#3a3533`, text
  `#f5f0eb` via `.patina-dark` CSS overrides.
- CTA button uses `getDarkBrandColor()` for the button background.
- Password requirements text uses dark mode muted colors.
- Success state text adapts via `DS.isDark` conditional.

## Mobile Notes

- Account creation form stacks vertically on mobile, full-width inputs.
- The section appears below the order summary on mobile (column reflow).
- Touch targets on the "Create Account" button meet 44x44px minimum.
- All form fields are single-column at 375px.

## Technical Notes

- Component: `src/components/checkout/ConfirmationPage.jsx`.
- `accountState`: local state with values `'idle'`, `'creating'`, `'created'`.
- `onCreateAccount` callback passed from `App.jsx` sets global `isSignedIn` state.
- `handleCreateAccount` triggers the simulated creation flow (no real backend).
- Guest detection: `isGuestOrder` property on the order data object.
- The section is rendered conditionally: only when `isGuestOrder && !isSignedIn`.
