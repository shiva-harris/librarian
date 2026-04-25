# PGC-003: Promo State Persistence

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PGC-003 |
| **Title** | Promo State Persistence |
| **Epic / Theme** | Promotions |
| **Priority** | P1 |
| **Status** | Done |

## Description

CheckoutPage.jsx and FurnitureCheckoutPage.jsx

## Acceptance Criteria

- [x] **Single source of truth:** `appliedPromo` in App.jsx (already exists)
- [x] **Lift local state:** Remove local `appliedPromo` / `setAppliedPromo` from
- [x] **Pass down:** App.jsx passes `appliedPromo`, `onApplyPromo`, `onRemovePromo` as props
- [x] **Persistence flow:**

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pgc-003-promo-state-persistence.png)
![Dark mode](../screenshots/pgc-003-promo-state-persistence-dark.png)
![Mobile](../screenshots/pgc-003-promo-state-persistence-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
