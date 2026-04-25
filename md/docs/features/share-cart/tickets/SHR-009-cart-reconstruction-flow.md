# SHR-009: Cart Reconstruction Flow

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-009 |
| **Title** | Cart Reconstruction Flow |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P1 |
| **Status** | Done |

## Description

URL loaded → parseUrlParams() extracts cart param → splitCartTokens() parses SKU:QTY|FLAGS tokens → resolveProducts(tokens, brandId) looks up each SKU in catalog → loadCart(resolvedItems) replaces current cart → history.replaceState() cleans URL → show "Cart shared by a friend" toast

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/shr-009-cart-reconstruction-flow.png)
![Dark mode](../screenshots/shr-009-cart-reconstruction-flow-dark.png)
![Mobile](../screenshots/shr-009-cart-reconstruction-flow-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
