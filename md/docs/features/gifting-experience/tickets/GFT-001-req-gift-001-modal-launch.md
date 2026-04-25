# GFT-001: REQ-GIFT-001: Modal Launch

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | GFT-001 |
| **Title** | REQ-GIFT-001: Modal Launch |
| **Epic / Theme** | Gifting |
| **Priority** | P0 |
| **Status** | Done |

## Description

See REQUIREMENTS.md for full specification.

## Acceptance Criteria

- [x] Opened via "Gift Options" / "Add Gift Options" button on checkout page
- [x] Also accessible from cart page via per-item gift checkbox (opens modal for editing)
- [x] Modal renders centered with backdrop overlay at z-index 200+
- [x] Focus trap active (Tab/Shift+Tab cycle within modal, WCAG 2.1 SS2.1.1)
- [x] Escape key closes (WCAG 2.1 SS2.1.1)
- [x] `aria-modal="true"`, `role="dialog"`, `aria-label="Gift options"`

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/gft-001-req-gift-001-modal-launch.png)
![Dark mode](../screenshots/gft-001-req-gift-001-modal-launch-dark.png)
![Mobile](../screenshots/gft-001-req-gift-001-modal-launch-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
