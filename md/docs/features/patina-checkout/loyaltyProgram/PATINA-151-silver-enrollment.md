# PATINA-151: Silver Enrollment Flow


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-151 |
| **Title** | Silver enrollment flow (phone opt-in) |
| **Epic / Theme** | Loyalty Program (Key Rewards) |
| **Priority** | P1 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Planned (Not Implemented)

## Description

Silver tier enrollment at checkout via phone number opt-in. 99% of Silver enrollment
happens at checkout.

### Source Requirements
- REQ-LOYALTY-004: Silver enrollment via phone opt-in at checkout

## Acceptance Criteria

- [ ] Enrollment prompt for non-members at checkout — _not implemented_
- [ ] Phone number entry for Silver tier enrollment — _not implemented as enrollment flow_
- [ ] Immediate tier activation on enrollment — _not implemented_
- [ ] Earn rate changes to 2% after enrollment — _not implemented_
- [ ] Enrollment confirmation messaging — _not implemented_

## Dependencies

- [PATINA-148](../loyaltyProgram/PATINA-148-key-rewards-engine.md) — Key Rewards engine
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `modal.sms.heading` | modal |
| `modal.sms.orderNotifications` | modal |
| `modal.sms.deals` | modal |
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `FLYOUT-SMS-DEFAULT` | SMS notification settings flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Key Rewards Gold tier color adapts: `isDark ? '#F5E1A0' : '#96700A'` for warm gold on dark.
- Rewards enrollment section uses dark card background (#2e2a27) in dark mode.
- Points earned text: `isDark ? 'text-emerald-400' : 'text-emerald-600'` for positive reinforcement.
- Key Rewards Visa card art inverts via `filter: invert(1)` in dark mode to maintain legibility.

## Mobile Notes

- Key Rewards enrollment section goes full-width on mobile; constrained column width on desktop.
- Tier badge and points display stack vertically on mobile; horizontal on desktop.
- Rewards section accordion expands full-width within the mobile content area.

## Technical Notes

Silver enrollment is not implemented as a runtime flow in Patina. Silver tier is
set at sign-in time via persona data in `rewardsAccounts.js`. The SMS phone opt-in panel
exists (`SMSSettingsPanel.jsx`) but serves SMS notifications, not Silver enrollment.
Phone enrollment is documented in address data comments but not wired as an interactive flow.
