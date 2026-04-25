# DDA-004: R1: Simulated `digitalData` Object

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | DDA-004 |
| **Title** | R1: Simulated `digitalData` Object |
| **Epic / Theme** | Analytics & Instrumentation |
| **Priority** | P1 |
| **Status** | Done |

## Description

**R1.1** Expose `window.digitalData` on every Patina page (cart, checkout, furniture checkout, confirmation) when dev mode is active

**R1.2** The object structure should mirror production as closely as possible, using the schemas captured above

**R1.3** Values should be REAL — pulled from Patina's actual state:

**R1.4** The object should update in real-time as state changes (brand switch, cart modification, payment selection, etc.)

## Acceptance Criteria

- [x] `x_cart.items` → populated from the actual cart items
- [x] `x_cart.attributes.itemCount` → actual item count
- [x] `x_user.profile.authenticationStatus` → "Anonymous" (guest) or "Authenticated" (signed in)
- [x] `x_user.profile.loyaltyTier` → based on selected payment card / rewards tier
- [x] `page.pageName` → based on current page
- [x] `page.attributes.checkoutType` → "regular" or "furniture"
- [x] `cart.attributes.hasInHomeConsolidation` → based on shipment consolidation state

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `window.digitalData` |
| `page.pageName` |
| `page.attributes.checkoutType` |
| `cart.attributes.hasInHomeConsolidation` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/dda-004-r1-simulated-digitaldata-object.png)
![Dark mode](../screenshots/dda-004-r1-simulated-digitaldata-object-dark.png)
![Mobile](../screenshots/dda-004-r1-simulated-digitaldata-object-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
