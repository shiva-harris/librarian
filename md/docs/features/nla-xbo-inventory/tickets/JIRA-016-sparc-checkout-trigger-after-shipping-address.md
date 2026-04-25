# JIRA-016: SPARC Checkout: trigger after shipping address

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-016 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-016 — SPARC Checkout: Trigger After Shipping Address User Story: As a customer in regular checkout, I want to know about inventory issues as soon as my shipping address is submitted, so I can resolve them before entering payment information. Requirements: In SPARC (regular) checkout, inventory reservation occurs after the customer submits their shipping address. If the reservation response contains NLA, XBO, or partial availability items, the flyout triggers immediately after address submission. The customer resolves all items before proceeding to the payment step. If the initial reservation is clean (no issues), checkout proceeds normally. Acceptance Criteria: • Flyout triggers after shipping address submission when inventory issues exist. • Customer resolves all items before reaching the payment step. • Clean reservations proceed without interruption. --- JIRA-017 — SPARC Checkout: Re-Trigger on Quantity Change User Story: As a customer who changes item quantities during checkout,

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-016_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
