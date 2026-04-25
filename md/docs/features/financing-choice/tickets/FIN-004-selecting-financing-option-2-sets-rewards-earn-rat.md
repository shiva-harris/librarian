# REQ-FIN-004: Selecting financing (Option 2) sets rewards earn rate to $0 for

> Created: 2026-04-13 | Feature: Financing Choice

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-FIN-004 |
| **Epic** | Payments & Billing |
| **Priority** | Highest (P0) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

Requirements REQ-FIN-001 — Financing choice card renders when `isFinancingEligible(cardId, subtotal)` returns true: Key Rewards Visa selected AND order subtotal >= $750. REQ-FIN-002 — Option 1 (default): "Earn 5% back in rewards." Shows estimated rewards dollar amount based on order total. REQ-FIN-003 — Option 2: "0% APR for 12 months." Shows calculated monthly payment via calculateMonthlyPayment(total, 12). REQ-FIN-004 — Selecting financing (Option 2) sets rewards earn rate to $0 for that order. The shopper forfeits all Key Rewards earnings. REQ-FIN-005 — Financing choice and split payment are mutually exclusive. The financing card is hidden when splitPayment.enabled is true. REQ-FIN-006 — Financing choice is persisted via financingChoice state: 'rewards' (default) or 'financing'. REQ-FIN-007 — Active option has a brand-colored border. Inactive option has a neutral border. REQ-FIN-008 — Card disappears when: switching away from Key Rewards Visa, order total drops below $750, or split payment is enabled. REQ-FIN-009 — Setting financingChoiceToggle = false hides the financing card entirely, regardless of eligibility. --- Financing Choice — Requirements > Feature: $750+ Financing Choice Card (Earn vs 0% APR) > Status: Implemented (v0.9.99+) > Source tickets: PATINA-080 ---

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-FIN-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
