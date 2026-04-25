# JIRA-021: Single-brand pilot rollout and feature flag

> Created: 2026-04-13 | Feature: NLA/XBO Inventory Resolution

| Field | Value |
|-------|-------|
| **Ticket ID** | JIRA-021 |
| **Epic** | Inventory Resolution |
| **Priority** | Highest (P0) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Epic: Inventory Resolution Flyout Status: Implemented > Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5 --- | Ticket | User Story | Priority | |--------|-----------|----------| | JIRA-001 | Flyout shell: blocking right-panel overlay | P0 | | JIRA-002 | NLA item detection and display | P0 | | JIRA-003 | NLA item removal | P0 | | JIRA-004 | NLA item swap with in-stock alternative | P0 | JIRA-021 — Single-Brand Pilot Rollout and Feature Flag User Story: As a product team, we want to launch this feature on a single brand first, so we can measure adoption and identify friction before rolling out to all brands. Requirements: The inventory resolution flyout is gated behind a feature flag that can be enabled per brand. Initial launch enables the feature for one pilot brand (TBD). For non-enabled brands, the existing inventory handling behavior remains unchanged. The feature flag can be toggled without a code deployment (e.g., via configuration service). After the pilot brand validates the feature (adoption metrics, error rates, customer feedback), the flag is progressively enabled for remaining brands. Acceptance Criteria: • Feature flag controls per-brand enablement. • Pilot brand experiences the full flyout flow. • Non-pilot brands are unaffected. • Flag can be toggled without deployment. ---

## Acceptance Criteria

_See REQUIREMENTS.md §JIRA-021_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
