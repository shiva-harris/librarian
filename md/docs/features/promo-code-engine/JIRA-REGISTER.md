# JIRA Register: Promo Code Engine

> Feature: promo-code-engine | Status: Implemented | Tickets: 13
> Source: [REQUIREMENTS.md](REQUIREMENTS.md)
> Created: 2026-04-13 | Last updated: 2026-04-13

---

| Ticket | Title | Priority | Status |
|--------|-------|----------|--------|
| PCE-001 | Promo input field with Apply button in order summary | P0 | Done |
| PCE-002 | Three discount types: percent off, flat dollar off, free shipping | P0 | Done |
| PCE-003 | Six demo promo codes (SAVE10, SAVE20, WELCOME15, SHIP4FREE, TAKE25, VIP50) | P0 | Done |
| PCE-004 | 450ms simulated loading shimmer on apply | P2 | Done |
| PCE-005 | Invalid code inline error message | P1 | Done |
| PCE-006 | Valid code success display with name, label, amount, and remove button | P0 | Done |
| PCE-007 | One customer promo code per order (new replaces old) | P0 | Done |
| PCE-008 | Percent discount calculation with proper rounding | P0 | Done |
| PCE-009 | Flat discount capped at subtotal (no negative orders) | P0 | Done |
| PCE-010 | Free shipping overrides all shipping charges | P0 | Done |
| PCE-011 | Promo state lifted to App.jsx, shared between cart and checkout | P0 | Done |
| PCE-012 | System-applied promos (CBCC, B2B, associate, registry) as separate lines | P1 | Done |
| PCE-013 | Discount application order: sale -> promo -> B2B -> associate | P1 | Done |

---

## Summary

| Priority | Count |
|----------|-------|
| P0 | 9 |
| P1 | 3 |
| P2 | 1 |

| Status | Count |
|--------|-------|
| Done | 13 |

---

*Synced from ticket files. Run `node docs/tools/sync-jira-register.cjs --feature promo-code-engine` to regenerate.*
