# SHR-002: SHARE-002 — Cart Reconstruction from Shared URL

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-002 |
| **Title** | SHARE-002 — Cart Reconstruction from Shared URL |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P0 |
| **Status** | Done |

## Description

**User Story:** As a recipient of a shared cart link, I want the page to load with the exact items my friend shared, so I can review and potentially purchase them.

**Requirements:**

product catalog (`getCatalog(brandId)`). marker, protection plan marker) or product was removed), skip it silently — don't error. loading a preset or scenario). copy via `getPatinaCopy(DS, 'cart.sharedBanner')`). using `history.replaceState` — same pattern as existing `scenario` and `preset` param handling. precedence (explicit share > demo presets).

**Acceptance Criteria:**

## Acceptance Criteria

- [x] Product name, price, and image from the catalog lookup
- [x] Quantity from the URL parameter
- [x] Attribute flags decoded back to attributes (personalization marker, gift
- [x] A URL with `?cart=PB-12345:2,PB-67890:1&brand=pottery-barn` loads a 2-item cart
- [x] Invalid SKUs are silently skipped (no crash, no error modal)
- [x] The URL is cleaned after load (no `?cart=` in the address bar)

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `urlParams.js` |
| `history.replaceState` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

- PB-12345
- PB-67890

## Screenshots

![Default](../screenshots/shr-002-share-002-cart-reconstruction-from-shared-url.png)
![Dark mode](../screenshots/shr-002-share-002-cart-reconstruction-from-shared-url-dark.png)
![Mobile](../screenshots/shr-002-share-002-cart-reconstruction-from-shared-url-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `urlParams.js`
