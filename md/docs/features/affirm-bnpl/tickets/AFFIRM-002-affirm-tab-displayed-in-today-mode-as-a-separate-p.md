# REQ-AFFIRM-002: Affirm tab displayed in Today mode as a separate payment type

> Created: 2026-04-13 | Feature: Affirm BNPL

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-AFFIRM-002 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Affirm Buy Now Pay Later Integration > Status: Partial (logo/button only, no SDK integration) > Source tickets: PATINA-079 --- Affirm appears as a Buy Now Pay Later payment option in Patina. The current implementation is visual only — the Affirm logo and button are displayed, but no prequalification flow, application modal, or monthly payment estimation is integrated. This is distinct from the $750+ financing choice (PATINA-080), which is a Key Rewards Visa cardholder benefit — Affirm is a third-party BNPL provider available to any shopper regardless of card. Requirements REQ-AFFIRM-001 — Affirm logo displayed in the payment section header in Patina mode alongside Apple Pay and PayPal logos. REQ-AFFIRM-002 — Affirm tab displayed in Today mode as a separate payment type tab, consistent with the Apple Pay and PayPal tab pattern. REQ-AFFIRM-003 — Affirm option available in PaymentMethodModal as a selectable payment method. REQ-AFFIRM-004 — Logo source: public/images/affirm.svg. REQ-AFFIRM-005 — No Affirm SDK integration, prequalification flow, or terms acceptance modal. The button/tab is a visual placeholder. REQ-AFFIRM-006 — No monthly payment estimate displayed (this would require Affirm API integration for real-time terms). REQ-AFFIRM-007 — Affirm is independent from the financing choice feature (financingChoiceToggle). The financing choice card is a CBCC cardholder

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-AFFIRM-002_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
