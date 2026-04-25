# REQ-SCARCITY-007: Color constraints: badges use amber and red tones. Green

> Created: 2026-04-13 | Feature: Scarcity & Urgency Badges

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-SCARCITY-007 |
| **Epic** | Engagement & Conversion |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Requirements REQ-SCARCITY-001 -- Low stock badge: driven by item.attributes.lowStock. Options: "Only a few left", "Only 2 left", "Last one!", "Selling fast". Renders in error styling (red text via DS.text.error or text-red-600 font-medium). REQ-SCARCITY-002 -- Limited Time Offer label: driven by item.attributes.limitedTimeOffer. Options: "Ends Today", "Ends Tomorrow", "Last 48 Hours", "This Weekend Only". Renders as a Tag icon + amber text label in the sale/discount label area. When a sale price exists, the LTO text replaces the generic "Sale" label. REQ-SCARCITY-003 -- Social proof text: driven by item.attributes.socialProof. Free-text field (e.g., "47 bought this week", "120 people viewing this"). Renders in muted text styling (DS.text.muted or text-gray-500). Always positioned last in the badge stack so policy/urgency warnings take visual priority. REQ-SCARCITY-004 -- All three badge types are independent. An item can have low stock, an LTO label, and social proof text simultaneously. REQ-SCARCITY-005 -- Badges are configured per item via the Cart Builder's AttributePanel. lowStock and limitedTimeOffer are select-type attributes with predefined value options. socialProof is a free-text field. REQ-SCARCITY-006 -- Badge rendering order in the delivery bar area: 1. Made-to-order cancellation warning (if applicable) 2. Low stock warning Scarcity and Urgency Badges > Source ticke

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-SCARCITY-007_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
