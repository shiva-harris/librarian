# REQ-GIFT-001: Modal Launch

> Created: 2026-04-13 | Feature: Gifting Experience

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GIFT-001 |
| **Epic** | Gifting |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: End-to-End Gift Flow (Mark, Wrap, Message, Confirm) Status: Complete > Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.6 --- The Gifting Experience covers the complete flow of buying an item as a gift: marking items, selecting gift wrap, writing a personal message, optionally notifying a recipient by email, and seeing all of it reflected in the order summary and confirmation page. This is the mechanical plumbing that makes gifting work across every page. What this covers: Gift Options Modal, per-item gift indicators, gift wrap pricing, gift data state management, order summary line items, checkout page surfaces, and • Opened via "Gift Options" / "Add Gift Options" button on checkout page • Also accessible from cart page via per-item gift checkbox (opens modal for editing) • Modal renders centered with backdrop overlay at z-index 200+ • Focus trap active (Tab/Shift+Tab cycle within modal, WCAG 2.1 SS2.1.1) • Escape key closes (WCAG 2.1 SS2.1.1) • aria-modal="true", role="dialog", aria-label="Gift options"

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GIFT-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
