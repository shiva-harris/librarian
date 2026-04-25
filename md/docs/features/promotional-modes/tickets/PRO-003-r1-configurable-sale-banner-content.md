# PRO-003: R1: Configurable Sale Banner Content

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | PRO-003 |
| **Title** | R1: Configurable Sale Banner Content |
| **Epic / Theme** | Promotional Modes |
| **Priority** | P1 |
| **Status** | Done |

## Description

**R1.1** Add `salePercent` setting (number, default: 40)

**R1.2** Add `saleEventName` setting (string, default: "Premiere Event") "Spring Refresh", "Memorial Day Weekend"

**R1.3** Add `salePromoCode` setting (string, default: empty) (i.e., it's pre-registered in the PROMO_CODES dictionary)

**R1.4** Add `saleDescription` setting (string, default: auto-generated) WE = "modern furniture and home decor", etc.

## Acceptance Criteria

- [x] Controls the "Up to X% Off" number in the banner
- [x] Range: 5–75 in increments of 5
- [x] Displayed as a slider or number input in Control Panel
- [x] Controls the event name after the percentage
- [x] Text input in Control Panel
- [x] Examples: "Premiere Event", "Presidents Day Sale", "Flash Sale",
- [x] Optional promo code displayed in the banner
- [x] When set, banner shows: "Use code FREESHIP99 at checkout"
- [x] When empty, no promo code line appears
- [x] The code should auto-apply when entered in the promo field
- [x] Controls the description line below the headline
- [x] When empty, auto-generates: "Save on select regular-priced [brand-category] items."
- [x] Brand-category adapts: WS = "kitchen and entertaining", PB = "furniture, bedding, and decor",
- [x] Both variables pull from Control Panel settings

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/pro-003-r1-configurable-sale-banner-content.png)
![Dark mode](../screenshots/pro-003-r1-configurable-sale-banner-content-dark.png)
![Mobile](../screenshots/pro-003-r1-configurable-sale-banner-content-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
