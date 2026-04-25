# REQ-SCARCITY-003: Social proof text: driven by `item.attributes.socialProof`.

> Created: 2026-04-13 | Feature: Scarcity & Urgency Badges

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-SCARCITY-003 |
| **Epic** | Engagement & Conversion |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Source ticket: PATINA-035 Display scarcity, urgency, and social proof badges on cart item rows. Three independent badge types -- low-stock warnings, Limited Time Offer labels, and social proof text -- are driven by per-item attributes set in the Cart Builder's AttributePanel. All three can be active simultaneously on the same item. Badges appear in the delivery status bar area at the bottom of each cart item row, below the delivery window and above the BOPIS opt-in link. They use amber/warm color tones (never green, per brand guidelines). Requirements REQ-SCARCITY-001 -- Low stock badge: driven by item.attributes.lowStock. Options: "Only a few left", "Only 2 left", "Last one!", "Selling fast". Renders in error styling (red text via DS.text.error or text-red-600 font-medium). REQ-SCARCITY-002 -- Limited Time Offer label: driven by item.attributes.limitedTimeOffer. Options: "Ends Today", "Ends Tomorrow", "Last 48 Hours", "This Weekend Only". Renders as a Tag icon + amber text label in the sale/discount label area. When a sale price exists, the LTO text replaces the generic "Sale" label. REQ-SCARCITY-003 -- Social proof text: driven by item.attributes.socialProof. Free-text field (e.g., "47 bought this week", "120 people viewing this"). Renders in muted text styling (DS.text.muted or text-gray-500). Always positioned last in the badge stack so policy/urgency warnings take visual

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-SCARCITY-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
