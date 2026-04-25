# JIRA Register: Rush Shipping

> Feature: rush-shipping | Status: Implemented | Tickets: 10
> Source: [REQUIREMENTS.md](REQUIREMENTS.md)
> Created: 2026-04-13 | Last updated: 2026-04-13

---

| Ticket | Title | Priority | Status |
|--------|-------|----------|--------|
| RSH-001 | Eligibility engine: getNextDayEligibility evaluates all cart items | P0 | Done |
| RSH-002 | All-or-nothing rule: any ineligible item disables rush for entire order | P0 | Done |
| RSH-003 | 8 ineligible delivery group types with human-readable reason strings | P0 | Done |
| RSH-004 | Only Ship to Home parcel items are rush-eligible | P0 | Done |
| RSH-005 | Donation items skipped (not shippable, do not block rush) | P1 | Done |
| RSH-006 | Shipping speed selector: Standard and Next-Day Rush options | P0 | Done |
| RSH-007 | Speed section hidden entirely when any item is ineligible | P1 | Done |
| RSH-008 | $27.50 flat surcharge added on top of standard shipping cost | P0 | Done |
| RSH-009 | Amber sub-line in order summary with Zap icon | P1 | Done |
| RSH-010 | Auto-reset to standard via useEffect when eligibility changes | P1 | Done |

---

## Summary

| Priority | Count |
|----------|-------|
| P0 | 6 |
| P1 | 4 |

| Status | Count |
|--------|-------|
| Done | 10 |

---

*Synced from ticket files. Run `node docs/tools/sync-jira-register.cjs --feature rush-shipping` to regenerate.*
