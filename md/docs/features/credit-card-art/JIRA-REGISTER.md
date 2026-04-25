# JIRA Register: Credit Card Art

> Feature: credit-card-art | Status: Implemented | Tickets: 11
> Source: [REQUIREMENTS.md](REQUIREMENTS.md)
> Created: 2026-04-13 | Last updated: 2026-04-13

---

| Ticket | Title | Priority | Status |
|--------|-------|----------|--------|
| CCA-001 | CreditCardSVG component: gradient body, EMV chip, contactless indicator | P0 | Done |
| CCA-002 | Network-specific artwork: Visa, Mastercard, American Express | P0 | Done |
| CCA-003 | Key Rewards Visa uses active brand primaryColor as card surface | P0 | Done |
| CCA-004 | Non-CBCC cards use deterministic color from 12-color CARD_COLORS palette | P0 | Done |
| CCA-005 | Amex override: Key Rewards Amex uses Amex blue, non-KR uses palette + gradient | P1 | Done |
| CCA-006 | Subtle pattern overlay and drop shadow for depth | P1 | Done |
| CCA-007 | Brand SVG wordmark logo on Key Rewards cards (bottom-left) | P1 | Done |
| CCA-008 | Brand name text on non-Key-Rewards cards (Georgia serif, 60% opacity) | P2 | Done |
| CCA-009 | Card art in checkout payment section, PaymentMethodModal, confirmation page | P0 | Done |
| CCA-010 | Card art hidden in Today mode via CSS display:none override | P1 | Done |
| CCA-011 | Dark mode: brand color adapts via getDarkBrandColor for near-black brands | P2 | Done |

---

## Summary

| Priority | Count |
|----------|-------|
| P0 | 5 |
| P1 | 4 |
| P2 | 2 |

| Status | Count |
|--------|-------|
| Done | 11 |

---

*Synced from ticket files. Run `node docs/tools/sync-jira-register.cjs --feature credit-card-art` to regenerate.*
