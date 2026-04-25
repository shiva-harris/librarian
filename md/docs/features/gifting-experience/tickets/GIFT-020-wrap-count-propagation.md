# REQ-GIFT-020: Wrap Count Propagation

> Created: 2026-04-13 | Feature: Gifting Experience

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GIFT-020 |
| **Epic** | Gifting |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: End-to-End Gift Flow (Mark, Wrap, Message, Confirm) Status: Complete > Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.6 --- The Gifting Experience covers the complete flow of buying an item as a gift: marking items, selecting gift wrap, writing a personal message, optionally notifying a recipient by email, and seeing all of it reflected in the order summary and confirmation page. This is the mechanical plumbing that makes gifting work across every page. What this covers: Gift Options Modal, per-item gift indicators, gift wrap pricing, gift data state management, order summary line items, checkout page surfaces, and • giftWrapCount computed in App.jsx: Object.values(giftData.giftWrap || {}).filter(Boolean).length • Passed as prop: App.jsx → CartPage → CartOrderSummary • Used by order summary to show/hide gift wrap line item --- D. Order Summary Gift Wrap Line

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GIFT-020_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
