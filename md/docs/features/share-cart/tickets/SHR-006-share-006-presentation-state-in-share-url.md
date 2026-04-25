# SHR-006: SHARE-006 — Presentation State in Share URL

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | SHR-006 |
| **Title** | SHARE-006 — Presentation State in Share URL |
| **Epic / Theme** | Social & Sharing |
| **Priority** | P1 |
| **Status** | Done |

## Description

**User Story:** As a customer sharing my cart, I want the recipient to see the same brand, styling mode, and settings I have active, so the experience matches.

**Requirements:**

existing `s.*` parameter system (e.g., `s.darkMode=1`, `s.saleMode=1`). are excluded from the share URL. cart page.

**Acceptance Criteria:** `?brand=west-elm&mode=polished&s.darkMode=1`

## Acceptance Criteria

- [x] Sharing from West Elm + Patina dark mode generates a URL with
- [x] Recipient sees the same brand and mode without manually configuring anything

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/shr-006-share-006-presentation-state-in-share-url.png)
![Dark mode](../screenshots/shr-006-share-006-presentation-state-in-share-url-dark.png)
![Mobile](../screenshots/shr-006-share-006-presentation-state-in-share-url-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
