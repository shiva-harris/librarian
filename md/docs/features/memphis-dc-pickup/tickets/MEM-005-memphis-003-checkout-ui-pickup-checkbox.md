# MEM-005: MEMPHIS-003: Checkout UI — Pickup Checkbox

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | MEM-005 |
| **Title** | MEMPHIS-003: Checkout UI — Pickup Checkbox |
| **Epic / Theme** | Fulfillment |
| **Priority** | P1 |
| **Status** | Done |

## Description

On the shipping address step in checkout, display a checkbox for eligible associates:

Shipping section. This lets the associate skip the address entirely by checking the box. Production renders it inside a light gray card with the checkbox on the left and the two lines of copy on the right. Unchecking restores the previous address.

## Acceptance Criteria

- [x] **Visibility:** Only when ALL of these are true:
- [x] Signed-in as an associate (`@wsi.com` domain)
- [x] Associate account has `memphisDcEligible: true`
- [x] Cart contains NO White Glove delivery items
- [x] Memphis DC Pickup feature toggle is ON
- [x] **Position:** **Above the shipping address card** — the first element in the
- [x] **Behavior:** Checking the box replaces the shipping address with the DC address.
- [x] **Copy (Today):** Matches production exactly:
- [x] Label: **"Pick up at the MEMPHIS Distribution Center"** (MEMPHIS in caps)
- [x] Subtitle: **"Items shipped directly from manufacturer cannot be picked up at the distribution center"**
- [x] **Copy (Patina/Atelier):** Uses `getPatinaCopy()` with key `memphisDcPickup`

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/mem-005-memphis-003-checkout-ui-pickup-checkbox.png)
![Dark mode](../screenshots/mem-005-memphis-003-checkout-ui-pickup-checkbox-dark.png)
![Mobile](../screenshots/mem-005-memphis-003-checkout-ui-pickup-checkbox-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
