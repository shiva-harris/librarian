# JIRA Register: Gift Card Redemption

> Feature: gift-card-redemption | Status: Implemented | Tickets: 12
> Source: [REQUIREMENTS.md](REQUIREMENTS.md)
> Created: 2026-04-13 | Last updated: 2026-04-13

---

| Ticket | Title | Priority | Status |
|--------|-------|----------|--------|
| GCR-001 | Auto-detect entry type by digit count (16 = gift card, 12 = reward cert) | P0 | Done |
| GCR-002 | Gift card PIN field appears when 13+ digits entered | P0 | Done |
| GCR-003 | PIN validation: exactly 8 digits, reject non-numeric | P1 | Done |
| GCR-004 | Simulated balance lookup ($50-$500 random) | P0 | Done |
| GCR-005 | Full balance applied, capped at order total (no negative balance) | P0 | Done |
| GCR-006 | Block gift card payment when cart contains gift card products | P1 | Done |
| GCR-007 | Applied credit as line item in order summary reducing card charge | P0 | Done |
| GCR-008 | Applied cards listed with type icon, last 4, balance, and remove button | P1 | Done |
| GCR-009 | Reward certificate 12-digit entry with no PIN required | P0 | Done |
| GCR-010 | Reward certificates always allowed (not blocked by GC-buys-GC rule) | P1 | Done |
| GCR-011 | Maximum 10 combined gift cards + reward certificates per order | P1 | Done |
| GCR-012 | Individual remove action per applied card | P1 | Done |

---

## Summary

| Priority | Count |
|----------|-------|
| P0 | 6 |
| P1 | 6 |

| Status | Count |
|--------|-------|
| Done | 12 |

---

*Synced from ticket files. Run `node docs/tools/sync-jira-register.cjs --feature gift-card-redemption` to regenerate.*
