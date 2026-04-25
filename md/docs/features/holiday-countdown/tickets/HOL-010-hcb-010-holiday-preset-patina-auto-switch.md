# HOL-010: HCB-010: Holiday Preset → Patina Auto-Switch

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | HOL-010 |
| **Title** | HCB-010: Holiday Preset → Patina Auto-Switch |
| **Epic / Theme** | Promotional Modes |
| **Priority** | P1 |
| **Status** | Done |

## Description

When a user loads a holiday event preset from the Cart Builder (e.g., "Easter Event"), the app automatically switches to the corresponding seasonal patina for full visual immersion.

(e.g., `easter → eggHunt`). Only holidays with a matching patina trigger the switch. check for `preset.isHolidayEvent` and call `onSettingChange('stylingMode', patinaId)`. normally without switching modes. in `HOLIDAY_PATINA_MAP`.

## Acceptance Criteria

- [x] **Mapping:** `HOLIDAY_PATINA_MAP` in `roomPresets.js` maps holiday IDs to patina IDs
- [x] **Trigger:** Both Room mode (toggle) and Custom mode (append) paths in `CartBuilder.jsx`
- [x] **Graceful fallback:** If no patina exists for the current holiday, the preset loads
- [x] **All 11 holidays wired:** All US holidays have matching seasonal patinas registered

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

| Key |
|-----|
| `roomPresets.js` |
| `CartBuilder.jsx` |
| `preset.isHolidayEvent` |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/hol-010-hcb-010-holiday-preset-patina-auto-switch.png)
![Dark mode](../screenshots/hol-010-hcb-010-holiday-preset-patina-auto-switch-dark.png)
![Mobile](../screenshots/hol-010-hcb-010-holiday-preset-patina-auto-switch-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

- `roomPresets.js`
- `CartBuilder.jsx`
