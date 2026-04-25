# REQ-GIFT-009: eGift Email Notification

> Created: 2026-04-13 | Feature: Gifting Experience

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-GIFT-009 |
| **Epic** | Gifting |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: End-to-End Gift Flow (Mark, Wrap, Message, Confirm) Status: Complete > Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.6 --- The Gifting Experience covers the complete flow of buying an item as a gift: marking items, selecting gift wrap, writing a personal message, optionally notifying a recipient by email, and seeing all of it reflected in the order summary and confirmation page. This is the mechanical plumbing that makes gifting work across every page. What this covers: Gift Options Modal, per-item gift indicators, gift wrap pricing, gift data state management, order summary line items, checkout page surfaces, and • Toggle: "Send email notification to recipient" • When enabled, shows email address input field • Email validated on save: ^[^\s@]+@[^\s@]+\.[^\s@]+$ • Two validation errors: - Toggle on + no email: "Email address is required" - Toggle on + invalid email: "Please enter a valid email address" • Validation blocks save until corrected

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-GIFT-009_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
