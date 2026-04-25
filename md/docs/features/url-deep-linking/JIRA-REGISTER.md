# JIRA Register: Url Deep Linking

> Feature: url-deep-linking | Status: Implemented | Tickets: 12
> Source: [REQUIREMENTS.md](REQUIREMENTS.md)
> Created: 2026-04-13 | Last updated: 2026-04-13

---

| Ticket | Title | Priority | Status |
|--------|-------|----------|--------|
| UDL-001 | Parse first-class URL params on mount (brand, mode, page, scenario, preset) | P0 | Done |
| UDL-002 | Validate brand against BRAND_IDS, mode against VALID_MODES | P0 | Done |
| UDL-003 | Generic s.* params mapped to DEFAULT_SETTINGS with type coercion | P0 | Done |
| UDL-004 | screenId param for direct navigation (takes precedence over other params) | P0 | Done |
| UDL-005 | panel=0 hides Control Panel FAB and sidebar for stakeholder links | P1 | Done |
| UDL-006 | Cart URL encoding: compact SKU:QTY | P1 | Done |
| UDL-007 | Cart URL decoding with brand catalog SKU lookup | P1 | Done |
| UDL-008 | buildUrlParams: serialize only non-default values | P0 | Done |
| UDL-009 | buildShareUrl for complete shareable URL generation | P0 | Done |
| UDL-010 | First-class alias promotion (mode, demo, device) into settingsOverrides | P1 | Done |
| UDL-011 | Boolean serialization as 1/0, arrays as comma-joined strings | P2 | Done |
| UDL-012 | Invalid/unrecognized param values silently ignored | P2 | Done |

---

## Summary

| Priority | Count |
|----------|-------|
| P0 | 6 |
| P1 | 4 |
| P2 | 2 |

| Status | Count |
|--------|-------|
| Done | 12 |

---

*Synced from ticket files. Run `node docs/tools/sync-jira-register.cjs --feature url-deep-linking` to regenerate.*
