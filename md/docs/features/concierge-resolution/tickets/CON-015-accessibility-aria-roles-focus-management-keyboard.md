# REQ-CON-015: Accessibility: ARIA Roles, Focus Management, Keyboard Navigation

> Created: 2026-04-13 | Feature: Concierge Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-CON-015 |
| **Epic** | Inventory Resolution |
| **Priority** | High (P1) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Feature: Concierge Inventory Resolution Status: Implemented > Created: 2026-03-28 | Last updated: 2026-03-29 | v1.0.7.5 --- When inventory problems are detected (NLA, backorder, partial availability), Patina mode presents a warm, conversational resolution experience instead of the standard clinical flyout. The ConciergePanel replaces the standard flyout shell with personal-shopper language, muted status treatments, and solution-first framing. Today continues to use the standard flyout unchanged. Scope: Patina mode only. Today is unaffected. Requirement: The ConciergePanel meets WCAG 2.1 AA accessibility requirements. It uses proper ARIA roles, manages focus correctly, and supports full keyboard navigation. Acceptance Criteria: • The panel has role="dialog" and aria-modal="true". • Focus is trapped within the panel while it is open (Tab/Shift+Tab cycle). • Focus moves to the panel when it opens and returns to the trigger element when it closes. • All interactive elements are reachable via keyboard (Tab, Enter, Space, Escape). • Escape key closes the panel (if allowed by the resolution state). • Screen readers announce the panel opening, item status, and resolution options. • Color contrast ratios meet WCAG 2.1 AA minimums (4.5:1 for normal text, 3:1 for large). --- Dependencies | Dependency | File | Notes | |------------|------|-------| | Flyout state management | src/hooks/useF

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-CON-015_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
