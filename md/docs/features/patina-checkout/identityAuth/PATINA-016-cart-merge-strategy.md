# PATINA-016: Cart Merge Strategy


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-016 |
| **Title** | Cart merge strategy (guest cart wins) |
| **Epic / Theme** | Identity & Authentication |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

When a guest user signs in with items already in their cart, the guest cart takes precedence.
No surprise cart inflation from previously saved carts. Save-for-later items from the
account are NOT restored when signing in from the checkout gate.

### Source Requirements
- REQ-AUTH-010: Cart merge strategy on sign-in: guest cart wins, no surprise cart inflation
- REQ-AUTH-011: Signing in from checkout gate does NOT restore saved-for-later items

## Acceptance Criteria

- [x] Guest cart items are preserved after sign-in
- [x] No server-side saved cart items are merged in
- [x] Cart total does not change unexpectedly on sign-in
- [x] Save-for-later items from account are not restored at checkout gate
- [x] If signing in from the cart page (not gate), SFL may restore 2-3 items if SFL is empty

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) -- Email/password sign-in

## Design Notes

- The principle: no surprises at point of purchase
- Cart count badge should not jump after sign-in

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.addressBook.heading` | modal |
| `modal.addressBook.search` | modal |
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |
| `address.bookHeading` | address |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-ADDR-LIST` | Address book modal (100 addresses) |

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

- This is a client-side simulator with no backend -- the "merge" strategy is enforced by
  simply keeping the existing cart state unchanged when `isSignedIn` flips to true
- Session persistence was removed in v0.9.99.8 (was auto-restoring stale carts)
- The unified cart in `useCart` hook manages all items; sign-in only unlocks address book
  and saved payment modals, it does not add items to the cart
